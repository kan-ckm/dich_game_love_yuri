# Hướng dẫn Đọc hiểu Dự án & Lưu ý khi Dịch (*Love Yuri* & *More☆Love Yuri*)

Tài liệu này giúp bạn nắm nhanh cấu trúc thư mục của dự án, biết chính xác **file nào cần dịch**, **file nào chỉ để tham khảo/test**, và **những quy tắc kỹ thuật bắt buộc** khi chỉnh sửa file Ren'Py (`.rpy`).

---

## 1. Bức tranh tổng thể dự án

- **Nội dung:** Việt hóa series visual novel *Love Yuri* (Phần 1) và *More☆Love Yuri* (Phần 2) trên engine **Ren'Py**.
- **Ngôn ngữ nguồn → đích:** Tiếng Trung giản thể (`# ...`) → Tiếng Việt.
- **Thứ tự ưu tiên hiện tại:** Tập trung hoàn thành **Phần 1 (*Love Yuri*)** trước; **Phần 2 (*More☆Love Yuri*)** triển khai sau.
- **Tài liệu liên quan nên đọc trước khi dịch:**
  - [nhan_vat_va_xung_ho.md](./nhan_vat_va_xung_ho.md) — Bảng nhân vật, cách gọi tên và quy chuẩn xưng hô.
  - [tinh_hinh_du_an.md](./tinh_hinh_du_an.md) — Trạng thái dự án & các điểm đang chờ chốt với NSX.
  - [phan_tich_yeu_cau.md](./phan_tich_yeu_cau.md) — Số liệu chi tiết và các lỗi có sẵn trong file nguồn.

---

## 2. Bản đồ thư mục & File cần lưu ý

### A. Nhóm file CẦN DỊCH

| Hạng mục | Đường dẫn | Vai trò & Ghi chú |
|---|---|---|
| **Kịch bản Phần 1 (Ưu tiên)** | `Love yuri/LoveYuriscript.rpy` | 11.604 dòng (1.923 dòng thoại/tự sự). Nội dung hiện trùng khớp hoàn toàn với `Love yuri/Love Yuri EN/Love Yuri EN/game/tl/english/rpy/scripts/script.rpy`. |
| **Kịch bản Phần 2 (Làm sau)** | `More Love Yuri/MoreLoveYuriscript.rpy` | 14.927 dòng (2.049 dòng thoại/tự sự). Trùng khớp hoàn toàn với `More Love Yuri/moreloveyuri en/moreloveyuri en/game/tl/english/rpy/scripts/script.rpy`. |
| **UI bảng Excel** | `UI文本.xlsx` | Bảng đối chiếu text giao diện (Tiêu đề, Tải/Lưu game, Cài đặt, CG Gallery...) từ tiếng Trung sang tiếng Việt. |
| **Lời nhạc (nếu Việt hóa/phụ đề)** | `loi_nhac/要来点百合吗 歌词.txt`<br>`loi_nhac/再来点百合吧 歌词.txt` | Lời bài hát tiếng Trung của Phần 1 (16 dòng) và Phần 2 (11 dòng). |
| **UI & Hệ thống trong game Phần 1** | `Love yuri/Love Yuri EN/Love Yuri EN/game/tl/english/`<br>- `common.rpy`<br>- `rpy/options.rpy`<br>- `rpy/screen/screens.rpy` | Chứa chuỗi hệ thống mặc định của Ren'Py, tên/thông tin game và text màn hình menu/cài đặt. |
| **UI & Hệ thống trong game Phần 2** | `More Love Yuri/moreloveyuri en/moreloveyuri en/game/tl/english/`<br>- `common.rpy`<br>- `rpy/options.rpy`<br>- `rpy/screen/screens.rpy`<br>- `rpy/screen/gallery.rpy` | Tương tự Phần 1, có thêm `gallery.rpy` cho phần xem CG. |

### B. Nhóm file KHÔNG CẦN DỊCH (hoặc chỉ để tham khảo)

| Đường dẫn | Lý do / Cách dùng |
|---|---|
| `.../tl/english/rpy/renpy-ActionEditor-master/` (`ActionEditor.rpy`, `image_viewer.rpy`) | Công cụ debug/chỉnh cảnh dành cho lập trình viên Ren'Py, người chơi bình thường không thấy. **Bỏ qua, không cần dịch.** |
| `.../game/rpy/` (bên trong `Love Yuri EN` và `moreloveyuri en`) | Mã nguồn & kịch bản gốc tiếng Trung của game. **Không sửa trực tiếp**; chỉ mở đọc khi cần kiểm tra ngữ cảnh cảnh quay, biểu cảm nhân vật hoặc tên biến. |
| `.../game/audio/`, `images/`, `movie/`, `font/` | Tài nguyên âm thanh, hình ảnh, video, font gốc của game (đã được `.gitignore` loại trừ khỏi Git). |
| `.../game/cache/`, `saves/`, `*.rpyc`, `log.txt`, `errors.txt`, `traceback.txt`, `project.json` | File tạm và file biên dịch tự động do Ren'Py sinh ra khi chạy test game. **Không chỉnh sửa, không commit lên Git.** |
| `docs/` | Thư mục tài liệu quản lý dự án (tiến độ, glossary, phân tích, lưu trữ QA/bàn giao). |

