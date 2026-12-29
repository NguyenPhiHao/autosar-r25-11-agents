from __future__ import annotations

import argparse
import json
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from config import DOCS_AUTOSAR_DIR, DOCS_MCU_DIR, REPO_ROOT, parse_range
from pdf_chunker import extract_pdf_text

DB_ROOT = REPO_ROOT / "docs" / "database"

# Maps AUTOSAR MCAL module name -> STM32F407.svd peripheral prefix hints & default RM0090 pages
MODULE_HW_HINTS: dict[str, dict[str, object]] = {
    "port": {"svd": ["GPIO", "SYSCFG", "EXTI", "RCC"], "rm_pages": "268-286", "pdf": "PortDriver"},
    "dio":  {"svd": ["GPIO"], "rm_pages": "268-286", "pdf": "DIODriver"},
    "mcu":  {"svd": ["RCC", "PWR", "FLASH", "SCB"], "rm_pages": "104-160", "pdf": "MCUDriver"},
    "gpt":  {"svd": ["TIM"], "rm_pages": "590-650", "pdf": "GPTDriver"},
    "adc":  {"svd": ["ADC"], "rm_pages": "385-430", "pdf": "ADCDriver"},
    "pwm":  {"svd": ["TIM"], "rm_pages": "520-590", "pdf": "PWMDriver"},
    "icu":  {"svd": ["TIM"], "rm_pages": "520-590", "pdf": "ICUDriver"},
    "ocu":  {"svd": ["TIM"], "rm_pages": "520-590", "pdf": "OCUDriver"},
    "spi":  {"svd": ["SPI"], "rm_pages": "855-920", "pdf": "SPIHandlerDriver"},
    "can":  {"svd": ["CAN"], "rm_pages": "1075-1125", "pdf": "CANDriver"},
    "i2c":  {"svd": ["I2C"], "rm_pages": "830-875", "pdf": "I2CDriver"},
    "lin":  {"svd": ["USART", "UART"], "rm_pages": "965-1015", "pdf": "LINDriver"},
    "wdg":  {"svd": ["IWDG", "WWDG"], "rm_pages": "695-720", "pdf": "WatchdogDriver"},
    "fls":  {"svd": ["FLASH"], "rm_pages": "73-103", "pdf": "FlashDriver"},
    "eth":  {"svd": ["Ethernet"], "rm_pages": "1130-1210", "pdf": "EthernetDriver"},
}


def extract_svd_peripherals(svd_path: Path, hints: list[str]) -> list[dict[str, object]]:
    """Parse STM32F407.svd cleanly and keep only peripherals matching module hints (0 LLM tokens)."""
    if not svd_path.exists():
        return []

    tree = ET.parse(svd_path)
    root = tree.getroot()
    matched: list[dict[str, object]] = []
    upper_hints = [h.upper() for h in hints]

    for periph in root.findall(".//peripherals/peripheral"):
        name = (periph.findtext("name") or "").strip()
        if not name or not any(name.upper().startswith(h) for h in upper_hints):
            continue

        entry: dict[str, object] = {
            "name": name,
            "base_address": (periph.findtext("baseAddress") or "").strip(),
            "derived_from": periph.attrib.get("derivedFrom", ""),
            "registers": [],
        }

        regs = periph.find("registers")
        if regs is not None:
            reg_list = []
            for reg in regs.findall("register"):
                fields = []
                f_node = reg.find("fields")
                if f_node is not None:
                    for fld in f_node.findall("field"):
                        fields.append({
                            "name": (fld.findtext("name") or "").strip(),
                            "bit_offset": (fld.findtext("bitOffset") or "").strip(),
                            "bit_width": (fld.findtext("bitWidth") or "").strip(),
                            "access": (fld.findtext("access") or "").strip(),
                        })
                reg_list.append({
                    "name": (reg.findtext("name") or "").strip(),
                    "offset": (reg.findtext("addressOffset") or "").strip(),
                    "reset_value": (reg.findtext("resetValue") or "").strip(),
                    "access": (reg.findtext("access") or "").strip(),
                    "fields": fields,
                })
            entry["registers"] = reg_list
        matched.append(entry)

    return matched


