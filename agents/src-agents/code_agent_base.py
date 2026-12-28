from __future__ import annotations

from pathlib import Path

from config import (
    AUTOSAR_OUT_DIR,
    load_module_layer_prompt,
    load_prompt,
    module_state_dir,
    read_text,
    render,
)
from file_parser import parse_and_write_files
from llm_client import GeminiRunner


def generate_layer(runner: GeminiRunner, module: str, layer_key: str, label: str) -> list[Path]:
    """Shared generator invoked by HLD, IPC, IP, and Config agents."""
    mod_state = module_state_dir(module)
    spec_text = read_text(mod_state / "01_spec_r25_11.md")
    arch_text = read_text(mod_state / "02_hw_arch.md")

    layer_note = load_module_layer_prompt(module, layer_key)
    if layer_note:
        arch_text += f"\n\n### Module Prompts ({layer_key})\n{layer_note}"

    print(f"[{label}] Generating C/H code for {module} ({layer_key})...")
    prompt = render(load_prompt("03_code_generator.md"), {
        "MODULE_NAME": module,
        "TARGET_LAYER": layer_key,
        "SPEC_SHEET_OUTPUT": spec_text,
        "ARCHITECTURE_OUTPUT": arch_text,
        "COMMON_HEADERS_CONTEXT": "[MISSING_IN_CONTEXT: supply Std_Types.h/Det.h if needed]",
    })

    result = runner.generate(prompt)
    report_file = mod_state / f"03_code_{layer_key.lower()}.md"
    report_file.write_text(result, encoding="utf-8")
    # Also refresh combined marker used by Web UI status dot
    (mod_state / "03_generated_code.md").write_text(result, encoding="utf-8")

    AUTOSAR_OUT_DIR.mkdir(parents=True, exist_ok=True)
    written = parse_and_write_files(result, AUTOSAR_OUT_DIR)
    print(f"[{label}] Wrote {len(written)} files -> {AUTOSAR_OUT_DIR} (log: {report_file.name})")
    return written
