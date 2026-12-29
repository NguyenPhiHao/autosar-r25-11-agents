from __future__ import annotations

import json
import os
import re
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
DESIGN_DIR = REPO_ROOT / "docs" / "system-analysis-design"
PROMPTS_R25_DIR = AGENTS_DIR / "prompts-autosar-r25-11"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_DIR = REPO_ROOT / "autosar-r25-11" / "STM32F407VG"
ORCHESTRATOR = SRC_AGENTS_DIR / "orchestrator.py"
TREE_BUILDER = SRC_AGENTS_DIR / "tree_builder.py"
DB_BUILDER = SRC_AGENTS_DIR / "db_builder_agent.py"
DB_EXCEL = SRC_AGENTS_DIR / "database_excel_agent.py"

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

V_AGENTS = [
    {"id": "01", "stage": "SWE.1", "name": "SRS Requirements Parser", "desc": "Đọc tài liệu SRS/RS và trích xuất toàn bộ yêu cầu chức năng & phi chức năng kèm mã SRS ID.", "out": "01_srs_reqs.md"},
    {"id": "02", "stage": "SWE.1", "name": "SWS Metadata & Version", "desc": "Trích xuất Module Name, Module ID, AUTOSAR Release (25.11.0), Dependencies & Header bắt buộc.", "out": "02_sws_meta.md"},
    {"id": "03", "stage": "SWE.1", "name": "SWS Error Codes (Ch.7)", "desc": "Trích xuất toàn bộ lỗi DET, Runtime, Transient & Extended Errors kèm mã hex, SWS ID & điều kiện kích hoạt.", "out": "03_sws_errors.md"},
    {"id": "04", "stage": "SWE.1", "name": "SWS Typedefs & APIs (Ch.8)", "desc": "Trích xuất Typedefs, Public APIs, Service IDs, Sync/Async, Reentrancy & hành vi từng hàm.", "out": "04_sws_apis.md"},
    {"id": "05", "stage": "SWE.1", "name": "SWS ECUC Config (Ch.10)", "desc": "Trích xuất ECUC Containers & Parameters theo Pre-Compile, Link-Time và Post-Build.", "out": "05_sws_ecuc.md"},
    {"id": "06", "stage": "SWE.1", "name": "Excel SSOT Builder", "desc": "Hợp nhất SRS/SWS thành file Excel 7 sheet làm Single Source of Truth tại docs/system-analysis-design/<mod>/.", "out": "06_excel_ssot_status.md"},
    {"id": "07", "stage": "SWE.2", "name": "RM0090 HW Functional", "desc": "Phân tích nguyên lý hoạt động ngoại vi, trình tự init & lưu ý/errata STM32F407VG từ rm0090.pdf.", "out": "07_rm0090_notes.md"},
    {"id": "08", "stage": "SWE.2", "name": "SVD Register Map", "desc": "Ánh xạ Base Address, Offset, Bitfield, Reset Value & kiểu truy cập (R/W/rc_w0/rc_w1) từ SVD.", "out": "08_svd_regmap.md"},
    {"id": "09", "stage": "SWE.2", "name": "Clock, PinMux & NVIC", "desc": "Thiết kế RCC Clock Enable bit, GPIO AF PinMux, kênh DMA & bảng vector ngắt NVIC.", "out": "09_clock_nvic.md"},
    {"id": "10", "stage": "SWE.2", "name": "SAD Architect (SWE.2)", "desc": "Xuất Software Architecture Design (SAD) chuẩn ASPICE SWE.2 gồm sơ đồ Mermaid Static/State/Sequence & Resource Budget.", "out": "10_sad_doc.md"},
    {"id": "11", "stage": "SWE.3", "name": "SDD Interface Designer", "desc": "Thiết kế chi tiết hợp đồng hàm nội bộ HLD <-> IPC <-> IP, kiểu trả về & Critical Section trước khi code.", "out": "11_sdd_interfaces.md"},
    {"id": "12", "stage": "SWE.3", "name": "IP_MCAL Codegen", "desc": "Sinh mã nguồn C/H tầng IP_MCAL thuần phần cứng STM32F407VG (cấm include Det.h/Dem.h).", "out": "12_code_ip.md"},
    {"id": "13", "stage": "SWE.3", "name": "IPC_MCAL Codegen", "desc": "Sinh mã nguồn C/H tầng IPC_MCAL (wrapper chuyển đổi kiểu & điều phối HLD <-> IP).", "out": "13_code_ipc.md"},
    {"id": "14", "stage": "SWE.3", "name": "HLD-MCAL Codegen", "desc": "Sinh mã nguồn C/H tầng HLD-MCAL đúng Public API AUTOSAR R25-11 (25.11.0), DET & MemMap.", "out": "14_code_hld.md"},
    {"id": "15", "stage": "SWE.3", "name": "Config Codegen", "desc": "Sinh các file cấu hình Config/<Mod>/{inc,src}/ (*_Cfg.h, *_Cfg.c, *_Lcfg.c, *_PBcfg.c).", "out": "15_code_cfg.md"},
    {"id": "16", "stage": "SWE.4", "name": "AUTOSAR R25-11 Audit", "desc": "Audit chữ ký API, Service ID, mã lỗi DET, thứ tự kiểm tra lỗi & version macro (25U, 11U, 0U).", "out": "16_autosar_audit.md"},
    {"id": "17", "stage": "SWE.4", "name": "MISRA C:2012 Audit", "desc": "Audit hậu tố U/UL, volatile, NULL_PTR, nhánh else/default đầy đủ & ép kiểu tường minh.", "out": "17_misra_audit.md"},
    {"id": "18", "stage": "SWE.4", "name": "HW Safety & Isolation", "desc": "Audit thao tác atomic (BSRR), cờ rc_w0/rc_w1, tránh read-modify-write lỗi & cô lập 3 tầng.", "out": "18_hw_safety.md"},
    {"id": "19", "stage": "SWE.4", "name": "Compiler Build Fixer", "desc": "Phân tích log biên dịch arm-none-eabi-gcc / CMake / Ninja và tự sinh bản vá trực tiếp.", "out": "19_build_fixer.md"},
    {"id": "20", "stage": "SWE.4", "name": "Unit Test Generator", "desc": "Sinh Unit Test (Unity/Ceedling) kiểm thử Normal Path, DET Error Path & Boundary Values.", "out": "20_unit_test.md"},
    {"id": "21", "stage": "SWE.4", "name": "Mock & Stub Generator", "desc": "Sinh Stub/Mock cho Det, Dem, SchM, Mcu & hàm tầng dưới để chạy Unit Test trên PC.", "out": "21_mock_stub.md"},
    {"id": "22", "stage": "SWE.5", "name": "Integration Test Plan", "desc": "Thiết kế kịch bản Integration Test kiểm chứng phối hợp HLD <-> IPC <-> IP <-> Config đối chiếu SAD (SWE.2).", "out": "22_integ_plan.md"},
    {"id": "23", "stage": "SWE.5", "name": "Integration & Smoke Test", "desc": "Sinh mã nguồn Integration Test & On-Target Smoke Test (`Test_<Mod>_OnTarget`) chạy trên STM32F407VG.", "out": "23_integ_test.md"},
    {"id": "24", "stage": "SWE.6", "name": "Qualification Test Spec", "desc": "Sinh Software Qualification Test Specification đối chiếu ngược yêu cầu SWE.1 (SRS/SWS).", "out": "24_qual_spec.md"},
    {"id": "25", "stage": "SWE.6", "name": "Bi-directional RTM", "desc": "Lập Ma trận truy vết 2 chiều đầy đủ: SRS <-> SWS <-> SAD <-> Code <-> Unit/Integration Test.", "out": "25_rtm_matrix.md"},
    {"id": "26", "stage": "SWE.6", "name": "Release & CMake Doc", "desc": "Tổng hợp hướng dẫn CMakeLists.txt, CHANGELOG, danh sách file xuất & báo cáo nghiệm thu V-Model.", "out": "26_release_pkg.md"},
]

