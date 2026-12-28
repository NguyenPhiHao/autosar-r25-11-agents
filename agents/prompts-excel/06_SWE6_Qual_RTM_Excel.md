# V-Model Prompt: SWE.6 — Qualification Test & Bi-directional RTM -> Excel (`<mod>_SWE6_Qual_RTM_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SWE.1 + SWE.2 + SWE.3 + SWE.4 + SWE.5 Summaries:**
{{CONTEXT_DATA}}

## TASK
Tạo bộ **Software Qualification Test Spec (ASPICE SWE.6)** đối chiếu ngược trực tiếp **SWE.1 (SRS/SWS)** và lập **Ma trận truy vết 2 chiều (Bi-directional RTM)** xuyên suốt toàn bộ chữ V.
Trả về **DUY NHẤT 1 khối JSON hợp lệ**.

## JSON SCHEMA
```json
{
  "qualification_tests": [
    {
      "qt_id": "QT_{{MODULE_NAME}}_001",
      "srs_or_sws_id": "",
      "requirement_summary": "",
      "test_method": "Black-Box/On-Target/Analysis",
      "test_steps": "",
      "acceptance_criteria": "",
      "status": "Planned"
    }
  ],
  "bidirectional_rtm": [
    {
      "srs_id": "",
      "sws_id": "",
      "sad_component": "",
      "sdd_unit_id": "",
      "code_file_fn": "",
      "ut_ids": "",
      "it_ids": "",
      "qt_ids": "",
      "coverage_status": "Covered/Partial/Gap"
    }
  ],
  "release_checklist": [
    {"item": "", "evidence_artifact": "", "owner": "", "status": "Open"}
  ]
}
```