def find_sws_pdf(module: str, explicit: Path | None) -> Path | None:
    if explicit and explicit.exists():
        return explicit
    hint = str(MODULE_HW_HINTS.get(module.lower(), {}).get("pdf", module)).lower()
    if DOCS_AUTOSAR_DIR.exists():
        if explicit:
            for p in DOCS_AUTOSAR_DIR.rglob(explicit.name):
                if p.is_file():
                    return p
        for p in sorted(DOCS_AUTOSAR_DIR.rglob("AUTOSAR_CP_SWS_*.pdf")):
            if hint in p.name.lower():
                return p
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare compact zero-token module database for V-Model agents")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Spi")
    parser.add_argument("--sws-pdf", type=Path, help="Optional explicit SWS PDF path or filename")
    parser.add_argument("--sws-pages", default="1-60", help="Page range for SWS PDF")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", help="Override default RM0090 page range")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    args = parser.parse_args()

    mod = args.module
    ml = mod.lower()
    hints = MODULE_HW_HINTS.get(ml, {"svd": [mod.upper()], "rm_pages": "1-10", "pdf": mod})

    out_dir = DB_ROOT / ml
    out_dir.mkdir(parents=True, exist_ok=True)
    summary: dict[str, object] = {
        "module": mod,
        "built_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "artifacts": {},
    }

    # 1. SVD extraction (0 tokens)
    svd_data = extract_svd_peripherals(args.svd, list(hints["svd"]))  # type: ignore[arg-type]
    svd_out = out_dir / "svd_registers.json"
    svd_out.write_text(json.dumps(svd_data, indent=2, ensure_ascii=False), encoding="utf-8")
    summary["artifacts"]["svd_registers.json"] = {
        "peripherals": len(svd_data),
        "bytes": svd_out.stat().st_size,
        "est_tokens": svd_out.stat().st_size // 4,
    }
    print(f"[DB] SVD -> {svd_out} ({len(svd_data)} peripherals, ~{svd_out.stat().st_size // 4} tok)")

    # 2. RM0090 slice (0 tokens)
    rm_spec = args.rm_pages or str(hints["rm_pages"])
    if args.rm_pdf.exists():
        rs, re_ = parse_range(rm_spec)
        rm_text = extract_pdf_text(args.rm_pdf, rs, re_, max_chars=80_000)
        rm_out = out_dir / "rm0090_slice.txt"
        rm_out.write_text(rm_text, encoding="utf-8")
        summary["artifacts"]["rm0090_slice.txt"] = {
            "pages": f"{rs}-{re_}",
            "bytes": rm_out.stat().st_size,
            "est_tokens": rm_out.stat().st_size // 4,
        }
        print(f"[DB] RM0090 -> {rm_out} (pages {rs}-{re_}, ~{rm_out.stat().st_size // 4} tok)")
    else:
        print(f"[DB] [WARN] Missing {args.rm_pdf}")

    # 3. SWS PDF text (0 tokens)
    sws_path = find_sws_pdf(mod, args.sws_pdf)
    if sws_path:
        ss, se = parse_range(args.sws_pages)
        sws_text = extract_pdf_text(sws_path, ss, se, max_chars=120_000)
        sws_out = out_dir / "sws_text.txt"
        sws_out.write_text(sws_text, encoding="utf-8")
        summary["artifacts"]["sws_text.txt"] = {
            "source_pdf": sws_path.name,
            "pages": f"{ss}-{se}",
            "bytes": sws_out.stat().st_size,
            "est_tokens": sws_out.stat().st_size // 4,
        }
        print(f"[DB] SWS -> {sws_out} ({sws_path.name}, pages {ss}-{se}, ~{sws_out.stat().st_size // 4} tok)")
    else:
        print(f"[DB] [WARN] No matching SWS PDF found for {mod} under {DOCS_AUTOSAR_DIR}")

    # 4. Save manifest summary
    sum_out = out_dir / "module_db_summary.json"
    sum_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[DB] DONE -> {out_dir} (0 LLM tokens used)")


if __name__ == "__main__":
    main()