JOB_LOCK = threading.Lock()
JOB_STATE: dict[str, object] = {"running": False, "exit_code": None, "last_tokens": "", "logs": []}
ACTIVE_PROC: subprocess.Popen[str] | None = None
TOKEN_RE = re.compile(r"\[TOKENS\]\s*(.+)")


def list_sws_pdfs() -> list[str]:
    return sorted(p.name for p in DOCS_AUTOSAR_DIR.rglob("*.pdf")) if DOCS_AUTOSAR_DIR.exists() else []


def get_agent_statuses(mod_id: str) -> list[dict[str, object]]:
    ml = mod_id.lower()
    mod_state = STATE_DIR / ml
    mod_design = DESIGN_DIR / ml
    rows = []
    for a in V_AGENTS:
        if a["id"] == "06":
            out_p = mod_design / f"{ml}_SWS_R25_11.xlsx"
            view_p = ""
        elif a["id"] == "10":
            out_p = mod_design / f"{ml}_SAD_R25_11.md"
            view_p = out_p.relative_to(REPO_ROOT).as_posix() if out_p.exists() else ""
        else:
            out_p = mod_state / a["out"]
            view_p = out_p.relative_to(REPO_ROOT).as_posix() if out_p.exists() else ""
        rows.append({**a, "done": out_p.exists(), "view_path": view_p})
    return rows


def build_planned_files(mod_id: str) -> list[dict[str, object]]:
    m, ml = mod_id, mod_id.lower()
    plan = [
        ("HLD", "inc", f"{m}.h", f"MCAL/HLD-MCAL/{m}/inc/{m}.h"),
        ("HLD", "inc", f"{m}_Types.h", f"MCAL/HLD-MCAL/{m}/inc/{m}_Types.h"),
        ("HLD", "inc", f"{m}_VersionInfo.h", f"MCAL/HLD-MCAL/{m}/inc/{m}_VersionInfo.h"),
        ("HLD", "src", f"{m}.c", f"MCAL/HLD-MCAL/{m}/src/{m}.c"),
        ("IPC", "inc", f"{m}_Ipc.h", f"MCAL/IPC_MCAL/{m}/inc/{m}_Ipc.h"),
        ("IPC", "inc", f"{m}_Ipc_Types.h", f"MCAL/IPC_MCAL/{m}/inc/{m}_Ipc_Types.h"),
        ("IPC", "src", f"{m}_Ipc.c", f"MCAL/IPC_MCAL/{m}/src/{m}_Ipc.c"),
        ("IP", "inc", f"{m}_Gpio_Ip.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip.h"),
        ("IP", "inc", f"{m}_Gpio_Ip_Types.h", f"MCAL/IP_MCAL/{m}/inc/{m}_Gpio_Ip_Types.h"),
        ("IP", "src", f"{m}_Gpio_Ip.c", f"MCAL/IP_MCAL/{m}/src/{m}_Gpio_Ip.c"),
        ("Config", "inc", f"{m}_Cfg.h", f"Config/{m}/inc/{m}_Cfg.h"),
        ("Config", "src", f"{m}_PBcfg.c", f"Config/{m}/src/{m}_PBcfg.c"),
    ]
    rows = []
    for layer, sub, fname, rel in plan:
        p = PROMPTS_R25_DIR / f"autosar-{layer}" / ml / sub / f"{fname}.md"
        c = AUTOSAR_DIR / rel
        rows.append({
            "layer": layer, "sub": sub, "name": fname,
            "has_prompt": layer != "Config" and p.exists(),
            "prompt_path": p.relative_to(REPO_ROOT).as_posix() if (layer != "Config" and p.exists()) else "",
            "is_generated": c.exists(),
            "generated_path": c.relative_to(REPO_ROOT).as_posix() if c.exists() else "",
        })
    return rows


