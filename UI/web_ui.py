from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = REPO_ROOT / "agents"
SRC_AGENTS_DIR = AGENTS_DIR / "src-agents"
DOCS_AUTOSAR_DIR = REPO_ROOT / "docs" / "docs-autosar" / "autosar_r25_11"
PROMPTS_R25_DIR = AGENTS_DIR / "prompts-autosar-r25-11"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_DIR = REPO_ROOT / "autosar-r25-11" / "STM32F407VG"
ORCHESTRATOR = SRC_AGENTS_DIR / "orchestrator.py"
TREE_BUILDER = SRC_AGENTS_DIR / "tree_builder.py"

MCAL_MODULES = [
    {"id": "Port", "desc": "GPIO mux & pin config", "pdf_hint": "PortDriver", "rm_pages": "268-286"},
    {"id": "Dio", "desc": "Digital I/O channels", "pdf_hint": "DIODriver", "rm_pages": "268-286"},
    {"id": "Mcu", "desc": "RCC, PLL, Clock & Reset", "pdf_hint": "MCUDriver", "rm_pages": "104-160"},
    {"id": "Gpt", "desc": "General Purpose Timer", "pdf_hint": "GPTDriver", "rm_pages": "590-650"},
    {"id": "Adc", "desc": "Analog-to-Digital Conv.", "pdf_hint": "ADCDriver", "rm_pages": "385-430"},
    {"id": "Pwm", "desc": "Pulse Width Modulation", "pdf_hint": "PWMDriver", "rm_pages": "520-590"},
    {"id": "Icu", "desc": "Input Capture Unit", "pdf_hint": "ICUDriver", "rm_pages": "520-590"},
    {"id": "Ocu", "desc": "Output Compare Unit", "pdf_hint": "OCUDriver", "rm_pages": "520-590"},
    {"id": "Spi", "desc": "SPI Handler / Driver", "pdf_hint": "SPIHandlerDriver", "rm_pages": "855-920"},
    {"id": "Can", "desc": "CAN Controller (bxCAN)", "pdf_hint": "CANDriver", "rm_pages": "1075-1125"},
    {"id": "I2c", "desc": "I2C Bus Driver", "pdf_hint": "I2CDriver", "rm_pages": "830-875"},
    {"id": "Lin", "desc": "LIN / USART Driver", "pdf_hint": "LINDriver", "rm_pages": "965-1015"},
    {"id": "Wdg", "desc": "Watchdog (IWDG/WWDG)", "pdf_hint": "WatchdogDriver", "rm_pages": "695-720"},
    {"id": "Fls", "desc": "Internal Flash Driver", "pdf_hint": "FlashDriver", "rm_pages": "73-103"},
    {"id": "Eth", "desc": "Ethernet MAC Driver", "pdf_hint": "EthernetDriver", "rm_pages": "1130-1210"},
]

JOB_LOCK = threading.Lock()
JOB_STATE: dict[str, object] = {
    "running": False,
    "command": "",
    "exit_code": None,
    "started_at": None,
    "logs": [],
}
ACTIVE_PROC: subprocess.Popen[str] | None = None


def list_sws_pdfs() -> list[str]:
    if not DOCS_AUTOSAR_DIR.exists():
        return []
    return sorted(p.name for p in DOCS_AUTOSAR_DIR.rglob("*.pdf"))


def get_module_status(mod_id: str) -> dict[str, bool]:
    mod_dir = STATE_DIR / mod_id.lower()
    return {
        "spec": (mod_dir / "01_spec_r25_11.md").exists(),
        "arch": (mod_dir / "02_hw_arch.md").exists(),
        "code": (mod_dir / "03_generated_code.md").exists(),
        "review": (mod_dir / "04_review_report.md").exists(),
        "test": (mod_dir / "05_test_and_rtm.md").exists(),
    }


