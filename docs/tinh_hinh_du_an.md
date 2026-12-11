# Tình hình Dự án Việt hóa *Love Yuri* & *More☆Love Yuri*

> **Cập nhật lần cuối:** 2026-12-09

## 1. Thông tin chung

- **Tên series:** *Love Yuri* (Phần 1) & *More☆Love Yuri* (Phần 2 — hậu truyện/sequel)
- **Nhà sản xuất (NSX):** 琉璃花糖制作组
- **Nhà phát hành (NPH):** LSP.me
- **Engine:** Ren'Py
- **Ngôn ngữ nguồn trong file:** Tiếng Trung giản thể (trong comment `#`) kèm bản dịch Tiếng Anh sẵn có
- **Ngôn ngữ đích:** Tiếng Việt

## 2. Thỏa thuận hợp tác & Quy trình với NSX

Theo nội dung ghi nhận tại `yeu_cau.txt`:
- NSX đồng ý hợp tác thực hiện bản Việt hóa chính thức cho *Love Yuri* (và cung cấp kèm script của phần tiếp theo *More☆Love Yuri*).
- **Quyền lợi:** Studio được ghi tên trong phần **Credits** của game; NSX hoan nghênh việc hỗ trợ quảng bá trong cộng đồng người chơi Việt Nam.
- **Quy trình bàn giao & test:**
  1. Team hoàn tất bản dịch và gửi file cho NSX (hoặc dùng công cụ/file do NSX hỗ trợ để tự build & test).
  2. NSX đóng gói bản test build.
  3. Team kiểm thử bản build và gửi báo cáo kết quả cho NSX.

## 3. Trạng thái hiện tại của dự án

| Giai đoạn | Trạng thái | Ghi chú |
|---|---|---|
| **1. Tiếp nhận tài nguyên & Phân tích yêu cầu** | Hoàn thành | Đã tiếp nhận 2 file `.rpy` và thống kê xong khối lượng, cấu trúc, rủi ro |
| **2. Chốt phương án kỹ thuật & Glossary (Phần 1)** | Đang xử lý | Đã lập bảng nhân vật & xưng hô ([nhan_vat_va_xung_ho.md](./nhan_vat_va_xung_ho.md)); chờ chốt quy chuẩn tên riêng/danh xưng & hỏi NSX về UI strings / font / mã ngôn ngữ |
| **3. Dịch thuật & Biên tập — Phần 1 (*Love Yuri*)** | Chưa bắt đầu (Ưu tiên) | 1.923 dòng thoại/tự sự (~33.615 ký tự Hán) |
| **4. Dịch thuật & Biên tập — Phần 2 (*More☆Love Yuri*)** | Tạm hoãn | 2.049 dòng thoại/tự sự (~30.120 ký tự Hán) — triển khai sau khi xong Phần 1 |
| **5. Kiểm tra kỹ thuật (Lint `.rpy`)** | Chưa bắt đầu | Kiểm tra cú pháp Ren'Py, `voice`, `nvl clear`, encoding |
| **6. Đóng gói bản test & QA in-game** | Chưa bắt đầu | Phối hợp với NSX theo quy trình bàn giao |

## 4. Các đầu việc đang chờ quyết định / xác nhận

### Đã chốt phạm vi & Các mục cần xác nhận nội bộ (Phần 1)
1. **Phạm vi triển khai (Đã chốt):** Tập trung hoàn thành **Phần 1 (*Love Yuri*)** trước; Phần 2 (*More☆Love Yuri*) tạm để sau.
2. **Quy chuẩn tên riêng:** Giữ phiên âm Pinyin (`Shuyu`, `Luxi`, `Sheyan`, `Xiao'ai`) hay chuyển sang Hán-Việt (`Thư Dụ`, `Lộc Khê`, `Xá Ngôn`, `Tiểu Ái`)?
3. **Hệ thống xưng hô & danh xưng:** Cách xưng hô giữa Thư Dụ (chị) – Lộc Khê (em) qua từng giai đoạn Phần 1, cách gọi biên tập viên (`zebian` / `饼姐`), và cách dịch hậu tố `老师` (`舍言老师`, `刘老师`).

### Cần hỏi thêm phía NSX
1. **File UI / Menu / Tên nhân vật:** Hai file hiện tại chỉ có `game/rpy/scripts/script.rpy` (0 block `translate strings:`). Có cần dịch thêm giao diện menu, cài đặt, tên nhân vật hiển thị trong textbox không?
2. **Mã ngôn ngữ đích:** Giữ nguyên header `translate english` (ghi đè để test) hay đổi thành `translate vietnamese`?
3. **Hỗ trợ font tiếng Việt:** Font chữ hiện tại trong build của NSX đã hỗ trợ đầy đủ dấu tiếng Việt chưa?
4. **Quy ước encoding:** File Phần 1 là UTF-8 (no BOM), Phần 2 là UTF-8 (with BOM) — phía NSX có yêu cầu đồng nhất format khi trả file không?
