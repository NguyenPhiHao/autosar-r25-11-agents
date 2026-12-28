# Agent V03 (SWE.1): SWS Error Codes (Ch.7)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **Context:**
{{CONTEXT_DATA}}

## SINGLE RESPONSIBILITY
Trích xuất toàn bộ lỗi DET, Runtime, Transient & Extended Errors kèm mã hex, SWS ID & điều kiện kích hoạt.

## OUTPUT RULES
- Làm đúng phạm vi `SWE.1` được giao, không lan sang tác vụ của Agent khác.
- Thiếu dữ liệu phải ghi `[MISSING_IN_CONTEXT: <mô tả>]`.
- Xuất báo cáo Markdown có bảng rõ ràng, trích dẫn `[SWS_...]` / `[SRS_...]` / `RM0090` / `SVD` đầy đủ.
