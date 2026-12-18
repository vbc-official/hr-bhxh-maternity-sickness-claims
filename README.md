# Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-bhxh-maternity-sickness-claims` | **Giấy phép:** MIT

Hướng dẫn kiểm tra điều kiện hưởng, tính mức trợ cấp và lập bộ hồ sơ đề nghị giải quyết chế độ Ốm đau, Thai sản, Dưỡng sức phục hồi sức khỏe qua Cổng giao dịch điện tử BHXH.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi nhân viên nghỉ ốm, nghỉ chăm con ốm, khám thai, sinh con, nhận con nuôi hoặc thực hiện biện pháp tránh thai.
- Khi lao động nam nghỉ việc hưởng chế độ thai sản khi vợ sinh con hoặc hưởng trợ cấp một lần khi vợ sinh con.
- Khi nhân viên có nhu cầu nghỉ dưỡng sức, phục hồi sức khỏe sau thời gian ốm đau hoặc thai sản.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-bhxh-maternity-sickness-claims` để thực hiện: Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ giải quyết chế độ Ốm đau, Thai sản và Dưỡng sức."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật BHXH 2024 (41/2024/QH15) về chế độ Ốm đau, Thai sản và Dưỡng sức phục hồi sức khỏe.
- Quyết định 166/QĐ-BHXH (và các văn bản sửa đổi, cập nhật quy trình giải quyết hưởng chế độ BHXH).
- Thông tư 56/2017/TT-BYT và Thông tư 18/2022/TT-BYT quy định về cấp Giấy chứng nhận nghỉ việc hưởng BHXH, Giấy ra viện.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Quá trình đóng BHXH của NLĐ** | Lịch sử tham gia BHXH (đặc biệt là 12 tháng trước khi sinh con hoặc nhận con nuôi đối với chế độ thai sản). |
| **Chứng từ y tế / Hộ tịch hợp lệ** | Giấy ra viện, Giấy chứng nhận nghỉ việc hưởng BHXH (mẫu điện tử có mã tra cứu), Giấy khai sinh/Chứng sinh. |
| **Thời gian nghỉ thực tế của NLĐ** | Ngày bắt đầu nghỉ, ngày đi làm lại, số ngày nghỉ trùng ngày nghỉ hàng tuần hoặc lễ Tết. |
| **Thông tin tài khoản nhận trợ cấp** | Số tài khoản cá nhân của NLĐ (khuyến khích BHXH chi trả trực tiếp) và mẫu danh sách 01B-HSB. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Quá trình đóng BHXH của NLĐ": "<Lịch sử tham gia BHXH (đặc biệt là 12 tháng trướ>",
  "Chứng từ y tế / Hộ tịch hợp lệ": "<Giấy ra viện, Giấy chứng nhận nghỉ việc hưởng BH>",
  "Thời gian nghỉ thực tế của NLĐ": "<Ngày bắt đầu nghỉ, ngày đi làm lại, số ngày nghỉ>",
  "Thông tin tài khoản nhận trợ cấp": "<Số tài khoản cá nhân của NLĐ (khuyến khích BHXH >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện hưởng và thời hạn nộp hồ sơ
  - Chế độ thai sản khi sinh con: kiểm tra điều kiện đóng BHXH đủ từ 06 tháng trở lên trong 12 tháng trước khi sinh (hoặc đủ 03 tháng nếu đã đóng >= 12 tháng mà phải nghỉ dưỡng thai theo chỉ định).
  - Lưu ý thời hạn NLĐ nộp chứng từ cho NSDLĐ (tối đa 45 ngày từ ngày trở lại làm việc) và NSDLĐ nộp cơ quan BHXH (trong 10 ngày từ ngày nhận đủ hồ sơ).

### Bước 2: Kiểm tra tính hợp lệ của chứng từ y tế
  - Đối chiếu họ tên, ngày sinh, số CCCD/mã số BHXH trên Giấy chứng nhận nghỉ việc hưởng BHXH hoặc Giấy ra viện (không tẩy xóa, có chữ ký số/con dấu hợp lệ).
  - Kiểm tra số ngày nghỉ được bác sĩ chỉ định có khớp với ngày thực tế NLĐ nghỉ trên bảng chấm công hay không.

### Bước 3: Tính toán số ngày hưởng và mức tiền trợ cấp dự kiến
  - Chế độ ốm đau: tính theo ngày làm việc (không tính ngày nghỉ lễ, tết, ngày nghỉ hàng tuần); hưởng 75% mức bình quân tiền lương đóng BHXH của tháng liền kề trước khi nghỉ.
  - Chế độ thai sản: tính theo ngày dương lịch (kể cả ngày nghỉ lễ, tết, cuối tuần); hưởng 100% bình quân tiền lương đóng BHXH 06 tháng liền kề trước khi nghỉ, cộng trợ cấp 1 lần bằng 2 lần mức tham chiếu/con.

### Bước 4: Lập hồ sơ điện tử và nộp cơ quan BHXH
  - Thực hiện báo giảm thai sản (nếu nghỉ từ 14 ngày làm việc trở lên trong tháng) trước khi hoặc song song khi nộp hồ sơ giải quyết chế độ.
  - Lập biểu mẫu 01B-HSB trên phần mềm kê khai BHXH điện tử, đính kèm bản scan/file điện tử các chứng từ và ký số gửi cơ quan BHXH.

### Bước 5: Theo dõi giải ngân và đối chiếu quyết toán
  - Theo dõi thông báo kết quả giải quyết chế độ (C70a-HD) từ cơ quan BHXH trong vòng 06 ngày làm việc.
  - Kiểm tra tiền đã về tài khoản NLĐ (hoặc tài khoản công ty để chi trả lại cho NLĐ trong 03 ngày làm việc kể từ ngày nhận).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Mức hưởng ốm đau 1 ngày = (Tiền lương đóng BHXH tháng liền kề / 24 ngày) x 75%.
- Mức hưởng thai sản 1 tháng = 100% x Bình quân tiền lương đóng BHXH của 06 tháng liền kề trước khi nghỉ.
- Trợ cấp một lần khi sinh con = 2 x Mức tham chiếu cho mỗi con.
- Nghỉ dưỡng sức sau ốm đau/thai sản: Tối đa 5-10 ngày (tùy trường hợp), mức hưởng = 30% x Mức tham chiếu/ngày.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] NLĐ vẫn đi làm và nhận lương trong những ngày ghi trên Giấy chứng nhận nghỉ việc hưởng BHXH khiến cơ quan BHXH xuất toán toàn bộ hồ sơ.
- [!] Giấy ra viện hoặc Giấy chứng nhận nghỉ việc sai mã số BHXH hoặc thiếu chữ ký người hành nghề khám chữa bệnh.
- [!] Quên báo giảm BHXH cho nhân sự nghỉ ốm/thai sản từ 14 ngày làm việc trở lên trong tháng dẫn đến phát sinh nợ đóng BHYT/BHXH không cần thiết.

### Checklist đầu ra bắt buộc
- [ ] Bảng kiểm tra tính hợp lệ của bộ chứng từ y tế và điều kiện đóng BHXH.
- [ ] Bảng tính dự kiến số ngày được hưởng và số tiền trợ cấp để NLĐ đối chiếu.
- [ ] Hồ sơ điện tử mẫu 01B-HSB đã nộp thành công trên cổng BHXH.
- [ ] Thông báo kết quả giải quyết (C70a-HD) và xác nhận chi trả hoàn tất.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-bhxh-maternity-sickness-claims.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-bhxh-maternity-sickness-claims` (Windows) hoặc `~/.gemini/config/plugins/hr-bhxh-maternity-sickness-claims` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-bhxh-maternity-sickness-claims/` vào `.agents/skills/hr-bhxh-maternity-sickness-claims` hoặc `.claude/skills/hr-bhxh-maternity-sickness-claims`.

### Cấu trúc tệp trong Repository
```text
hr-bhxh-maternity-sickness-claims/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-bhxh-maternity-sickness-claims/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