def run_async(cmd: list[str], extra_env: dict[str, str] | None = None) -> tuple[bool, str]:
    global ACTIVE_PROC
    with JOB_LOCK:
        if JOB_STATE["running"]:
            return False, "Đang có Agent chạy. Hãy đợi xong hoặc bấm Dừng."
        JOB_STATE["running"] = True
        JOB_STATE["exit_code"] = None
        JOB_STATE["logs"] = [f"[{time.strftime('%H:%M:%S')}] $ {' '.join(cmd)}"]

    def worker() -> None:
        global ACTIVE_PROC
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        if extra_env:
            env.update(extra_env)
        try:
            proc = subprocess.Popen(
                cmd, cwd=str(REPO_ROOT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, encoding="utf-8", errors="replace", env=env,
            )
            ACTIVE_PROC = proc
            assert proc.stdout is not None
            for line in proc.stdout:
                clean = line.rstrip("\r\n")
                m = TOKEN_RE.search(clean)
                with JOB_LOCK:
                    if m:
                        JOB_STATE["last_tokens"] = m.group(1)
                    JOB_STATE["logs"].append(clean)
                    if len(JOB_STATE["logs"]) > 1400:
                        JOB_STATE["logs"] = JOB_STATE["logs"][-1100:]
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


HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>AUTOSAR R25-11 V-Model Studio v6.2 — Light Edition</title>
<style>
  :root {
    --bg: #f3f6fb;
    --surface: #ffffff;
    --surface-soft: #f8fafc;
    --surface-hover: #f1f5f9;
    --border: #e2e8f0;
    --border-strong: #cbd5e1;

    --text: #0f172a;
    --text-2: #334155;
    --muted: #64748b;

    --primary: #2563eb;
    --primary-hover: #1d4ed8;
    --primary-soft: #eff6ff;
    --primary-border: #bfdbfe;

    --success: #059669;
    --success-soft: #ecfdf5;
    --success-border: #a7f3d0;
    --success-text: #065f46;

    --info: #0284c7;
    --info-soft: #f0f9ff;
    --info-border: #bae6fd;
    --info-text: #0369a1;

    --warn: #d97706;
    --warn-soft: #fffbeb;
    --warn-border: #fde68a;
    --warn-text: #92400e;

    --danger: #dc2626;
    --danger-soft: #fef2f2;
    --danger-border: #fecaca;
    --danger-text: #b91c1c;

    --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
    --shadow-md: 0 1px 3px rgba(15, 23, 42, 0.06), 0 6px 16px rgba(15, 23, 42, 0.04);

    --radius: 12px;
    --radius-sm: 8px;
    --font: "Segoe UI", system-ui, -apple-system, Roboto, sans-serif;
    --mono: "Cascadia Code", Consolas, "JetBrains Mono", monospace;
  }

  * { box-sizing: border-box; }

  body {
    margin: 0;
    font-family: var(--font);
    background: var(--bg);
    color: var(--text);
    height: 100vh;
    display: grid;
    grid-template-rows: 60px 1fr;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }

  /* ===== Scrollbar ===== */
  ::-webkit-scrollbar { width: 8px; height: 8px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 999px; border: 2px solid transparent; background-clip: content-box; }
  ::-webkit-scrollbar-thumb:hover { background: #94a3b8; border: 2px solid transparent; background-clip: content-box; }

  /* ===== Header ===== */
  header {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    box-shadow: var(--shadow-sm);
    z-index: 10;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
  }
  .logo {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: linear-gradient(135deg, #2563eb, #0284c7);
    color: #fff;
    display: grid;
    place-items: center;
    flex-shrink: 0;
    box-shadow: 0 3px 8px rgba(37, 99, 235, 0.25);
  }
  .brand-title {
    font-weight: 800;
    font-size: 15px;
    letter-spacing: -0.02em;
    color: var(--text);
    white-space: nowrap;
  }
  .ver-badge {
    font-size: 10.5px;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 6px;
    background: var(--primary-soft);
    color: var(--primary);
    border: 1px solid var(--primary-border);
  }
  .pill {
    font-size: 11.5px;
    padding: 4px 10px;
    border-radius: 999px;
    font-weight: 600;
    background: var(--surface-soft);
    color: var(--text-2);
    border: 1px solid var(--border);
    white-space: nowrap;
  }
  .pill-mod {
    background: var(--primary-soft);
    color: var(--primary);
    border-color: var(--primary-border);
    font-weight: 700;
  }
  .pill-tok {
    background: var(--success-soft);
    color: var(--success-text);
    border-color: var(--success-border);
    font-family: var(--mono);
    font-size: 11px;
    max-width: 360px;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .hdr-r {
    display: flex;
    align-items: center;
    gap: 7px;
    flex-shrink: 0;
  }
  .hdr-sep {
    width: 1px;
    height: 22px;
    background: var(--border);
    margin: 0 2px;
  }

  /* ===== Form controls & Buttons ===== */
  select, input[type="text"] {
    background: var(--surface-soft);
    color: var(--text);
    border: 1px solid var(--border-strong);
    border-radius: var(--radius-sm);
    padding: 7px 10px;
    font-size: 12.5px;
    font-family: var(--font);
    outline: none;
    transition: border-color .15s, box-shadow .15s, background .15s;
  }
  select:hover, input[type="text"]:hover {
    border-color: #94a3b8;
  }
  select:focus, input[type="text"]:focus {
    background: var(--surface);
    border-color: var(--primary);
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  }

  button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--text-2);
    padding: 6px 12px;
    border-radius: var(--radius-sm);
    font-size: 12.5px;
    font-weight: 600;
    font-family: var(--font);
    cursor: pointer;
    transition: all .14s ease;
    white-space: nowrap;
  }
  button:hover:not(:disabled) {
    background: var(--surface-hover);
    border-color: #94a3b8;
    color: var(--text);
  }
  button:active:not(:disabled) {
    transform: translateY(1px);
  }
  button:disabled {
    opacity: 0.45;
    cursor: not-allowed;
  }

  .btn-info {
    background: var(--info-soft);
    border-color: var(--info-border);
    color: var(--info-text);
  }
  .btn-info:hover:not(:disabled) {
    background: #e0f2fe;
    border-color: #7dd3fc;
    color: #075985;
  }
  .btn-green {
    background: var(--success-soft);
    border-color: var(--success-border);
    color: var(--success-text);
  }
  .btn-green:hover:not(:disabled) {
    background: #d1fae5;
    border-color: #6ee7b7;
    color: #064e3b;
  }
  .btn-red {
    background: var(--danger-soft);
    border-color: var(--danger-border);
    color: var(--danger-text);
  }
  .btn-red:hover:not(:disabled) {
    background: #fee2e2;
    border-color: #fca5a5;
    color: #991b1b;
  }
  .btn-primary {
    background: var(--primary);
    border-color: var(--primary);
    color: #ffffff;
    box-shadow: 0 1px 2px rgba(37, 99, 235, 0.25);
  }
  .btn-primary:hover:not(:disabled) {
    background: var(--primary-hover);
    border-color: var(--primary-hover);
    color: #ffffff;
  }

  /* ===== Layout ===== */
  main {
    display: grid;
    grid-template-columns: 310px 1fr;
    gap: 14px;
    padding: 14px 16px;
    height: calc(100vh - 60px);
    overflow: hidden;
  }

  /* ===== Sidebar ===== */
  aside {
    display: flex;
    flex-direction: column;
    gap: 12px;
    min-height: 0;
    overflow: hidden;
  }
  .side-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    box-shadow: var(--shadow-md);
    display: flex;
    flex-direction: column;
    min-height: 0;
    overflow: hidden;
  }
  .side-card.grow { flex: 1; }
  .box-h {
    padding: 11px 14px;
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    background: var(--surface-soft);
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .box-h .cnt-badge {
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
    color: var(--primary);
    background: var(--primary-soft);
    border: 1px solid var(--primary-border);
    padding: 1px 7px;
    border-radius: 999px;
  }

  .picker-wrap { padding: 12px 14px; }
  .picker-select {
    width: 100%;
    background: var(--primary-soft);
    color: var(--text);
    border: 1.5px solid var(--primary-border);
    border-radius: var(--radius-sm);
    padding: 9px 11px;
    font-size: 13.5px;
    font-weight: 700;
    cursor: pointer;
  }
  .picker-select:focus {
    background: var(--surface);
    border-color: var(--primary);
  }
  .picker-sub {
    margin-top: 8px;
    font-size: 12px;
    color: var(--muted);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .mini-prog {
    margin-top: 8px;
    width: 100%;
    height: 6px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
  }
  .mini-prog-fill {
    height: 100%;
    background: linear-gradient(90deg, #2563eb, #059669);
    border-radius: 999px;
    transition: width .3s ease;
  }

  .plan {
    overflow-y: auto;
    overflow-x: hidden;
    padding: 10px 12px;
    flex: 1;
  }
  .lgrp { margin-bottom: 11px; }
  .lgrp:last-child { margin-bottom: 0; }
  .lh {
    font-size: 10.5px;
    font-weight: 800;
    color: var(--text-2);
    margin-bottom: 5px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  .lh-left { display: flex; align-items: center; gap: 6px; }
  .ldot { width: 8px; height: 8px; border-radius: 999px; display: inline-block; }
  .dot-HLD { background: #2563eb; }
  .dot-IPC { background: #0284c7; }
  .dot-IP { background: #7c3aed; }
  .dot-Config { background: #d97706; }
  .prow {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    padding: 6px 9px;
    border-radius: 7px;
    margin-bottom: 4px;
    background: var(--surface-soft);
    border: 1px solid var(--border);
    font-size: 11.5px;
    transition: border-color .12s, background .12s;
  }
  .prow:hover {
    background: var(--surface);
    border-color: var(--border-strong);
  }
  .pname {
    font-family: var(--mono);
    color: var(--text-2);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .ptags { display: flex; gap: 4px; flex-shrink: 0; }
  .tag {
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 5px;
    font-weight: 700;
    font-family: var(--mono);
    border: 1px solid transparent;
  }
  .ok-p {
    background: var(--primary-soft);
    color: var(--primary);
    border-color: var(--primary-border);
    cursor: pointer;
  }
  .ok-p:hover { background: #dbeafe; }
  .ok-c {
    background: var(--success-soft);
    color: var(--success-text);
    border-color: var(--success-border);
    cursor: pointer;
  }
  .ok-c:hover { background: #d1fae5; }
  .no {
    background: #f1f5f9;
    color: #94a3b8;
    border-color: #e2e8f0;
  }

  /* ===== Workspace ===== */
  .ws {
    display: grid;
    grid-template-rows: auto auto 1fr;
    gap: 12px;
    min-width: 0;
    min-height: 0;
    overflow: hidden;
  }

  .toolbar {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 16px;
    display: grid;
    grid-template-columns: 1.15fr 1.45fr 0.55fr 0.55fr auto;
    gap: 12px;
    align-items: end;
    box-shadow: var(--shadow-md);
  }
  label {
    display: block;
    font-size: 11px;
    color: var(--muted);
    margin-bottom: 5px;
    font-weight: 700;
    letter-spacing: 0.01em;
  }
  .toolbar select, .toolbar input {
    width: 100%;
    height: 36px;
  }
  .swe-select {
    background: var(--primary-soft) !important;
    border-color: var(--primary-border) !important;
    color: #1e3a8a !important;
    font-weight: 700 !important;
  }

  /* ===== Agents Panel ===== */
  .ag-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 13px 16px;
    box-shadow: var(--shadow-md);
  }
  .ag-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 11px;
  }
  .ag-head-left {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }
  #stageTitle {
    font-size: 14px;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -0.01em;
  }
  .prog-track {
    width: 140px;
    height: 7px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
    display: inline-block;
  }
  .prog-fill {
    height: 100%;
    background: linear-gradient(90deg, #10b981, #0ea5e9);
    border-radius: 999px;
    transition: width .3s ease;
  }
  .ag-head-actions {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }
  .btn-stage {
    padding: 6px 12px;
    font-size: 12px;
    border-radius: 8px;
    background: var(--primary-soft);
    border-color: var(--primary-border);
    color: var(--primary);
    font-weight: 700;
  }
  .btn-stage:hover:not(:disabled) {
    background: #dbeafe;
    border-color: #93c5fd;
    color: #1d4ed8;
  }

  .vtask-carousel {
    display: grid;
    grid-template-columns: 42px minmax(0, 1fr) 42px;
    gap: 10px;
    align-items: stretch;
  }
  .nav-arrow {
    width: 42px;
    padding: 0;
    border-radius: 10px;
    font-size: 22px;
    font-weight: 700;
    line-height: 1;
    color: var(--primary);
    background: var(--surface-soft);
    border: 1.5px solid var(--border-strong);
  }
  .nav-arrow:hover:not(:disabled) {
    background: var(--primary-soft);
    border-color: var(--primary);
    color: var(--primary-hover);
  }
  .nav-arrow:disabled {
    color: #cbd5e1;
    background: #f8fafc;
    border-color: var(--border);
  }

  .vtask-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 4px solid #cbd5e1;
    border-radius: 12px;
    padding: 14px 18px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 12px;
    min-height: 118px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    transition: border-color .15s, background .15s;
  }
  .vtask-card.done {
    border-color: var(--success-border);
    border-left-color: var(--success);
    background: linear-gradient(135deg, #f0fdf4 0%, #ffffff 55%);
  }
  .vtask-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }
  .vtask-left {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
  }
  .ag-id {
    font-family: var(--mono);
    font-size: 12px;
    font-weight: 800;
    color: var(--primary);
    background: var(--primary-soft);
    border: 1px solid var(--primary-border);
    padding: 3px 9px;
    border-radius: 7px;
    flex-shrink: 0;
  }
  .ag-title {
    font-size: 15px;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -0.01em;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .vtask-right {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }
  .vtask-idx {
    font-family: var(--mono);
    font-size: 11.5px;
    font-weight: 700;
    color: var(--muted);
    background: #f1f5f9;
    border: 1px solid var(--border);
    padding: 2px 8px;
    border-radius: 999px;
  }
  .ag-b {
    font-size: 10.5px;
    padding: 3px 9px;
    border-radius: 999px;
    font-weight: 700;
    letter-spacing: 0.03em;
  }
  .b-ok {
    background: var(--success-soft);
    color: var(--success-text);
    border: 1px solid var(--success-border);
  }
  .b-w {
    background: #f1f5f9;
    color: var(--muted);
    border: 1px solid var(--border);
  }
  .ag-d {
    font-size: 13px;
    color: var(--text-2);
    line-height: 1.5;
  }
  .vtask-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    padding-top: 2px;
  }
  .vtask-dots {
    display: flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }
  .vdot {
    font-family: var(--mono);
    font-size: 10.5px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: var(--surface-soft);
    color: var(--muted);
    cursor: pointer;
    transition: all .14s;
  }
  .vdot:hover {
    border-color: var(--primary-border);
    color: var(--primary);
  }
  .vdot.done {
    background: var(--success-soft);
    border-color: var(--success-border);
    color: var(--success-text);
  }
  .vdot.active {
    background: var(--primary);
    border-color: var(--primary);
    color: #ffffff;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
  }
  .ag-act {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .btn-run {
    padding: 6px 14px;
    font-size: 12.5px;
    border-radius: 8px;
    background: var(--primary-soft);
    border-color: var(--primary-border);
    color: var(--primary);
    font-weight: 700;
  }
  .btn-run:hover:not(:disabled) {
    background: var(--primary);
    border-color: var(--primary);
    color: #fff;
  }
  .btn-view {
    padding: 6px 12px;
    font-size: 12.5px;
    border-radius: 8px;
  }

  /* ===== Bottom Split Panes ===== */
  .bottom {
    display: grid;
    grid-template-columns: 1.1fr 1fr;
    gap: 12px;
    min-height: 0;
  }
  .pane {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    display: flex;
    flex-direction: column;
    min-height: 0;
    overflow: hidden;
    box-shadow: var(--shadow-md);
  }
  .pane-h {
    padding: 9px 14px;
    background: var(--surface-soft);
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    font-weight: 700;
    color: var(--text-2);
  }
  .pane-tools { display: flex; align-items: center; gap: 6px; }
  .btn-xs {
    padding: 3px 8px;
    font-size: 11px;
    border-radius: 6px;
    font-weight: 600;
  }
  pre.con {
    flex: 1;
    margin: 0;
    padding: 12px 14px;
    overflow: auto;
    background: #fcfdff;
    font-family: var(--mono);
    font-size: 11.6px;
    line-height: 1.55;
    color: #1e293b;
    white-space: pre-wrap;
    word-break: break-word;
  }

  .st {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 10.5px;
    padding: 3px 9px;
    border-radius: 999px;
    font-weight: 700;
    border: 1px solid transparent;
  }
  .st::before {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 999px;
    background: currentColor;
  }
  .st-idle { background: #f1f5f9; color: #64748b; border-color: #e2e8f0; }
  .st-run { background: var(--warn-soft); color: var(--warn-text); border-color: var(--warn-border); }
  .st-ok { background: var(--success-soft); color: var(--success-text); border-color: var(--success-border); }
  .st-err { background: var(--danger-soft); color: var(--danger-text); border-color: var(--danger-border); }

  @media (max-width: 1200px) {
    .ag-title { font-size: 13.5px; }
    .toolbar { grid-template-columns: 1fr 1fr; }
    .pill-tok { display: none; }
  }
</style>
</head>
<body>
<header>
  <div class="brand">
    <div class="logo" aria-hidden="true">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2 2 7l10 5 10-5-10-5Z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>
      </svg>
    </div>
    <span class="brand-title">AUTOSAR R25-11 Studio</span>
    <span class="ver-badge">v6.2</span>
    <span class="pill">26 Agents · SWE.1–SWE.6</span>
    <span class="pill pill-mod" id="modBadge">Port</span>
    <span class="pill pill-tok" id="tokBadge" title="Token sử dụng lần chạy gần nhất">Tokens: —</span>
  </div>
  <div class="hdr-r">
    <select id="modelSelect" title="Chọn model Gemini">
      <option value="gemini-3.7-flash">gemini-3.7-flash</option>
      <option value="gemini-3.8-flash">gemini-3.8-flash</option>
      <option value="gemini-3.6-flash">gemini-3.6-flash</option>
      <option value="gemini-3.5-flash">gemini-3.5-flash</option>
      <option value="gemini-2.5-flash">gemini-2.5-flash</option>
      <option value="gemini-3.1-flash-lite">gemini-3.1-flash-lite</option>
    </select>
    <div class="hdr-sep"></div>
    <button class="btn-info" onclick="runTool('build_db')" title="Tiền xử lý Database (0 token)">DB (0 tok)</button>
    <button class="btn-info" onclick="runTool('db_excel')" title="Tạo database_<mod>_autosar.xlsx">DB Excel</button>
    <button onclick="runTool('tree_builder')">Sync Tree</button>
    <button class="btn-green" onclick="runTool('build')">Build</button>
    <button onclick="runTool('git_status')">Git</button>
    <button class="btn-red" id="stopBtn" onclick="stopJob()" disabled>Dừng</button>
  </div>
</header>

<main>
  <aside>
    <div class="side-card">
      <div class="box-h">
        <span>1. Module MCAL</span>
        <span class="cnt-badge" id="modDoneText">0/26</span>
      </div>
      <div class="picker-wrap">
        <select id="modSelect" class="picker-select" onchange="selectMod(this.value)"></select>
        <div class="picker-sub">
          <span id="modDescText">—</span>
          <span id="modPctText" style="font-family:var(--mono);font-weight:700;color:var(--text-2)">0%</span>
        </div>
        <div class="mini-prog"><div class="mini-prog-fill" id="modProgFill" style="width:0%"></div></div>
      </div>
    </div>

    <div class="side-card grow">
      <div class="box-h">
        <span id="planTitle">2. File sẽ tạo (Port)</span>
        <span style="font-family:var(--mono)">P · C</span>
      </div>
      <div class="plan" id="planList"></div>
    </div>
  </aside>

  <section class="ws">
    <div class="toolbar">
      <div>
        <label for="sweSelect">V-Model Stage (SWE.1 – SWE.6)</label>
        <select id="sweSelect" class="swe-select" onchange="pickStage(this.value)"></select>
      </div>
      <div>
        <label for="pdfSelect">Tài liệu SWS PDF (docs/docs-autosar/autosar_r25_11/)</label>
        <select id="pdfSelect"></select>
      </div>
      <div>
        <label for="swsPages">Trang SWS</label>
        <input type="text" id="swsPages" value="1-50" />
      </div>
      <div>
        <label for="rmPages">Trang RM0090</label>
        <input type="text" id="rmPages" value="268-286" />
      </div>
      <button style="height:36px" onclick="refreshAll()">↻ Làm mới</button>
    </div>

    <div class="ag-panel">
      <div class="ag-head">
        <div class="ag-head-left">
          <span id="stageTitle">SWE.1 — Requirements &amp; Excel</span>
          <span class="prog-track"><span class="prog-fill" id="stageProg" style="width:0%"></span></span>
          <span class="pill pill-tok" id="sweDoneBadge">0/0</span>
        </div>
        <div class="ag-head-actions">
          <button class="btn-stage" onclick="runStage()" title="Chạy toàn bộ các V-Task trong SWE đang chọn">▶ Chạy SWE này</button>
          <button class="btn-primary" onclick="runAllSWE()" title="Chạy tuần tự tất cả 26 Agent từ SWE.1 đến SWE.6">⏩ Chạy tất cả SWE</button>
        </div>
      </div>
      <div id="agGrid"></div>
    </div>

    <div class="bottom">
      <div class="pane">
        <div class="pane-h">
          <span>Console Output (Real-time)</span>
          <div class="pane-tools">
            <button class="btn-xs" onclick="clearCon()">Xoá log</button>
            <span id="jobBadge" class="st st-idle">IDLE</span>
          </div>
        </div>
        <pre class="con" id="conOut">Chọn Module MCAL ở cột trái → chọn V-Model Stage (SWE.1–SWE.6) → bấm "▶ Chạy" ở đúng Agent cần chạy.</pre>
      </div>
      <div class="pane">
        <div class="pane-h">
          <span id="vTitle" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Xem nhanh file (SAD / Code / RTM)</span>
          <button class="btn-xs" onclick="copyV()" id="copyBtn">Copy</button>
        </div>
        <pre class="con" id="vBody">Bấm "Xem" trên từng thẻ Agent hoặc nút P✓ / C✓ ở cột trái để xem nhanh nội dung file.</pre>
      </div>
    </div>
  </section>
</main>

<script>
const STAGES = [
  { id: "SWE.1", name: "Requirements & Excel" },
  { id: "SWE.2", name: "Architecture & SAD" },
  { id: "SWE.3", name: "SDD & 3-Layer Code" },
  { id: "SWE.4", name: "Audit, Build & UnitTest" },
  { id: "SWE.5", name: "Integration Test" },
  { id: "SWE.6", name: "Qualify, RTM & Release" },
];

let modules = [], pdfs = [], agents = [], selectedMod = "Port", activeStage = "SWE.1", activeTaskIdx = 0;
const api = async (u, o) => (await fetch(u, o)).json();

async function init() {
  const d = await api("/api/bootstrap");
  modules = d.modules; pdfs = d.pdfs;
  if (d.default_model) {
    const s = document.getElementById("modelSelect");
    if ([...s.options].some(o => o.value === d.default_model)) s.value = d.default_model;
  }
  document.getElementById("pdfSelect").innerHTML = pdfs.map(p => `<option value="${p}">${p}</option>`).join("");
  renderModules();
  await selectMod(selectedMod);
  poll();
  setInterval(poll, 900);
}

function renderModules() {
  const sel = document.getElementById("modSelect");
  sel.innerHTML = modules.map(m =>
    `<option value="${m.id}" ${m.id === selectedMod ? "selected" : ""}>${m.id} (${m.done}/26) — ${m.desc}</option>`
  ).join("");
  const cur = modules.find(x => x.id === selectedMod);
  if (cur) {
    const pct = Math.round((cur.done / 26) * 100);
    document.getElementById("modDoneText").textContent = `${cur.done}/26`;
    document.getElementById("modDescText").textContent = cur.desc;
    document.getElementById("modPctText").textContent = `${pct}%`;
    document.getElementById("modProgFill").style.width = `${pct}%`;
  }
}

function renderVBar() {
  const sel = document.getElementById("sweSelect");
  sel.innerHTML = STAGES.map(s => {
    const grp = agents.filter(a => a.stage === s.id);
    const done = grp.filter(a => a.done).length;
    return `<option value="${s.id}" ${activeStage === s.id ? "selected" : ""}>${s.id} — ${s.name} (${done}/${grp.length})</option>`;
  }).join("");
  const cg = agents.filter(a => a.stage === activeStage);
  const dn = cg.filter(a => a.done).length;
  document.getElementById("sweDoneBadge").textContent = `${dn}/${cg.length}`;
  const pct = cg.length ? Math.round((dn / cg.length) * 100) : 0;
  document.getElementById("stageProg").style.width = `${pct}%`;
}

function pickStage(st) { activeStage = st; activeTaskIdx = 0; renderVBar(); renderAgents(); }
function stepTask(delta) {
  const list = agents.filter(a => a.stage === activeStage);
  if (!list.length) return;
  activeTaskIdx = (activeTaskIdx + delta + list.length) % list.length;
  renderAgents();
}
function jumpTask(idx) { activeTaskIdx = idx; renderAgents(); }

function renderAgents() {
  const info = STAGES.find(x => x.id === activeStage);
  document.getElementById("stageTitle").textContent = `${activeStage} — ${info.name}`;
  const list = agents.filter(a => a.stage === activeStage);
  if (!list.length) {
    document.getElementById("agGrid").innerHTML = "";
    return;
  }
  if (activeTaskIdx >= list.length) activeTaskIdx = list.length - 1;
  if (activeTaskIdx < 0) activeTaskIdx = 0;
  const a = list[activeTaskIdx];
  const dots = list.map((it, idx) =>
    `<button class="vdot ${it.done ? "done" : ""} ${idx === activeTaskIdx ? "active" : ""}" onclick="jumpTask(${idx})" title="V${it.id}: ${it.name}">V${it.id}</button>`
  ).join("");
  const multi = list.length > 1;
  document.getElementById("agGrid").innerHTML = `
    <div class="vtask-carousel">
      <button class="nav-arrow" onclick="stepTask(-1)" ${multi ? "" : "disabled"} title="V-Task trước (phím ←)">‹</button>
      <div class="vtask-card ${a.done ? "done" : ""}">
        <div class="vtask-top">
          <div class="vtask-left">
            <span class="ag-id">V${a.id}</span>
            <span class="ag-title">${a.name}</span>
          </div>
          <div class="vtask-right">
            <span class="vtask-idx">${activeTaskIdx + 1} / ${list.length}</span>
            <span class="ag-b ${a.done ? "b-ok" : "b-w"}">${a.done ? "DONE" : "WAIT"}</span>
          </div>
        </div>
        <div class="ag-d">${a.desc}</div>
        <div class="vtask-bottom">
          <div class="vtask-dots">${dots}</div>
          <div class="ag-act">
            ${a.view_path ? `<button class="btn-view" onclick="viewFile('${a.view_path}')">Xem</button>` : ""}
            <button class="btn-run" onclick="runAgent('${a.id}')">▶ Chạy V${a.id}</button>
          </div>
        </div>
      </div>
      <button class="nav-arrow" onclick="stepTask(1)" ${multi ? "" : "disabled"} title="V-Task tiếp theo (phím →)">›</button>
    </div>`;
}

async function selectMod(id) {
  selectedMod = id;
  document.getElementById("modBadge").textContent = id;
  document.getElementById("planTitle").textContent = `2. File sẽ tạo (${id})`;
  renderModules();
  const m = modules.find(x => x.id === id);
  if (m) {
    document.getElementById("rmPages").value = m.rm_pages;
    const hit = pdfs.find(p => p.toLowerCase().includes(m.pdf_hint.toLowerCase()));
    if (hit) document.getElementById("pdfSelect").value = hit;
  }
  await refreshMod();
}

async function refreshMod() {
  const [ag, pl] = await Promise.all([
    api(`/api/agents?module=${encodeURIComponent(selectedMod)}`),
    api(`/api/planned_files?module=${encodeURIComponent(selectedMod)}`),
  ]);
  agents = ag.agents;
  renderVBar();
  renderAgents();
  const groups = ["HLD", "IPC", "IP", "Config"];
  document.getElementById("planList").innerHTML = groups.map(g => {
    const items = pl.files.filter(f => f.layer === g);
    const done = items.filter(x => x.is_generated).length;
    return `<div class="lgrp">
      <div class="lh">
        <span class="lh-left"><span class="ldot dot-${g}"></span>${g}</span>
        <span style="font-family:var(--mono);color:var(--muted)">${done}/${items.length}</span>
      </div>` +
      items.map(f => `<div class="prow">
        <div class="pname" title="${f.sub}/${f.name}">${f.sub}/${f.name}</div>
        <div class="ptags">
          ${f.has_prompt ? `<span class="tag ok-p" onclick="viewFile('${f.prompt_path}')" title="Xem prompt">P✓</span>` : `<span class="tag no">P-</span>`}
          ${f.is_generated ? `<span class="tag ok-c" onclick="viewFile('${f.generated_path}')" title="Xem code">C✓</span>` : `<span class="tag no">C-</span>`}
        </div>
      </div>`).join("") + `</div>`;
  }).join("");
}

async function refreshAll() {
  const d = await api("/api/bootstrap");
  modules = d.modules; renderModules(); await refreshMod();
}

async function viewFile(rel) {
  document.getElementById("vTitle").textContent = rel;
  const d = await api(`/api/file?path=${encodeURIComponent(rel)}`);
  document.getElementById("vBody").textContent = d.content || "(Trống)";
}

function copyV() {
  navigator.clipboard?.writeText(document.getElementById("vBody").textContent);
  const btn = document.getElementById("copyBtn");
  btn.textContent = "Đã copy";
  setTimeout(() => { btn.textContent = "Copy"; }, 1200);
}

function clearCon() {
  document.getElementById("conOut").textContent = "";
}

async function runAgent(aid) {
  const r = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      action: "agent", agent: aid, module: selectedMod,
      sws_pdf: document.getElementById("pdfSelect").value,
      sws_pages: document.getElementById("swsPages").value.trim() || "1-50",
      rm_pages: document.getElementById("rmPages").value.trim() || "268-286",
      model: document.getElementById("modelSelect").value,
    })
  });
  if (!r.ok) alert(r.message);
  poll();
}

async function runAllSWE() {
  if (!confirm(`Chạy TẤT CẢ 6 SWE (26 Agent V01–V26) cho module ${selectedMod}?\nQuá trình này có thể tốn nhiều token.`)) return;
  const r = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      action: "stage", stage: "ALL", module: selectedMod,
      sws_pdf: document.getElementById("pdfSelect").value,
      sws_pages: document.getElementById("swsPages").value.trim() || "1-50",
      rm_pages: document.getElementById("rmPages").value.trim() || "268-286",
      model: document.getElementById("modelSelect").value,
    })
  });
  if (!r.ok) alert(r.message);
  poll();
}

document.addEventListener("keydown", (e) => {
  const tag = (e.target && e.target.tagName || "").toLowerCase();
  if (tag === "input" || tag === "select" || tag === "textarea") return;
  if (e.key === "ArrowLeft") stepTask(-1);
  if (e.key === "ArrowRight") stepTask(1);
});

async function runStage() {
  const r = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      action: "stage", stage: activeStage, module: selectedMod,
      sws_pdf: document.getElementById("pdfSelect").value,
      sws_pages: document.getElementById("swsPages").value.trim() || "1-50",
      rm_pages: document.getElementById("rmPages").value.trim() || "268-286",
      model: document.getElementById("modelSelect").value,
    })
  });
  if (!r.ok) alert(r.message);
  poll();
}

