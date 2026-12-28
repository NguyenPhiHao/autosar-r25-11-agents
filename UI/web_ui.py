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

V_AGENTS = [{'id': '01', 'stage': 'SWE.1', 'name': 'SRS Requirements Parser', 'desc': 'Đọc tài liệu SRS/RS và trích xuất toàn bộ yêu cầu chức năng & phi chức năng kèm mã SRS ID.', 'out': '01_srs_reqs.md'}, {'id': '02', 'stage': 'SWE.1', 'name': 'SWS Metadata & Version', 'desc': 'Trích xuất Module Name, Module ID, AUTOSAR Release (25.11.0), Dependencies & Header bắt buộc.', 'out': '02_sws_meta.md'}, {'id': '03', 'stage': 'SWE.1', 'name': 'SWS Error Codes (Ch.7)', 'desc': 'Trích xuất toàn bộ lỗi DET, Runtime, Transient & Extended Errors kèm mã hex, SWS ID & điều kiện kích hoạt.', 'out': '03_sws_errors.md'}, {'id': '04', 'stage': 'SWE.1', 'name': 'SWS Typedefs & APIs (Ch.8)', 'desc': 'Trích xuất Typedefs, Public APIs, Service IDs, Sync/Async, Reentrancy & hành vi từng hàm.', 'out': '04_sws_apis.md'}, {'id': '05', 'stage': 'SWE.1', 'name': 'SWS ECUC Config (Ch.10)', 'desc': 'Trích xuất ECUC Containers & Parameters theo Pre-Compile, Link-Time và Post-Build.', 'out': '05_sws_ecuc.md'}, {'id': '06', 'stage': 'SWE.1', 'name': 'Excel SSOT Builder', 'desc': 'Hợp nhất SRS/SWS thành file Excel 7 sheet làm Single Source of Truth tại docs/system-analysis-design/<mod>/.', 'out': '06_excel_ssot_status.md'}, {'id': '07', 'stage': 'SWE.2', 'name': 'RM0090 HW Functional', 'desc': 'Phân tích nguyên lý hoạt động ngoại vi, trình tự init & lưu ý/errata STM32F407VG từ rm0090.pdf.', 'out': '07_rm0090_notes.md'}, {'id': '08', 'stage': 'SWE.2', 'name': 'SVD Register Map', 'desc': 'Ánh xạ Base Address, Offset, Bitfield, Reset Value & kiểu truy cập (R/W/rc_w0/rc_w1) từ SVD.', 'out': '08_svd_regmap.md'}, {'id': '09', 'stage': 'SWE.2', 'name': 'Clock, PinMux & NVIC', 'desc': 'Thiết kế RCC Clock Enable bit, GPIO AF PinMux, kênh DMA & bảng vector ngắt NVIC.', 'out': '09_clock_nvic.md'}, {'id': '10', 'stage': 'SWE.2', 'name': 'SAD Architect (SWE.2)', 'desc': 'Xuất Software Architecture Design (SAD) chuẩn ASPICE SWE.2 gồm sơ đồ Mermaid Static/State/Sequence & Resource Budget.', 'out': '10_sad_doc.md'}, {'id': '11', 'stage': 'SWE.3', 'name': 'SDD Interface Designer', 'desc': 'Thiết kế chi tiết hợp đồng hàm nội bộ HLD <-> IPC <-> IP, kiểu trả về & Critical Section trước khi code.', 'out': '11_sdd_interfaces.md'}, {'id': '12', 'stage': 'SWE.3', 'name': 'IP_MCAL Codegen', 'desc': 'Sinh mã nguồn C/H tầng IP_MCAL thuần phần cứng STM32F407VG (cấm include Det.h/Dem.h).', 'out': '12_code_ip.md'}, {'id': '13', 'stage': 'SWE.3', 'name': 'IPC_MCAL Codegen', 'desc': 'Sinh mã nguồn C/H tầng IPC_MCAL (wrapper chuyển đổi kiểu & điều phối HLD <-> IP).', 'out': '13_code_ipc.md'}, {'id': '14', 'stage': 'SWE.3', 'name': 'HLD-MCAL Codegen', 'desc': 'Sinh mã nguồn C/H tầng HLD-MCAL đúng Public API AUTOSAR R25-11 (25.11.0), DET & MemMap.', 'out': '14_code_hld.md'}, {'id': '15', 'stage': 'SWE.3', 'name': 'Config Codegen', 'desc': 'Sinh các file cấu hình Config/<Mod>/{inc,src}/ (*_Cfg.h, *_Cfg.c, *_Lcfg.c, *_PBcfg.c).', 'out': '15_code_cfg.md'}, {'id': '16', 'stage': 'SWE.4', 'name': 'AUTOSAR R25-11 Audit', 'desc': 'Audit chữ ký API, Service ID, mã lỗi DET, thứ tự kiểm tra lỗi & version macro (25U, 11U, 0U).', 'out': '16_autosar_audit.md'}, {'id': '17', 'stage': 'SWE.4', 'name': 'MISRA C:2012 Audit', 'desc': 'Audit hậu tố U/UL, volatile, NULL_PTR, nhánh else/default đầy đủ & ép kiểu tường minh.', 'out': '17_misra_audit.md'}, {'id': '18', 'stage': 'SWE.4', 'name': 'HW Safety & Isolation', 'desc': 'Audit thao tác atomic (BSRR), cờ rc_w0/rc_w1, tránh read-modify-write lỗi & cô lập 3 tầng.', 'out': '18_hw_safety.md'}, {'id': '19', 'stage': 'SWE.4', 'name': 'Compiler Build Fixer', 'desc': 'Phân tích log biên dịch arm-none-eabi-gcc / CMake / Ninja và tự sinh bản vá trực tiếp.', 'out': '19_build_fixer.md'}, {'id': '20', 'stage': 'SWE.4', 'name': 'Unit Test Generator', 'desc': 'Sinh Unit Test (Unity/Ceedling) kiểm thử Normal Path, DET Error Path & Boundary Values.', 'out': '20_unit_test.md'}, {'id': '21', 'stage': 'SWE.4', 'name': 'Mock & Stub Generator', 'desc': 'Sinh Stub/Mock cho Det, Dem, SchM, Mcu & hàm tầng dưới để chạy Unit Test trên PC.', 'out': '21_mock_stub.md'}, {'id': '22', 'stage': 'SWE.5', 'name': 'Integration Test Plan', 'desc': 'Thiết kế kịch bản Integration Test kiểm chứng phối hợp HLD <-> IPC <-> IP <-> Config đối chiếu SAD (SWE.2).', 'out': '22_integ_plan.md'}, {'id': '23', 'stage': 'SWE.5', 'name': 'Integration & Smoke Test', 'desc': 'Sinh mã nguồn Integration Test & On-Target Smoke Test (`Test_<Mod>_OnTarget`) chạy trên STM32F407VG.', 'out': '23_integ_test.md'}, {'id': '24', 'stage': 'SWE.6', 'name': 'Qualification Test Spec', 'desc': 'Sinh Software Qualification Test Specification đối chiếu ngược yêu cầu SWE.1 (SRS/SWS).', 'out': '24_qual_spec.md'}, {'id': '25', 'stage': 'SWE.6', 'name': 'Bi-directional RTM', 'desc': 'Lập Ma trận truy vết 2 chiều đầy đủ: SRS <-> SWS <-> SAD <-> Code <-> Unit/Integration Test.', 'out': '25_rtm_matrix.md'}, {'id': '26', 'stage': 'SWE.6', 'name': 'Release & CMake Doc', 'desc': 'Tổng hợp hướng dẫn CMakeLists.txt, CHANGELOG, danh sách file xuất & báo cáo nghiệm thu V-Model.', 'out': '26_release_pkg.md'}]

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
<title>AUTOSAR R25-11 V-Model Studio v3 — 26 Agents</title>
<style>
  :root {
    --bg: #070c18; --card: #0e1628; --card2: #14203b; --line: #233357;
    --txt: #e8efff; --muted: #8aa0cc; --blue: #3b82f6; --cyan: #06b6d4;
    --green: #22c55e; --amber: #f59e0b; --purple: #a855f7; --red: #ef4444;
    --mono: Consolas, "Cascadia Code", monospace;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "Segoe UI", system-ui, sans-serif;
    background: radial-gradient(circle at 12% 0%, #102044 0%, var(--bg) 45%);
    color: var(--txt); height: 100vh; display: grid; grid-template-rows: 56px 1fr; overflow: hidden;
  }
  header {
    background: rgba(14,22,40,.92); backdrop-filter: blur(8px);
    border-bottom: 1px solid var(--line); padding: 0 18px;
    display: flex; align-items: center; justify-content: space-between; gap: 12px;
  }
  .brand { display: flex; align-items: center; gap: 9px; font-weight: 800; font-size: 15px; letter-spacing: -.01em; }
  .pill { font-size: 11px; padding: 3px 9px; border-radius: 999px; font-weight: 600;
    background: rgba(59,130,246,.16); color: #93c5fd; border: 1px solid rgba(59,130,246,.35); }
  .pill-ok { background: rgba(34,197,94,.14); color: #86efac; border-color: rgba(34,197,94,.35); font-family: var(--mono); }
  .hdr-r { display: flex; align-items: center; gap: 7px; }
  select, input[type="text"] {
    background: #091020; color: var(--txt); border: 1px solid var(--line);
    border-radius: 7px; padding: 6px 9px; font-size: 12px; outline: none;
  }
  select:focus, input:focus { border-color: var(--blue); }
  button {
    border: 1px solid var(--line); background: var(--card2); color: var(--txt);
    padding: 6px 11px; border-radius: 7px; font-size: 12px; font-weight: 600; cursor: pointer; transition: .15s;
  }
  button:hover:not(:disabled) { border-color: var(--blue); transform: translateY(-1px); }
  button:disabled { opacity: .45; cursor: not-allowed; }
  .btn-run { background: linear-gradient(135deg, #2563eb, #3b82f6); border-color: #3b82f6; color: #fff; flex: 1; }
  .btn-green { background: rgba(34,197,94,.18); border-color: #22c55e; color: #bbf7d0; }
  .btn-red { background: rgba(239,68,68,.18); border-color: #ef4444; color: #fecaca; }

  main { display: grid; grid-template-columns: 300px 1fr; height: calc(100vh - 56px); }
  aside { background: var(--card); border-right: 1px solid var(--line); display: grid; grid-template-rows: 45% 55%; overflow: hidden; }
  .box { display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
  .box + .box { border-top: 1px solid var(--line); }
  .box-h {
    padding: 9px 12px; font-size: 10.5px; font-weight: 700; text-transform: uppercase;
    letter-spacing: .07em; color: var(--muted); border-bottom: 1px solid var(--line);
    display: flex; justify-content: space-between; align-items: center;
  }
  .mod-grid { overflow-y: auto; padding: 8px; display: grid; grid-template-columns: 1fr 1fr; gap: 6px; align-content: start; }
  .mod-c { padding: 7px 9px; border-radius: 8px; cursor: pointer; border: 1px solid var(--line); background: var(--card2); transition: .15s; }
  .mod-c:hover { border-color: var(--cyan); }
  .mod-c.active { background: rgba(59,130,246,.22); border-color: var(--blue); box-shadow: inset 0 0 0 1px rgba(59,130,246,.4); }
  .mod-t { display: flex; justify-content: space-between; font-weight: 700; font-size: 12.5px; }
  .mod-n { font-size: 10px; color: #86efac; font-family: var(--mono); }
  .mod-d { font-size: 10px; color: var(--muted); margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

  .plan { overflow-y: auto; padding: 8px 10px; flex: 1; }
  .lgrp { margin-bottom: 9px; }
  .lh { font-size: 10px; font-weight: 700; color: #93c5fd; margin-bottom: 4px; display: flex; justify-content: space-between; text-transform: uppercase; }
  .prow { display: flex; justify-content: space-between; align-items: center; padding: 4px 7px; border-radius: 5px; margin-bottom: 3px; background: #091020; border: 1px solid #1b2847; font-size: 11px; }
  .pname { font-family: var(--mono); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .tag { font-size: 9.5px; padding: 1px 5px; border-radius: 4px; font-weight: 700; margin-left: 3px; }
  .ok-p { background: rgba(59,130,246,.22); color: #93c5fd; cursor: pointer; }
  .ok-c { background: rgba(34,197,94,.22); color: #86efac; cursor: pointer; }
  .no { background: #161f36; color: #47587f; }

  .ws { display: grid; grid-template-rows: auto auto auto 1fr; padding: 11px 15px; gap: 9px; overflow: hidden; }
  .toolbar {
    background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 9px 12px;
    display: grid; grid-template-columns: 1.8fr .65fr .65fr auto; gap: 9px; align-items: end;
  }
  label { display: block; font-size: 10px; color: var(--muted); margin-bottom: 3px; font-weight: 700; }
  .toolbar select, .toolbar input { width: 100%; }

  /* V-MODEL VISUAL */
  .vwrap {
    background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 9px 12px;
    display: grid; grid-template-columns: repeat(6, 1fr); gap: 8px; align-items: center;
  }
  .vnode {
    padding: 8px 10px; border-radius: 9px; border: 1px solid var(--line); background: #0a1224;
    cursor: pointer; transition: .15s; text-align: center; position: relative;
  }
  .vnode:hover { border-color: var(--cyan); }
  .vnode.active { background: linear-gradient(135deg, rgba(37,99,235,.32), rgba(6,182,212,.22)); border-color: var(--cyan); }
  .vstep-1 { transform: translateY(0px); }
  .vstep-2 { transform: translateY(8px); }
  .vstep-3 { transform: translateY(16px); }
  .vstep-4 { transform: translateY(16px); }
  .vstep-5 { transform: translateY(8px); }
  .vstep-6 { transform: translateY(0px); }
  .vcode { font-size: 11px; font-weight: 800; color: #7dd3fc; }
  .vname { font-size: 10.5px; color: var(--txt); margin-top: 2px; font-weight: 600; }
  .vcnt { font-size: 9.5px; color: #86efac; font-family: var(--mono); margin-top: 2px; }

  /* AGENT CARDS */
  .ag-panel { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; margin-top: 10px; }
  .ag-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-size: 12px; font-weight: 700; color: #bfdbfe; }
  .ag-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; max-height: 170px; overflow-y: auto; }
  .ag-card {
    background: #0a1122; border: 1px solid var(--line); border-radius: 8px; padding: 8px 10px;
    display: flex; flex-direction: column; justify-content: space-between; gap: 6px;
  }
  .ag-card.done { border-color: rgba(34,197,94,.45); }
  .ag-t { display: flex; justify-content: space-between; align-items: center; font-size: 12px; font-weight: 700; }
  .ag-b { font-size: 9.5px; padding: 1px 6px; border-radius: 999px; font-weight: 700; }
  .b-ok { background: rgba(34,197,94,.2); color: #86efac; }
  .b-w { background: #1e293b; color: #7c8db5; }
  .ag-d { font-size: 10.5px; color: var(--muted); line-height: 1.3; }
  .ag-act { display: flex; gap: 5px; }

  .bottom { display: grid; grid-template-columns: 1.08fr 1fr; gap: 9px; min-height: 0; }
  .pane { background: var(--card); border: 1px solid var(--line); border-radius: 10px; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
  .pane-h { padding: 7px 12px; border-bottom: 1px solid var(--line); display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; font-weight: 700; }
  pre.con { flex: 1; margin: 0; padding: 10px; overflow: auto; background: #050912; font-family: var(--mono); font-size: 11.4px; line-height: 1.48; color: #cde0ff; white-space: pre-wrap; }
  .st { font-size: 10px; padding: 2px 8px; border-radius: 999px; font-weight: 700; }
  .st-idle { background: #1e293b; color: #94a3b8; }
  .st-run { background: rgba(245,158,11,.22); color: #fcd34d; }
  .st-ok { background: rgba(34,197,94,.22); color: #86efac; }
  .st-err { background: rgba(239,68,68,.22); color: #fca5a5; }
</style>
</head>
<body>
<header>
  <div class="brand">
    <span>AUTOSAR R25-11 V-Model Studio v3</span>
    <span class="pill">26 Agents · ASPICE SWE.1–SWE.6</span>
    <span class="pill" id="modBadge">Port</span>
    <span class="pill pill-ok" id="tokBadge">Tokens: —</span>
  </div>
  <div class="hdr-r">
    <select id="modelSelect">
      <option value="gemini-3.7-flash">gemini-3.7-flash</option>
      <option value="gemini-3.8-flash">gemini-3.8-flash</option>
      <option value="gemini-3.6-flash">gemini-3.6-flash</option>
      <option value="gemini-3.5-flash">gemini-3.5-flash</option>
      <option value="gemini-2.5-flash">gemini-2.5-flash</option>
      <option value="gemini-3.1-flash-lite">gemini-3.1-flash-lite</option>
    </select>
    <button onclick="runTool('tree_builder')">Sync Tree</button>
    <button class="btn-green" onclick="runTool('build')">Build</button>
    <button onclick="runTool('git_status')">Git</button>
    <button class="btn-red" id="stopBtn" onclick="stopJob()" disabled>Dừng</button>
  </div>
</header>

<main>
  <aside>
    <div class="box">
      <div class="box-h"><span>1. Module MCAL</span><span>Done/26</span></div>
      <div class="mod-grid" id="modGrid"></div>
    </div>
    <div class="box">
      <div class="box-h"><span id="planTitle">2. File sẽ tạo (Port)</span><span>P·C</span></div>
      <div class="plan" id="planList"></div>
    </div>
  </aside>

  <section class="ws">
    <div class="toolbar">
      <div>
        <label>Tài liệu SWS PDF (docs/docs-autosar/autosar_r25_11/)</label>
        <select id="pdfSelect"></select>
      </div>
      <div><label>Trang SWS PDF</label><input type="text" id="swsPages" value="1-50" /></div>
      <div><label>Trang RM0090</label><input type="text" id="rmPages" value="268-286" /></div>
      <button onclick="refreshAll()">↻ Làm mới</button>
    </div>

    <div class="vwrap" id="vbar"></div>

    <div class="ag-panel">
      <div class="ag-head">
        <span id="stageTitle">SWE.1 — Software Requirements Analysis</span>
        <button onclick="runStage()">▶ Chạy cả nhóm stage này</button>
      </div>
      <div class="ag-grid" id="agGrid"></div>
    </div>

    <div class="bottom">
      <div class="pane">
        <div class="pane-h"><span>Console Output (Real-time)</span><span id="jobBadge" class="st st-idle">IDLE</span></div>
        <pre class="con" id="conOut">Chọn Module -> bấm 1 ô trên sơ đồ chữ V (SWE.1..SWE.6) -> bấm "▶ Chạy" ở đúng Agent cần chạy.</pre>
      </div>
      <div class="pane">
        <div class="pane-h"><span id="vTitle">Xem nhanh file (SAD / Code / RTM)</span><button style="padding:2px 7px;font-size:10.5px" onclick="copyV()">Copy</button></div>
        <pre class="con" id="vBody">Bấm "Xem" trên từng thẻ Agent hoặc thẻ P✓/C✓ ở cột trái.</pre>
      </div>
    </div>
  </section>
</main>

<script>
const STAGES = [
  { id: "SWE.1", cls: "vstep-1", name: "Requirements & Excel" },
  { id: "SWE.2", cls: "vstep-2", name: "Architecture & SAD" },
  { id: "SWE.3", cls: "vstep-3", name: "SDD & 3-Layer Code" },
  { id: "SWE.4", cls: "vstep-4", name: "Audit, Build & UnitTest" },
  { id: "SWE.5", cls: "vstep-5", name: "Integration Test" },
  { id: "SWE.6", cls: "vstep-6", name: "Qualify, RTM & Release" },
];
let modules = [], pdfs = [], agents = [], selectedMod = "Port", activeStage = "SWE.2";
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
  document.getElementById("modGrid").innerHTML = modules.map(m => `
    <div class="mod-c ${m.id===selectedMod?'active':''}" onclick="selectMod('${m.id}')">
      <div class="mod-t"><span>${m.id}</span><span class="mod-n">${m.done}/26</span></div>
      <div class="mod-d">${m.desc}</div>
    </div>`).join("");
}

function renderVBar() {
  document.getElementById("vbar").innerHTML = STAGES.map(s => {
    const grp = agents.filter(a => a.stage === s.id);
    const done = grp.filter(a => a.done).length;
    return `<div class="vnode ${s.cls} ${activeStage===s.id?'active':''}" onclick="pickStage('${s.id}')">
      <div class="vcode">${s.id}</div>
      <div class="vname">${s.name}</div>
      <div class="vcnt">${done}/${grp.length}</div>
    </div>`;
  }).join("");
}

function pickStage(st) { activeStage = st; renderVBar(); renderAgents(); }

function renderAgents() {
  const info = STAGES.find(x => x.id === activeStage);
  document.getElementById("stageTitle").textContent = `${activeStage} — ${info.name}`;
  const list = agents.filter(a => a.stage === activeStage);
  document.getElementById("agGrid").innerHTML = list.map(a => `
    <div class="ag-card ${a.done?'done':''}">
      <div>
        <div class="ag-t"><span>V${a.id}: ${a.name}</span><span class="ag-b ${a.done?'b-ok':'b-w'}">${a.done?'DONE':'WAIT'}</span></div>
        <div class="ag-d" style="margin-top:4px">${a.desc}</div>
      </div>
      <div class="ag-act">
        <button class="btn-run" onclick="runAgent('${a.id}')">▶ Chạy</button>
        ${a.view_path ? `<button onclick="viewFile('${a.view_path}')">Xem</button>` : ""}
      </div>
    </div>`).join("");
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
    return `<div class="lgrp"><div class="lh"><span>${g}</span><span>${done}/${items.length}</span></div>` +
      items.map(f => `<div class="prow"><div class="pname">${f.sub}/${f.name}</div><div>
        ${f.has_prompt?`<span class="tag ok-p" onclick="viewFile('${f.prompt_path}')">P✓</span>`:`<span class="tag no">P-</span>`}
        ${f.is_generated?`<span class="tag ok-c" onclick="viewFile('${f.generated_path}')">C✓</span>`:`<span class="tag no">C-</span>`}
      </div></div>`).join("") + `</div>`;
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
function copyV() { navigator.clipboard?.writeText(document.getElementById("vBody").textContent); }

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
  const r = await api("/api/run", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({ action }) });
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
  if (d.last_tokens) document.getElementById("tokBadge").textContent = `Tokens: ${d.last_tokens}`;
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
    print(f"AUTOSAR R25-11 V-Model Studio v3 running at {url}")
    threading.Timer(0.7, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
