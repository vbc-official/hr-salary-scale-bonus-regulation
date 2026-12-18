---
name: hr-salary-scale-bonus-regulation
description: >-
  Kích hoạt khi: Khi doanh nghiệp mới thành lập hoặc tái cấu trúc hệ thống đãi ngộ cần xây dựng Thang bảng lương. Thiết kế hệ thống Thang lương, Bảng lương, Quy chế trả lương - thưởng - phụ cấp chuẩn Bộ luật Lao động 2019 và tối ưu tính hợp lệ chi phí được trừ khi tính thuế Thu nhập doanh nghiệp (TNDN). Đầu ra: Hệ thống Thang bảng lương hoàn chỉnh theo ngạch, bậc chức danh.
---

# Xây dựng Thang bảng lương và Quy chế lương thưởng hợp lệ thuế

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Repository:** `vbc-official/hr-salary-scale-bonus-regulation`

## 1. Khi nào kích hoạt
- Khi doanh nghiệp mới thành lập hoặc tái cấu trúc hệ thống đãi ngộ cần xây dựng Thang bảng lương.
- Khi cần chuẩn hóa Quy chế lương thưởng, phụ cấp (ăn trưa, điện thoại, trang phục, lương tháng 13, thưởng KPI) để không bị cơ quan thuế xuất toán chi phí TNDN.
- Khi điều chỉnh mức lương tối thiểu vùng hàng năm.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Bộ luật Lao động 2019 (Điều 93 về xây dựng thang lương, bảng lương và định mức lao động).
- Thông tư 96/2015/TT-BTC và Thông tư 78/2014/TT-BTC (điều kiện tính chi phí tiền lương, tiền thưởng, phụ cấp vào chi phí được trừ thuế TNDN).
- Nghị định quy định mức lương tối thiểu vùng đối với người lao động làm việc theo HĐLĐ.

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


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ cấu tổ chức và danh mục chức danh** | Các cấp bậc nhân sự từ nhân viên, chuyên viên, trưởng nhóm, trưởng phòng đến ban giám đốc. |
| **Địa bàn hoạt động (Vùng lương)** | Xác định vùng I, II, III hay IV để lấy sàn lương tối thiểu vùng. |
| **Chính sách phụ cấp và phúc lợi dự kiến** | Phụ cấp ăn ca, xăng xe, điện thoại, nhà ở, trang phục, thưởng tháng 13, thưởng doanh số, phúc lợi hiếu hỉ. |
| **Tổ chức đại diện NLĐ tại cơ sở** | Có Công đoàn cơ sở hay chưa (để thực hiện bước tham khảo ý kiến theo quy định). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thiết kế cấu trúc ngạch bậc Thang bảng lương
  - Phân nhóm chức danh theo cấp bậc quản lý và chuyên môn; xây dựng tối thiểu 5-7 bậc lương cho mỗi nhóm.
  - Đảm bảo bậc 1 của chức danh thấp nhất >= Mức lương tối thiểu vùng (BLLĐ 2019 không còn bắt buộc khoảng cách tối thiểu 5% giữa các bậc nhưng nên thiết kế hợp lý từ 5%-10% để tạo động lực).

### Bước 2: Xây dựng Quy chế lương thưởng và điều kiện hưởng rõ ràng
  - Quy định cụ thể công thức lương, kỳ trả lương, điều kiện xét nâng bậc lương định kỳ hoặc đột xuất.
  - Ghi rõ điều kiện và mức hưởng đối với lương tháng 13, thưởng KPI, thưởng lễ Tết (bắt buộc phải ghi cụ thể điều kiện và mức hưởng trong HĐLĐ, Thỏa ước lao động tập thể hoặc Quy chế tài chính/Quy chế thưởng để được tính chi phí hợp lệ thuế TNDN).

### Bước 3: Chuẩn hóa hạn mức các khoản phụ cấp và phúc lợi
  - Thiết kế phụ cấp trang phục (tối đa 5.000.000 đồng/người/năm nếu chi bằng tiền để miễn thuế TNCN và hợp lệ thuế TNDN), tiền ăn giữa ca, công tác phí khoán.
  - Kiểm soát tổng chi phí có tính chất phúc lợi chi trực tiếp cho NLĐ (hiếu, hỉ, nghỉ mát, hỗ trợ khám chữa bệnh...) không vượt quá 01 tháng lương bình quân thực tế thực hiện trong năm.

### Bước 4: Tham khảo ý kiến đại diện NLĐ và công bố công khai
  - Tổ chức lấy ý kiến của tổ chức đại diện NLĐ tại cơ sở (Công đoàn cơ sở) bằng văn bản nếu có.
  - Ban hành Quyết định áp dụng Thang bảng lương & Quy chế lương thưởng, công bố công khai tại nơi làm việc và lưu tại doanh nghiệp (không còn bắt buộc nộp lên phòng LĐTBXH như trước đây).

### Bước 5: Kiểm tra chéo đồng bộ giữa HĐLĐ, Quy chế và Bảng lương
  - Đảm bảo tên phụ cấp và điều kiện chi trả trên HĐLĐ khớp 100% với Quy chế lương thưởng.
  - Rà soát chứng từ thanh toán không dùng tiền mặt đối với các khoản chi đạt ngưỡng quy định thuế.

## 5. Công thức & Quy tắc kiểm soát
- Điều kiện chi phí lương thưởng được trừ thuế TNDN (TT 96/2015/TT-BTC): Phải thực chi, có chứng từ hợp pháp, và mức hưởng + điều kiện hưởng phải được ghi cụ thể tại một trong các hồ sơ: HĐLĐ, Thỏa ước LĐTT, Quy chế tài chính hoặc Quy chế thưởng.
- Trần chi phí phúc lợi trực tiếp: Tổng chi phúc lợi/năm <= 01 tháng lương bình quân thực tế thực hiện trong năm tính thuế.
- Bậc 1 thang lương >= Mức lương tối thiểu vùng hiện hành tại địa bàn doanh nghiệp.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chi thưởng Tết/tháng 13 nhưng không ghi trong HĐLĐ hoặc Quy chế thưởng dẫn đến bị cơ quan thuế loại khỏi chi phí được trừ khi quyết toán thuế TNDN.
- [!] Xây dựng thang bảng lương có bậc 1 thấp hơn mức lương tối thiểu vùng mới khi Nhà nước điều chỉnh tăng lương tối thiểu.
- [!] Ghi mức phụ cấp trang phục bằng tiền vượt 5 triệu/năm mà không tách phần vượt ra để tính thuế TNCN.

### Checklist đầu ra bắt buộc
- [ ] Hệ thống Thang bảng lương hoàn chỉnh theo ngạch, bậc chức danh.
- [ ] Quy chế Lương - Thưởng - Phúc lợi chuẩn pháp lý lao động và tối ưu thuế TNDN/TNCN.
- [ ] Biên bản tham khảo ý kiến Ban chấp hành Công đoàn cơ sở (nếu có) và Quyết định ban hành.
- [ ] Checklist đối chiếu điều kiện hợp lệ thuế cho từng khoản thu nhập chi trả cho NLĐ.