def build_planned_files(mod_id: str) -> list[dict[str, object]]:
    """Return planned 3-layer + Config files for a module, enriched with prompt & generated status."""
    m = mod_id
    ml = mod_id.lower()

    default_plan = [
        # HLD-MCAL
        ("HLD", "inc", f"{m}.h", f"MCAL/HLD-MCAL/{m}/inc/{m}.h"),
        ("HLD", "inc", f"{m}_Types.h", f"MCAL/HLD-MCAL/{m}/inc/{m}_Types.h"),
        ("HLD", "inc", f"{m}_VersionInfo.h", f"MCAL/HLD-MCAL/{m}/inc/{m}_VersionInfo.h"),
        ("HLD", "src", f"{m}.c", f"MCAL/HLD-MCAL/{m}/src/{m}.c"),
        # IPC-MCAL
        ("IPC", "inc", f"{m}_Ipc.h", f"MCAL/IPC_MCAL/{m}/inc/{m}_Ipc.h"),
        ("IPC", "inc", f"{m}_Ipc_Types.h", f"MCAL/IPC_MCAL/{m}/inc/{m}_Ipc_Types.h"),
        ("IPC", "src", f"{m}_Ipc.c", f"MCAL/IPC_MCAL/{m}/src/{m}_Ipc.c"),
        # IP-MCAL
        ("IP", "inc", f"{m}_Gpio_Ip.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip.h"),
        ("IP", "inc", f"{m}_Gpio_Ip_Types.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip_Types.h"),
        ("IP", "inc", f"{m}_Gpio_Ip_VersionInfo.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip_VersionInfo.h"),
        ("IP", "inc", f"{m}_Gpio_Ip_Devassert.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip_Devassert.h"),
        ("IP", "src", f"{m}_Gpio_Ip.c", f"MCAL/IP_MCAL/{m}/src/{m}_Gpio_Ip.c"),
        # Config
        ("Config", "inc", f"{m}_Cfg.h", f"Config/{m}/inc/{m}_Cfg.h"),
        ("Config", "src", f"{m}_Cfg.c", f"Config/{m}/src/{m}_Cfg.c"),
        ("Config", "src", f"{m}_Lcfg.c", f"Config/{m}/src/{m}_Lcfg.c"),
        ("Config", "src", f"{m}_PBcfg.c", f"Config/{m}/src/{m}_PBcfg.c"),
    ]

    seen_keys: set[tuple[str, str]] = set()
    rows: list[dict[str, object]] = []

    def check_prompt(layer: str, sub: str, filename: str) -> str | None:
        if layer == "Config":
            return None
        for base_name in (ml, f"{ml}-autosar-{layer}"):
            p = PROMPTS_R25_DIR / f"autosar-{layer}" / base_name / sub / f"{filename}.md"
            if p.exists():
                return p.relative_to(REPO_ROOT).as_posix()
        return None

    def check_generated(rel_under_mcu: str, filename: str) -> str | None:
        # Check exact inc/ path and also legacy include/ path
        candidates = [
            AUTOSAR_DIR / rel_under_mcu,
            AUTOSAR_DIR / rel_under_mcu.replace("/inc/", "/include/"),
        ]
        for c in candidates:
            if c.exists():
                return c.relative_to(REPO_ROOT).as_posix()
        if AUTOSAR_DIR.exists():
            for hit in AUTOSAR_DIR.rglob(filename):
                if hit.is_file():
                    return hit.relative_to(REPO_ROOT).as_posix()
        return None

    for layer, sub, fname, rel_under_mcu in default_plan:
        seen_keys.add((layer, fname.lower()))
        prompt_rel = check_prompt(layer, sub, fname)
        gen_rel = check_generated(rel_under_mcu, fname)
        rows.append({
            "layer": layer,
            "sub": sub,
            "name": fname,
            "target_path": f"autosar-r25-11/STM32F407VG/{rel_under_mcu}",
            "has_prompt": prompt_rel is not None,
            "prompt_path": prompt_rel or "",
            "is_generated": gen_rel is not None,
            "generated_path": gen_rel or "",
        })

    # Also include any custom 1-to-1 prompt files found under prompts-autosar-r25-11/
    for layer in ("HLD", "IPC", "IP"):
        for base_name in (ml, f"{ml}-autosar-{layer}"):
            base = PROMPTS_R25_DIR / f"autosar-{layer}" / base_name
            if not base.is_dir():
                continue
            for md_file in sorted(base.rglob("*.md")):
                fname = md_file.name[:-3]  # strip .md
                if (layer, fname.lower()) in seen_keys:
                    continue
                seen_keys.add((layer, fname.lower()))
                sub = md_file.parent.name if md_file.parent.name in ("inc", "src") else "src"
                layer_dir = "HLD-MCAL" if layer == "HLD" else f"{layer}_MCAL"
                rel_under_mcu = f"MCAL/{layer_dir}/{m}/{sub}/{fname}"
                gen_rel = check_generated(rel_under_mcu, fname)
                rows.append({
                    "layer": layer,
                    "sub": sub,
                    "name": fname,
                    "target_path": f"autosar-r25-11/STM32F407VG/{rel_under_mcu}",
                    "has_prompt": True,
                    "prompt_path": md_file.relative_to(REPO_ROOT).as_posix(),
                    "is_generated": gen_rel is not None,
                    "generated_path": gen_rel or "",
                })

    return rows


