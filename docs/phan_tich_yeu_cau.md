# Phân tích Yêu cầu — *Love Yuri* & *More☆Love Yuri*

## 1. Thống kê dữ liệu nguồn

### 1.1. Tổng quan file

| Chỉ số | `Love yuri/LoveYuriscript.rpy` | `More Love Yuri/MoreLoveYuriscript.rpy` | Tổng cộng |
|---|---|---|---|
| Tổng số dòng | 11.604 | 14.927 | 26.531 |
| Dung lượng | ~425 KB (434.966 bytes) | ~466 KB (476.571 bytes) | ~891 KB |
| Encoding | UTF-8 (no BOM), CRLF | UTF-8 (with BOM), CRLF | — |
| Nguồn gốc trích xuất | `game/rpy/scripts/script.rpy` | `game/rpy/scripts/script.rpy` | — |
| Block `translate english` | 1.932 | 2.059 | 3.991 |
| Block `translate strings:` | 0 | 0 | 0 |
| Dòng thoại & tự sự | 1.923 | 2.049 | 3.972 |
| Ký tự Hán gốc (comment) | ~33.615 | ~30.120 | ~63.735 |
| Từ tiếng Anh (tham chiếu) | ~23.556 | ~21.711 | ~45.267 |
| Dòng `voice` | 3 | 1.283 | 1.286 |
| Dòng `nvl clear` | 12 | 12 | 24 |

### 1.2. Thống kê nhân vật (`speaker`) trong script

- **Phần 1 (*Love Yuri*):**
  - Tự sự (`<narrator>`): 878 dòng
  - `shuyu`: 508 dòng (`shuyu_s`: 1 dòng)
  - `luxi`: 362 dòng
  - `zebian` (Biên tập viên): 140 dòng
  - `kongbai_s`: 32 dòng
  - `shiyinwenjian`: 2 dòng

- **Phần 2 (*More☆Love Yuri*):**
  - Tự sự (`<narrator>`): 685 dòng
  - `ShuYu`: 617 dòng (`ShuYu_s`: 6 dòng)
  - `LuXi`: 535 dòng (`LuXi_s`: 3 dòng)
  - `BingGan`: 94 dòng
  - `YeLan`: 43 dòng
  - `KongBai_s`: 33 dòng
  - `WenHao`: 14 dòng
  - `STAFF`: 13 dòng
  - Khác (`FenSi_s`, `FenSi`, `GongZuoRenYuan`, `ZhuChiRen`, `JingCha_s`, `LiangRen`): mỗi speaker 1 dòng

## 2. Phân tích kỹ thuật Ren'Py

- **Cấu trúc block chuẩn:**
  ```rpy
  # game/rpy/scripts/script.rpy:<line>
  translate english <hash_id>:

      # [voice <id>]
      # [speaker] "<tiếng Trung gốc>"
      [voice <id>]
      [speaker] "<nội dung dịch>"
  ```
- **Tag & Biến nội suy:** Cả 2 file **không chứa** tag định dạng `{...}` hoặc biến `[...]` trong chuỗi thoại, giảm đáng kể rủi ro gãy layout hoặc lỗi runtime khi dịch.
- **Lệnh cần bảo toàn tuyệt đối:**
  - `<hash_id>` của từng block `translate`.
  - Lệnh `voice <id>` (đặc biệt ở Phần 2 có 1.283 dòng lồng tiếng).
  - Lệnh `nvl clear` (xuất hiện 12 lần ở mỗi phần, có block đi kèm chung với dòng thoại).
  - Thụt lề chuẩn 4 dấu cách bên trong block `translate`.

## 3. Rủi ro & Điểm cần lưu ý khi dịch thuật

1. **Không dịch dựa hoàn toàn vào bản Tiếng Anh:**
   - Rà soát thực tế cho thấy bản Tiếng Anh có lỗi hiểu sai nghĩa từ Tiếng Trung. Ví dụ ở *Love Yuri*:
     - Tiếng Trung: `shuyu_s "到时候再说吧，现在码字要紧。"` (*"Để sau hãy nói, giờ viết bản thảo/gõ chữ quan trọng hơn"*, vì nhân vật chính là tác giả tiểu thuyết có bút danh 舍言).
     - Bản Tiếng Anh trong file: `"Let's talk about it later. Coding is the priority now."` (dịch nhầm `码字` thành *Coding*).
   - **Yêu cầu bắt buộc:** Dịch trực tiếp từ câu gốc tiếng Trung (`# ...`), chỉ dùng câu tiếng Anh để tham khảo nhịp văn.

2. **Thiếu tài nguyên UI / Menu / Tên nhân vật:**
   - Hiện tại chưa có file `translate strings:` cho giao diện (Start, Load, Preferences, tên nhân vật hiển thị trên textbox...). Cần phối hợp với NSX bổ sung nếu muốn Việt hóa hoàn chỉnh 100% trải nghiệm game.

3. **Các lỗi lặt vặt có sẵn trong file nguồn cần làm sạch khi xuất bản Việt hóa:**
   - *Love Yuri*: 2 dòng thoại rỗng, 4 dòng bị thừa khoảng trắng ở đầu chuỗi, 1 dòng còn sót dấu câu tiếng Trung trong phần EN.
   - *More☆Love Yuri*: 14 dòng bị thừa khoảng trắng ở đầu chuỗi, 9 dòng còn sót dấu câu tiếng Trung trong phần EN, 1 dòng dùng dấu ngoặc kép thoát `\"`.

4. **Chênh lệch cách viết tên riêng giữa 2 phần:**
   - File gốc sử dụng không đồng nhất giữa `shuyu`/`luxi` (Phần 1) và `ShuYu`/`LuXi` (Phần 2), tương ứng tên trong văn bản `Shuyu`/`Luxi` và `ShuYu`/`LuXi`. Bản tiếng Việt cần thống nhất quy chuẩn ngay từ đầu thông qua Glossary.