async function runTool(action) {
  const r = await api("/api/run", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      action, module: selectedMod,
      sws_pdf: document.getElementById("pdfSelect").value,
      sws_pages: document.getElementById("swsPages").value.trim() || "1-25",
      rm_pages: document.getElementById("rmPages").value.trim() || "268-286",
      model: document.getElementById("modelSelect").value,
    })
  });
  if (!r.ok) alert(r.message);
  poll();
}

async function stopJob() { await api("/api/stop", { method: "POST" }); poll(); }

let wasRun = false;
async function poll() {
  const d = await api("/api/status");
  if (d.logs.length) {
    const el = document.getElementById("conOut");
    el.textContent = d.logs.join("\n");
    el.scrollTop = el.scrollHeight;
  }
  if (d.last_tokens) {
    const tb = document.getElementById("tokBadge");
    tb.textContent = `Tokens: ${d.last_tokens}`;
    tb.title = d.last_tokens;
  }
  const b = document.getElementById("jobBadge");
  document.getElementById("stopBtn").disabled = !d.running;
  if (d.running) { b.className = "st st-run"; b.textContent = "RUNNING"; }
  else if (d.exit_code === 0) { b.className = "st st-ok"; b.textContent = "SUCCESS"; }
  else if (d.exit_code !== null) { b.className = "st st-err"; b.textContent = `ERROR (${d.exit_code})`; }
  else { b.className = "st st-idle"; b.textContent = "IDLE"; }
  if (wasRun && !d.running) await refreshAll();
  wasRun = d.running;
}