def list_artifact_files(mod_id: str) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    mod_state = STATE_DIR / mod_id.lower()
    if mod_state.exists():
        for p in sorted(mod_state.glob("*.md")):
            items.append({"group": "state", "path": p.relative_to(REPO_ROOT).as_posix(), "name": p.name})
    if AUTOSAR_DIR.exists():
        for p in sorted(AUTOSAR_DIR.rglob("*")):
            if p.is_file() and p.suffix.lower() in {".c", ".h", ".txt", ".cmake"}:
                if mod_id.lower() in p.as_posix().lower():
                    items.append({"group": "code", "path": p.relative_to(REPO_ROOT).as_posix(), "name": p.name})
    return items


def run_command_async(cmd: list[str], extra_env: dict[str, str] | None = None) -> tuple[bool, str]:
    global ACTIVE_PROC
    with JOB_LOCK:
        if JOB_STATE["running"]:
            return False, "Đang có tiến trình chạy. Hãy đợi xong hoặc bấm Dừng."
        JOB_STATE["running"] = True
        JOB_STATE["command"] = " ".join(cmd)
        JOB_STATE["exit_code"] = None
        JOB_STATE["started_at"] = time.strftime("%H:%M:%S")
        JOB_STATE["logs"] = [f"[{JOB_STATE['started_at']}] $ {' '.join(cmd)}"]

    def worker() -> None:
        global ACTIVE_PROC
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        if extra_env:
            env.update(extra_env)
        try:
            proc = subprocess.Popen(
                cmd,
                cwd=str(REPO_ROOT),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
            )
            ACTIVE_PROC = proc
            assert proc.stdout is not None
            for line in proc.stdout:
                with JOB_LOCK:
                    JOB_STATE["logs"].append(line.rstrip("\r\n"))
                    if len(JOB_STATE["logs"]) > 1500:
                        JOB_STATE["logs"] = JOB_STATE["logs"][-1200:]
            rc = proc.wait()
            with JOB_LOCK:
                JOB_STATE["exit_code"] = rc
                JOB_STATE["logs"].append(f"[{time.strftime('%H:%M:%S')}] === DONE (exit code: {rc}) ===")
        except Exception as exc:
            with JOB_LOCK:
                JOB_STATE["exit_code"] = -1
                JOB_STATE["logs"].append(f"[ERROR] {exc}")
        finally:
            ACTIVE_PROC = None
            with JOB_LOCK:
                JOB_STATE["running"] = False

    threading.Thread(target=worker, daemon=True).start()
    return True, "Started"