---

## 3. Cách đọc một block hội thoại trong file `.rpy`

Mỗi đoạn thoại trong `LoveYuriscript.rpy` và `MoreLoveYuriscript.rpy` có cấu trúc chuẩn như sau:

```rpy
# game/rpy/scripts/script.rpy:123
translate english a1b2c3d4:

    # voice "v001"
    # shuyu "到时候再说吧，现在码字要紧。"
    voice "v001"
    shuyu "Let's talk about it later. Coding is the priority now."
```

**Cách đọc & thao tác:**
1. **Dòng `# game/rpy/scripts/script.rpy:...`**: Cho biết vị trí dòng ở script gốc (giữ nguyên).
2. **Dòng `translate english <hash_id>:`**: Mã định danh duy nhất của câu thoại trong Ren'Py (giữ nguyên tuyệt đối).
3. **Các dòng bắt đầu bằng `#`** bên trong block: Là **bản gốc tiếng Trung** để bạn đọc hiểu và dịch. Không sửa các dòng comment này.
4. **Dòng không có `#`** ở dưới cùng: Là **nơi bạn ghi đè bản dịch tiếng Việt** (thay thế phần text tiếng Anh nằm trong cặp dấu ngoặc kép `"..."`).

---

## 4. Những lưu ý sống còn để tránh lỗi khi dịch

1. **Dịch từ tiếng Trung (`# ...`), KHÔNG dịch mù theo tiếng Anh:**
   - Bản tiếng Anh có sẵn trong file bị dịch sai ngữ cảnh ở một số chỗ (ví dụ `码字` — *viết tiểu thuyết/gõ bản thảo* bị dịch nhầm thành *Coding*). Chỉ dùng tiếng Anh để tham khảo nhịp câu.
2. **Bảo toàn tuyệt đối cấu trúc Ren'Py:**
   - **Không sửa** `<hash_id>`, tên biến nhân vật (`shuyu`, `luxi`, `ShuYu`, `LuXi`, `zebian`...), lệnh `voice "..."` (Phần 2 có tới 1.283 dòng lồng tiếng) và lệnh `nvl clear` (12 chỗ ở mỗi phần).
   - **Giữ nguyên thụt lề 4 dấu cách (spaces)** bên trong block `translate`, không dùng Tab lẫn lộn.
3. **Xử lý dấu ngoặc kép & ký tự đặc biệt:**
   - Nếu trong lời thoại tiếng Việt có dùng dấu ngoặc kép `"`, phải viết thành `\"` (hoặc ưu tiên dùng ngoặc đơn `'` / ngoặc kép cong `“...”` để tránh lỗi cú pháp Ren'Py).
   - Nếu xuống dòng trong cùng một câu thoại, dùng `\n` (không tự ý Enter xuống dòng giữa chuỗi `"..."`).
4. **Dọn sạch lỗi có sẵn trong file nguồn:**
   - File nguồn hiện có vài dòng bị dư khoảng trắng ở đầu câu, sót dấu câu tiếng Trung (`，`, `。`, `“`, `”`) hoặc dòng rỗng — khi dịch sang tiếng Việt hãy chuẩn hóa lại cho sạch sẽ.
5. **Đồng bộ tên riêng & xưng hô giữa 2 phần:**
   - Phần 1 dùng `shuyu`/`luxi`, Phần 2 dùng `ShuYu`/`LuXi` trong code, nhưng văn bản tiếng Việt phải thống nhất một bộ tên riêng & xưng hô duy nhất theo [nhan_vat_va_xung_ho.md](./nhan_vat_va_xung_ho.md).
6. **Lưu ý Encoding & Test in-game:**
   - Phần 1 gốc dùng `UTF-8 (no BOM)`, Phần 2 gốc dùng `UTF-8 (with BOM)` — giữ đúng encoding hoặc thống nhất theo yêu cầu NSX trước khi bàn giao.
   - Khi muốn test bản dịch trong game: copy nội dung đã dịch từ `LoveYuriscript.rpy` đè vào `Love yuri/Love Yuri EN/Love Yuri EN/game/tl/english/rpy/scripts/script.rpy` (hoặc chỉnh trực tiếp rồi đồng bộ lại) và chạy game kiểm tra hiển thị font tiếng Việt, tràn chữ, ngắt dòng.