init();
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args: object) -> None:
        return

    def _json(self, data: dict[str, object], code: int = 200) -> None:
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        p = urlparse(self.path)
        if p.path == "/":
            raw = HTML.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return
        if p.path == "/api/bootstrap":
            mods = []
            for m in MCAL_MODULES:
                st = get_agent_statuses(m["id"])
                mods.append({**m, "done": sum(1 for x in st if x["done"])})
            dm = "gemini-3.7-flash"
            ef = REPO_ROOT / "env" / ".env"
            if ef.exists():
                for ln in ef.read_text(encoding="utf-8", errors="ignore").splitlines():
                    if ln.strip().startswith("GEMINI_MODEL="):
                        dm = ln.split("=", 1)[1].strip()
            self._json({"modules": mods, "pdfs": list_sws_pdfs(), "default_model": dm})
            return
        if p.path == "/api/agents":
            self._json({"agents": get_agent_statuses(parse_qs(p.query).get("module", ["Port"])[0])})
            return
        if p.path == "/api/planned_files":
            self._json({"files": build_planned_files(parse_qs(p.query).get("module", ["Port"])[0])})
            return
        if p.path == "/api/status":
            with JOB_LOCK:
                self._json({"running": JOB_STATE["running"], "exit_code": JOB_STATE["exit_code"], "last_tokens": JOB_STATE["last_tokens"], "logs": list(JOB_STATE["logs"])})
            return
        if p.path == "/api/file":
            rel = parse_qs(p.query).get("path", [""])[0]
            t = (REPO_ROOT / rel).resolve()
            if not str(t).startswith(str(REPO_ROOT.resolve())) or not t.is_file():
                self._json({"content": "[File không tồn tại]"}, 404)
                return
            self._json({"content": t.read_text(encoding="utf-8", errors="replace")[:120_000]})
            return
        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        p = urlparse(self.path)
        n = int(self.headers.get("Content-Length", "0"))
        b = json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
        if p.path == "/api/stop":
            if ACTIVE_PROC and ACTIVE_PROC.poll() is None:
                ACTIVE_PROC.terminate()
            self._json({"ok": True})
            return
        if p.path == "/api/run":
            act = b.get("action", "")
            env = {"GEMINI_MODEL": str(b["model"])} if b.get("model") else {}
            mod = str(b.get("module", "Port"))
            if act == "agent":
                cmd = [sys.executable, str(ORCHESTRATOR), "--module", mod, "--agent", str(b["agent"]), "--sws-pages", str(b.get("sws_pages", "1-50")), "--rm-pages", str(b.get("rm_pages", "268-286"))]
                if b.get("sws_pdf"):
                    cmd += ["--sws-pdf", str(b["sws_pdf"])]
            elif act == "stage":
                cmd = [sys.executable, str(ORCHESTRATOR), "--module", mod, "--stage", str(b["stage"]), "--sws-pages", str(b.get("sws_pages", "1-50")), "--rm-pages", str(b.get("rm_pages", "268-286"))]
                if b.get("sws_pdf"):
                    cmd += ["--sws-pdf", str(b["sws_pdf"])]
            elif act == "build_db":
                cmd = [sys.executable, str(DB_BUILDER), "--module", mod, "--sws-pages", str(b.get("sws_pages", "1-60")), "--rm-pages", str(b.get("rm_pages", "268-286"))]
                if b.get("sws_pdf"):
                    cmd += ["--sws-pdf", str(b["sws_pdf"])]
            elif act == "db_excel":
                cmd = [sys.executable, str(DB_EXCEL), "--module", mod, "--sws-pages", str(b.get("sws_pages", "1-25"))]
                if b.get("sws_pdf"):
                    cmd += ["--sws-pdf", str(b["sws_pdf"])]
            elif act == "tree_builder":
                cmd = [sys.executable, str(TREE_BUILDER)]
            elif act == "build":
                cmd = ["cmake", "--build", str(AUTOSAR_DIR / "Build" / "out")]
            elif act == "git_status":
                cmd = ["git", "status"]
            else:
                self._json({"ok": False, "message": f"Unknown: {act}"}, 400)
                return
            ok, msg = run_async(cmd, env)
            self._json({"ok": ok, "message": msg})
            return
        self.send_error(HTTPStatus.NOT_FOUND)


def main() -> None:
    port = int(os.getenv("WEB_UI_PORT", "8765"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://127.0.0.1:{port}"
    print(f"AUTOSAR R25-11 V-Model Studio v6.2 (Light Edition) running at {url}")
    threading.Timer(0.7, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
