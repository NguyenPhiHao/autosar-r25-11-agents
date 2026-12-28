# Prompt: Tạo Database AUTOSAR R25-11 -> Excel (`database_<module>_autosar.xlsx`)

## OUTPUT PATH
`docs/database_autosar/<module>/database_<module>_autosar.xlsx`

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **AUTOSAR Classic R25-11 SWS Excerpt:**
{{CONTEXT_DATA}}

## TASK
Đọc toàn bộ đoạn tài liệu SWS AUTOSAR R25-11 của module `{{MODULE_NAME}}` và trích xuất **mọi yêu cầu có mã `[SWS_...]`** thành cơ sở dữ liệu dạng bảng để lưu vào `database_{{MODULE_NAME}}_autosar.xlsx`.

Trả về **DUY NHẤT 1 khối JSON hợp lệ** (không viết văn bản giải thích bên ngoài ```json ... ```).

## RULES
1. Tuyệt đối KHÔNG bịa `sws_id` không xuất hiện trong tài liệu nguồn.
2. Cột `file_impl` PHẢI ghi theo chuẩn kiến trúc 3 tầng của dự án:
   - `MCAL/HLD-MCAL/<Module>/inc/<Module>.h`
   - `MCAL/HLD-MCAL/<Module>/inc/<Module>_Types.h`
   - `MCAL/HLD-MCAL/<Module>/inc/<Module>_VersionInfo.h`
   - `MCAL/HLD-MCAL/<Module>/src/<Module>.c`
   - `MCAL/IPC_MCAL/<Module>/inc/<Module>_Ipc.h` / `src/<Module>_Ipc.c`
   - `MCAL/IP_MCAL/<Module>/inc/<Module>_Gpio_Ip.h` / `src/<Module>_Gpio_Ip.c`
   - `Config/<Module>/inc/<Module>_Cfg.h` / `src/<Module>_PBcfg.c`
3. Giữ ngắn gọn, súc tích cột `content` để dễ lọc trong Excel.

## JSON SCHEMA
```json
{
  "rows": [
    {
      "sws_id": "SWS_Port_00001",
      "srs_id": "",
      "chapter": "Ch.7 / Ch.8 / Ch.10",
      "req_type": "Functional/API/DET Error/Type/Config/Safety",
      "content": "Mô tả ngắn gọn, chính xác yêu cầu",
      "layer": "HLD-MCAL/IPC_MCAL/IP_MCAL/Config",
      "file_impl": "MCAL/HLD-MCAL/Port/src/Port.c",
      "symbol": "Port_Init",
      "priority": "Mandatory/Optional/Config-Dependent",
      "test_case": "",
      "status": "Pending"
    }
  ]
}
```