HTML_PAGE = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>AUTOSAR R25-11 Multi-Agent Studio — STM32F407VG</title>
<style>
  :root {
    --bg: #0b1020;
    --panel: #121931;
    --panel-2: #182242;
    --border: #27345f;
    --text: #e6ecff;
    --muted: #8fa0cf;
    --accent: #4f8cff;
    --accent-2: #22c55e;
    --warn: #f59e0b;
    --danger: #ef4444;
    --mono: Consolas, "Cascadia Code", monospace;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "Segoe UI", system-ui, sans-serif;
    background: var(--bg); color: var(--text); height: 100vh;
    display: grid; grid-template-rows: 54px 1fr; overflow: hidden;
  }
  header {
    background: var(--panel); border-bottom: 1px solid var(--border);
    padding: 0 18px; display: flex; align-items: center; justify-content: space-between; gap: 14px;
  }
  .brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 15px; }
  .pill {
    font-size: 11px; padding: 3px 8px; border-radius: 999px;
    background: rgba(79,140,255,.16); color: #8cb4ff; border: 1px solid rgba(79,140,255,.35);
  }
  .header-right { display: flex; align-items: center; gap: 8px; }
  select, input[type="text"] {
    background: var(--bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 7px; padding: 6px 10px; font-size: 12.5px; outline: none;
  }
  select:focus, input:focus { border-color: var(--accent); }
  main { display: grid; grid-template-columns: 330px 1fr; height: calc(100vh - 54px); }

  /* LEFT SIDEBAR: Top = Module Picker, Bottom = Planned Files */
  aside {
    background: var(--panel); border-right: 1px solid var(--border);
    display: grid; grid-template-rows: 46% 54%; overflow: hidden;
  }
  .aside-box { display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
  .aside-box + .aside-box { border-top: 1px solid var(--border); }
  .aside-title {
    padding: 10px 14px; font-size: 11px; text-transform: uppercase; letter-spacing: .07em;
    color: var(--muted); border-bottom: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center;
  }
  .mod-grid {
    overflow-y: auto; padding: 8px; display: grid; grid-template-columns: 1fr 1fr; gap: 6px;
    align-content: start;
  }
  .mod-card {
    padding: 8px 10px; border-radius: 8px; cursor: pointer;
    border: 1px solid var(--border); background: var(--panel-2); transition: .15s;
  }
  .mod-card:hover { border-color: var(--accent); }
  .mod-card.active { background: rgba(79,140,255,.22); border-color: var(--accent); }
  .mod-top { display: flex; justify-content: space-between; align-items: center; font-weight: 700; font-size: 13px; }
  .mod-desc { font-size: 10.5px; color: var(--muted); margin-top: 3px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .dots { display: flex; gap: 3px; }
  .dot { width: 6px; height: 6px; border-radius: 50%; background: #2c385f; }
  .dot.ok { background: var(--accent-2); }

  /* Planned files list under selected module */
  .plan-list { overflow-y: auto; padding: 8px 10px; flex: 1; }
  .layer-group { margin-bottom: 10px; }
  .layer-head {
    font-size: 10.5px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
    color: #9bb5ff; margin-bottom: 5px; display: flex; justify-content: space-between; align-items: center;
  }
  .plan-row {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    padding: 5px 8px; border-radius: 6px; margin-bottom: 3px;
    background: #0d1428; border: 1px solid #1e294d; font-size: 12px;
  }
  .plan-name { font-family: var(--mono); font-size: 11.5px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .plan-sub { font-size: 10px; color: var(--muted); margin-right: 4px; }
  .badges { display: flex; gap: 4px; flex-shrink: 0; }
  .tag {
    font-size: 10px; padding: 2px 6px; border-radius: 4px; font-weight: 600;
    border: 1px solid transparent; cursor: default;
  }
  .tag-p-ok { background: rgba(79,140,255,.2); color: #9ec0ff; border-color: rgba(79,140,255,.45); cursor: pointer; }
  .tag-p-no { background: #1a2138; color: #5b6a94; }
  .tag-c-ok { background: rgba(34,197,94,.2); color: #86efac; border-color: rgba(34,197,94,.45); cursor: pointer; }
  .tag-c-no { background: #1a2138; color: #5b6a94; }

  /* RIGHT WORKSPACE */
  .workspace {
    display: grid; grid-template-rows: auto 1fr; overflow: hidden; padding: 14px 18px; gap: 12px;
  }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px 15px;
  }
  .controls-grid { display: grid; grid-template-columns: 1.6fr 1fr 1fr; gap: 10px; margin-bottom: 10px; }
  label { display: block; font-size: 11px; color: var(--muted); margin-bottom: 4px; }
  .field input, .field select { width: 100%; }
  .section-lbl {
    font-size: 10.5px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted);
    margin: 8px 0 5px;
  }
  .btn-row { display: flex; flex-wrap: wrap; gap: 7px; }
  button {
    border: 1px solid var(--border); background: var(--panel-2); color: var(--text);
    padding: 7px 12px; border-radius: 7px; font-size: 12.5px; font-weight: 600; cursor: pointer;
    transition: .15s;
  }
  button:hover:not(:disabled) { border-color: var(--accent); transform: translateY(-1px); }
  button:disabled { opacity: .45; cursor: not-allowed; }
  .btn-primary { background: var(--accent); border-color: var(--accent); color: #fff; }
  .btn-hld { background: rgba(79,140,255,.18); border-color: #4f8cff; color: #b7d2ff; }
  .btn-ipc { background: rgba(168,85,247,.18); border-color: #a855f7; color: #dfc2ff; }
  .btn-ip  { background: rgba(245,158,11,.18); border-color: #f59e0b; color: #fde0a6; }
  .btn-cfg { background: rgba(20,184,166,.18); border-color: #14b8a6; color: #99f6e4; }
  .btn-build { background: rgba(34,197,94,.18); border-color: #22c55e; color: #bbf7d0; }
  .btn-danger { background: rgba(239,68,68,.18); border-color: #ef4444; color: #fecaca; }
  .bottom-split { display: grid; grid-template-columns: 1.15fr 1fr; gap: 12px; min-height: 0; }
  .pane {
    background: var(--panel); border: 1px solid var(--border); border-radius: 10px;
    display: flex; flex-direction: column; min-height: 0; overflow: hidden;
  }
  .pane-head {
    padding: 8px 13px; border-bottom: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center; font-size: 12px; font-weight: 600;
  }
  .console {
    flex: 1; margin: 0; padding: 11px; overflow: auto; background: #070b15;
    font-family: var(--mono); font-size: 12px; line-height: 1.48; color: #cde0ff; white-space: pre-wrap;
  }
  .files-bar {
    display: flex; flex-wrap: wrap; gap: 5px; padding: 7px 11px;
    border-bottom: 1px solid var(--border); background: var(--panel-2);
  }
  .file-chip {
    font-size: 11px; padding: 3px 7px; border-radius: 5px; cursor: pointer;
    background: var(--bg); border: 1px solid var(--border); color: var(--text);
  }
  .file-chip.active { border-color: var(--accent); color: #8cb4ff; }
  .status-badge { font-size: 11px; padding: 2px 8px; border-radius: 999px; }
  .st-idle { background: #1e293b; color: #94a3b8; }
  .st-run { background: rgba(245,158,11,.2); color: #fcd34d; }
  .st-ok { background: rgba(34,197,94,.2); color: #86efac; }
  .st-err { background: rgba(239,68,68,.2); color: #fca5a5; }
</style>
</head>
<body>
<header>
  <div class="brand">
    <span>AUTOSAR R25-11 Multi-Agent Studio</span>
    <span class="pill">STM32F407VG</span>
    <span class="pill" id="activeModPill">Module: Port</span>
  </div>
  <div class="header-right">
    <label style="margin:0">Model:</label>
    <select id="modelSelect">
      <option value="gemini-3.8-flash">gemini-3.8-flash</option>
      <option value="gemini-3.7-flash">gemini-3.7-flash</option>
      <option value="gemini-3.6-flash">gemini-3.6-flash</option>
      <option value="gemini-3.5-flash">gemini-3.5-flash</option>
      <option value="gemini-2.5-flash">gemini-2.5-flash</option>
      <option value="gemini-3.1-flash-lite">gemini-3.1-flash-lite</option>
      <option value="gemini-2.5-flash-lite">gemini-2.5-flash-lite</option>
    </select>
    <button onclick="runTool('tree_builder')" title="Chạy tree_builder.py từ 00_system_repo.md">Sync Tree</button>
    <button class="btn-danger" id="stopBtn" onclick="stopJob()" disabled>Dừng</button>
  </div>
</header>

<main>
  <aside>
    <!-- VÙNG 1: CHỌN MODULE -->
    <div class="aside-box">
      <div class="aside-title">
        <span>1. Chọn Module MCAL</span>
        <span style="font-size:10px">Spec·Arch·Code·Rev·Test</span>
      </div>
      <div class="mod-grid" id="modGrid"></div>
    </div>

    <!-- VÙNG 2: DANH SÁCH FILE SẼ TẠO CỦA MODULE ĐANG CHỌN -->
    <div class="aside-box">
      <div class="aside-title">
        <span id="planTitle">2. Các file sẽ tạo (Port)</span>
        <span style="font-size:10px">P = Prompt · C = Code</span>
      </div>
      <div class="plan-list" id="planList"></div>
    </div>
  </aside>

  <section class="workspace">
    <div class="card">
      <div class="controls-grid">
        <div class="field">
          <label>Tài liệu SWS PDF (docs/docs-autosar/autosar_r25_11/)</label>
          <select id="pdfSelect"></select>
        </div>
        <div class="field">
          <label>Trang SWS PDF (Step 1)</label>
          <input type="text" id="swsPages" value="1-50" />
        </div>
        <div class="field">
          <label>Trang RM0090 (Step 2)</label>
          <input type="text" id="rmPages" value="268-286" />
        </div>
      </div>

      <div class="section-lbl">1. Phân tích tài liệu & Kiến trúc</div>
      <div class="btn-row">
        <button class="btn-primary" onclick="runStep('1')">Agent 1: Đọc SWS R25-11</button>
        <button class="btn-primary" onclick="runStep('2')">Agent 2: Ánh xạ HW STM32F407</button>
      </div>

      <div class="section-lbl">2. Sinh mã nguồn 3 tầng MCAL (Agent 3)</div>
      <div class="btn-row">
        <button class="btn-hld" onclick="runStep('3', 'HLD')">HLD-MCAL</button>
        <button class="btn-ipc" onclick="runStep('3', 'IPC')">IPC-MCAL</button>
        <button class="btn-ip"  onclick="runStep('3', 'IP')">IP-MCAL</button>
        <button class="btn-cfg" onclick="runStep('3', 'Config')">Config</button>
        <button onclick="runStep('3', 'ALL')">Sinh tất cả (ALL)</button>
      </div>

      <div class="section-lbl">3. Kiểm duyệt, Unit Test & Build Firmware</div>
      <div class="btn-row">
        <button onclick="runStep('4')">Agent 4: Review & MISRA</button>
        <button onclick="runStep('5')">Agent 5: Unit Test & RTM</button>
        <button class="btn-build" onclick="runTool('build')">Build Firmware (CMake)</button>
        <button onclick="runTool('git_status')">Git Status</button>
      </div>
    </div>

    <div class="bottom-split">
      <div class="pane">
        <div class="pane-head">
          <span>Console Output</span>
          <span id="jobBadge" class="status-badge st-idle">IDLE</span>
        </div>
        <pre class="console" id="consoleOut">Chọn module ở vùng bên trái, kiểm tra danh sách file sẽ tạo bên dưới rồi bấm nút chạy Agent...</pre>
      </div>

      <div class="pane">
        <div class="pane-head">
          <span id="viewerTitle">Xem nhanh Prompt / State / Mã nguồn</span>
          <button style="padding:3px 8px;font-size:11px" onclick="refreshState()">Tải lại</button>
        </div>
        <div class="files-bar" id="filesBar"></div>
        <pre class="console" id="fileViewer">Bấm vào thẻ [P] (Prompt) hoặc [C] (Code) ở danh sách bên trái, hoặc chọn file state phía trên để xem nội dung.</pre>
      </div>
    </div>
  </section>
</main>

<script>
let modules = [];
let pdfs = [];
let selectedMod = "Port";
let currentFile = "";

async function api(url, opts) {
  const res = await fetch(url, opts);
  return res.json();
}

async function init() {
  const data = await api("/api/bootstrap");
  modules = data.modules;
  pdfs = data.pdfs;
  if (data.default_model) {
    const sel = document.getElementById("modelSelect");
    if ([...sel.options].some(o => o.value === data.default_model)) sel.value = data.default_model;
  }
  renderPdfs();
  renderModules();
  await selectModule(selectedMod);
  pollLogs();
  setInterval(pollLogs, 900);
}

function renderPdfs() {
  const sel = document.getElementById("pdfSelect");
  sel.innerHTML = pdfs.length
    ? pdfs.map(p => `<option value="${p}">${p}</option>`).join("")
    : `<option value="">(Chưa có PDF trong docs/docs-autosar/autosar_r25_11/)</option>`;
}

function renderModules() {
  const el = document.getElementById("modGrid");
  el.innerHTML = modules.map(m => {
    const s = m.status;
    const dots = ["spec","arch","code","review","test"]
      .map(k => `<span class="dot ${s[k] ? 'ok' : ''}" title="${k}"></span>`).join("");
    return `
      <div class="mod-card ${m.id === selectedMod ? 'active' : ''}" onclick="selectModule('${m.id}')">
        <div class="mod-top"><span>${m.id}</span><div class="dots">${dots}</div></div>
        <div class="mod-desc">${m.desc}</div>
      </div>`;
  }).join("");
}

async function selectModule(id) {
  selectedMod = id;
  document.getElementById("activeModPill").textContent = `Module: ${id}`;
  document.getElementById("planTitle").textContent = `2. Các file sẽ tạo (${id})`;
  renderModules();

  const mod = modules.find(m => m.id === id);
  if (mod) {
    document.getElementById("rmPages").value = mod.rm_pages;
    const match = pdfs.find(p => p.toLowerCase().includes(mod.pdf_hint.toLowerCase()));
    if (match) document.getElementById("pdfSelect").value = match;
  }
  await Promise.all([refreshPlannedFiles(), refreshFiles()]);
}

async function refreshPlannedFiles() {
  const data = await api(`/api/planned_files?module=${encodeURIComponent(selectedMod)}`);
  const container = document.getElementById("planList");
  const groups = ["HLD", "IPC", "IP", "Config"];
  const labels = {
    HLD: "HLD-MCAL (AUTOSAR API)",
    IPC: "IPC-MCAL (Wrapper)",
    IP: "IP-MCAL (STM32F407 Registers)",
    Config: "Config (Cfg / PBcfg)"
  };

  container.innerHTML = groups.map(g => {
    const items = data.files.filter(f => f.layer === g);
    if (!items.length) return "";
    const genCount = items.filter(i => i.is_generated).length;
    const rowsHtml = items.map(f => {
      const pTag = f.has_prompt
        ? `<span class="tag tag-p-ok" title="Xem prompt: ${f.prompt_path}" onclick="viewFile('${f.prompt_path}')">P ✓</span>`
        : `<span class="tag tag-p-no" title="Chưa có file prompt 1-1">P —</span>`;
      const cTag = f.is_generated
        ? `<span class="tag tag-c-ok" title="Xem code: ${f.generated_path}" onclick="viewFile('${f.generated_path}')">C ✓</span>`
        : `<span class="tag tag-c-no" title="Chưa sinh file: ${f.target_path}">C —</span>`;
      return `
        <div class="plan-row" title="Đích: ${f.target_path}">
          <div class="plan-name"><span class="plan-sub">${f.sub}/</span>${f.name}</div>
          <div class="badges">${pTag}${cTag}</div>
        </div>`;
    }).join("");
    return `
      <div class="layer-group">
        <div class="layer-head">
          <span>${labels[g]}</span>
          <span>${genCount}/${items.length}</span>
        </div>
        ${rowsHtml}
      </div>`;
  }).join("");
}

async function refreshFiles() {
  const data = await api(`/api/files?module=${encodeURIComponent(selectedMod)}`);
  const bar = document.getElementById("filesBar");
  if (!data.files.length) {
    bar.innerHTML = `<span style="font-size:11px;color:var(--muted)">Chưa có file state/code cho ${selectedMod}.</span>`;
    return;
  }
  bar.innerHTML = data.files.map(f =>
    `<span class="file-chip ${f.path === currentFile ? 'active' : ''}" onclick="viewFile('${f.path}')">[${f.group}] ${f.name}</span>`
  ).join("");
  if (!currentFile) {
    viewFile(data.files[0].path);
  }
}

async function viewFile(relPath) {
  currentFile = relPath;
  document.getElementById("viewerTitle").textContent = relPath;
  const data = await api(`/api/file?path=${encodeURIComponent(relPath)}`);
  document.getElementById("fileViewer").textContent = data.content || "(Trống)";
  const bar = document.getElementById("filesBar");
  [...bar.children].forEach(c => c.classList.toggle("active", c.getAttribute("onclick")?.includes(relPath)));
}

async function refreshState() {
  const data = await api("/api/bootstrap");
  modules = data.modules;
  pdfs = data.pdfs;
  renderModules();
  await Promise.all([refreshPlannedFiles(), refreshFiles()]);
}

async function runStep(step, layer = "ALL") {
  const body = {
    action: "orchestrator",
    module: selectedMod,
    step,
    layer,
    sws_pdf: document.getElementById("pdfSelect").value,
    sws_pages: document.getElementById("swsPages").value.trim() || "1-50",
    rm_pages: document.getElementById("rmPages").value.trim() || "268-286",
    model: document.getElementById("modelSelect").value,
  };
  const res = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
  });
  if (!res.ok) alert(res.message);
  pollLogs();
}

async function runTool(action) {
  const res = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ action, module: selectedMod })
  });
  if (!res.ok) alert(res.message);
  pollLogs();
}

async function stopJob() {
  await api("/api/stop", { method: "POST" });
  pollLogs();
}

let wasRunning = false;
async function pollLogs() {
  const data = await api("/api/status");
  const out = document.getElementById("consoleOut");
  if (data.logs.length) {
    out.textContent = data.logs.join("\n");
    out.scrollTop = out.scrollHeight;
  }
  const badge = document.getElementById("jobBadge");
  const stopBtn = document.getElementById("stopBtn");
  stopBtn.disabled = !data.running;
  if (data.running) {
    badge.className = "status-badge st-run";
    badge.textContent = "RUNNING";
  } else if (data.exit_code === 0) {
    badge.className = "status-badge st-ok";
    badge.textContent = "SUCCESS";
  } else if (data.exit_code !== null) {
    badge.className = "status-badge st-err";
    badge.textContent = `ERROR (${data.exit_code})`;
  } else {
    badge.className = "status-badge st-idle";
    badge.textContent = "IDLE";
  }
  if (wasRunning && !data.running) {
    await refreshState();
  }
  wasRunning = data.running;
}

init();
</script>
</body>
</html>
"""


class StudioHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return

    def _send_json(self, payload: dict[str, object], status: int = 200) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/":
            raw = HTML_PAGE.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if parsed.path == "/api/bootstrap":
            mods = [{**m, "status": get_module_status(m["id"])} for m in MCAL_MODULES]
            default_model = "gemini-3.7-flash"
            env_file = REPO_ROOT / "env" / ".env"
            if env_file.exists():
                for line in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
                    if line.strip().startswith("GEMINI_MODEL="):
                        default_model = line.split("=", 1)[1].strip()
            self._send_json({"modules": mods, "pdfs": list_sws_pdfs(), "default_model": default_model})
            return

        if parsed.path == "/api/planned_files":
            qs = parse_qs(parsed.query)
            mod = qs.get("module", ["Port"])[0]
            self._send_json({"module": mod, "files": build_planned_files(mod)})
            return

        if parsed.path == "/api/status":
            with JOB_LOCK:
                self._send_json({
                    "running": JOB_STATE["running"],
                    "command": JOB_STATE["command"],
                    "exit_code": JOB_STATE["exit_code"],
                    "logs": list(JOB_STATE["logs"]),
                })
            return

        if parsed.path == "/api/files":
            qs = parse_qs(parsed.query)
            mod = qs.get("module", ["Port"])[0]
            self._send_json({"files": list_artifact_files(mod)})
            return

        if parsed.path == "/api/file":
            qs = parse_qs(parsed.query)
            rel = qs.get("path", [""])[0]
            target = (REPO_ROOT / rel).resolve()
            if not str(target).startswith(str(REPO_ROOT.resolve())) or not target.is_file():
                self._send_json({"content": "[File không tồn tại hoặc không hợp lệ]"}, 404)
                return
            self._send_json({"content": target.read_text(encoding="utf-8", errors="replace")[:100_000]})
            return

        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8")) if length else {}

        if parsed.path == "/api/stop":
            if ACTIVE_PROC and ACTIVE_PROC.poll() is None:
                ACTIVE_PROC.terminate()
            self._send_json({"ok": True})
            return

        if parsed.path == "/api/run":
            action = body.get("action", "")
            extra_env = {}
            if body.get("model"):
                extra_env["GEMINI_MODEL"] = str(body["model"])

            if action == "orchestrator":
                cmd = [
                    sys.executable,
                    str(ORCHESTRATOR),
                    "--module", str(body.get("module", "Port")),
                    "--step", str(body.get("step", "1")),
                    "--sws-pages", str(body.get("sws_pages", "1-50")),
                    "--rm-pages", str(body.get("rm_pages", "268-286")),
                    "--layer", str(body.get("layer", "ALL")),
                ]
                if body.get("sws_pdf"):
                    cmd += ["--sws-pdf", str(body["sws_pdf"])]
            elif action == "tree_builder":
                cmd = [sys.executable, str(TREE_BUILDER)]
            elif action == "build":
                build_dir = AUTOSAR_DIR / "Build" / "out"
                cmd = ["cmake", "--build", str(build_dir)]
            elif action == "git_status":
                cmd = ["git", "status"]
            else:
                self._send_json({"ok": False, "message": f"Unknown action: {action}"}, 400)
                return

            ok, msg = run_command_async(cmd, extra_env)
            self._send_json({"ok": ok, "message": msg})
            return

        self.send_error(HTTPStatus.NOT_FOUND)


def main() -> None:
    port = int(os.getenv("WEB_UI_PORT", "8765"))
    server = ThreadingHTTPServer(("127.0.0.1", port), StudioHandler)
    url = f"http://127.0.0.1:{port}"
    print(f"AUTOSAR R25-11 Web UI running at {url} (Ctrl+C to stop)")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped Web UI.")


if __name__ == "__main__":
    main()
