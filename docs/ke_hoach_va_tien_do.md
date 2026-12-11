# Kế hoạch Triển khai & Theo dõi Tiến độ

## 1. Lộ trình thực hiện

### Giai đoạn 1 — Khởi tạo & Chuẩn hóa (Pre-production)
- [x] Khảo sát thỏa thuận hợp tác (`yeu_cau.txt`)
- [x] Thống kê cấu trúc, khối lượng, speaker và kiểm tra lỗi file `.rpy`
- [x] Tạo bộ tài liệu quản lý dự án (`docs/`) và thư mục lưu trữ (`docs/luu_tru/`)
- [x] Chốt phạm vi ưu tiên: Tập trung **Phần 1 (*Love Yuri*)** trước, Phần 2 (*More☆Love Yuri*) để sau
- [x] Liệt kê nhân vật, kiểu xưng hô & cách gọi nhau ([nhan_vat_va_xung_ho.md](./nhan_vat_va_xung_ho.md))
- [ ] Gửi email/tin nhắn xác nhận với NSX (UI strings, mã ngôn ngữ `vietnamese` vs `english`, font tiếng Việt)
- [ ] Chốt Glossary Phần 1 (tên nhân vật, bút danh, danh xưng `老师`) và quy tắc xưng hô

### Giai đoạn 2 — Chuẩn bị công cụ kỹ thuật
- [ ] Xây dựng script trích xuất/kiểm tra (Lint) bảo đảm không sót block, giữ nguyên `voice` và `nvl clear`
- [ ] Thiết lập cấu trúc làm việc & lưu phiên bản trong `docs/luu_tru/`

### Giai đoạn 3 — Dịch thuật & Biên tập (Ưu tiên Phần 1)
- **Phần 1: *Love Yuri*** (`LoveYuriscript.rpy` — 1.923 dòng)
  - [ ] Dịch thô (bám gốc tiếng Trung): `0 / 1.923` dòng (0%)
  - [ ] Biên tập & rà soát xưng hô/văn phong: `0 / 1.923` dòng (0%)
  - [ ] Kiểm tra kỹ thuật (Lint & format): Chưa thực hiện
- **Phần 2: *More☆Love Yuri*** *(Tạm hoãn — làm sau khi xong Phần 1)*
  - [ ] Dịch thô & biên tập (`MoreLoveYuriscript.rpy` — 2.049 dòng): Chưa ưu tiên trong đợt này
- **Phần UI / Strings (nếu NSX cung cấp bổ sung)**
  - [ ] Tiếp nhận file & dịch bổ sung: Chờ phản hồi NSX

### Giai đoạn 4 — Bàn giao & QA Build
- [ ] Xuất file bàn giao sạch lưu vào `docs/luu_tru/ban_giao/` và gửi NSX
- [ ] Nhận bản test build từ NSX (hoặc tự build theo hướng dẫn NSX)
- [ ] Test in-game (hiển thị dấu tiếng Việt, tràn khung textbox/NVL, khớp thoại và voice)
- [ ] Tổng hợp báo cáo lỗi QA lưu vào `docs/luu_tru/qa/` và gửi NSX hoàn thiện

---

## 2. Checklist Kiểm tra Chất lượng (Trước khi bàn giao)

1. **Toàn vẹn cấu trúc Ren'Py:**
   - Số lượng block `translate` khớp 100% với bản gốc (1.932 cho Phần 1; 2.059 cho Phần 2).
   - Không mất hoặc sai lệch bất kỳ `hash_id`, dòng `voice <id>`, hoặc `nvl clear`.
   - Không còn ký tự Hán hoặc câu tiếng Anh chưa dịch trong các dòng active.
2. **Định dạng chuỗi:**
   - Dấu ngoặc kép `"` đầu/cuối hợp lệ, các dấu ngoặc kép bên trong chuỗi được escape đúng `\"` (hoặc dùng dấu `“...”`).
   - Không thừa khoảng trắng ở đầu/cuối câu thoại; không lẫn dấu câu tiếng Trung (`「」`, `……`, `——` giữ đúng quy ước tiếng Việt).
   - Encoding đúng UTF-8 theo thỏa thuận với NSX.
3. **Chất lượng ngôn ngữ:**
   - Xưng hô và tên nhân vật đồng nhất xuyên suốt cả *Love Yuri* và *More☆Love Yuri*.
   - Không bị ảnh hưởng bởi các lỗi dịch sai nghĩa từ bản Tiếng Anh tham chiếu.
