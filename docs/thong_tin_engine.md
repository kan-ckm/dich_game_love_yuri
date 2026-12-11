# Thông tin Engine & Cấu hình Kỹ thuật (Bản cũ / Bản gốc)

Tài liệu này tổng hợp thông số kỹ thuật của engine và cấu hình game từ hai bộ nguồn gốc hiện có trong dự án:
- **Phần 1:** `Love yuri/Love Yuri EN/Love Yuri EN/`
- **Phần 2:** `More Love Yuri/moreloveyuri en/moreloveyuri en/`

---

## 1. Engine & Môi trường chạy (theo `log.txt` & `project.json`)

| Thuộc tính | Phần 1 (*Love Yuri*) | Phần 2 (*More☆Love Yuri*) |
|---|---|---|
| **Engine** | Ren'Py `8.5.0.25111603` | Ren'Py `8.5.0.25111603` |
| **Hệ điều hành build/log gần nhất** | `Windows-10-10.0.19045-SP0` | `Windows-10-10.0.19045-SP0` |
| **Cấu hình `project.json`** | `force_recompile: true`, `add_from: true`, `renamed_all: true`, `renamed_steam: true`, `android_build: "Release"` | Giống Phần 1 |
| **Plugin dev đính kèm** | `renpy-ActionEditor-master` (`ActionEditor.rpy`, `image_viewer.rpy`) | Giống Phần 1 |

---

## 2. Cấu hình Game (`game/rpy/options.rpy`)

| Biến cấu hình | Phần 1 (*Love Yuri*) | Phần 2 (*More☆Love Yuri*) |
|---|---|---|
| `config.name` | `"Love Yuri"` | `"MoreLoveYuri"` |
| `config.version` | `"1.0"` | `"1.0"` |
| `config.language` | `"english"` *(dòng 10)* | `"english"` *(dòng 13)* |
| `config.save_directory` | `"LoveYuri-1684266049"` | `"MoreLoveYuri-1684266049"` |

> [!IMPORTANT]
> Trong `game/rpy/screen/screens.rpy` của cả hai phần **chưa có** nút chọn ngôn ngữ (`Language(...)`). Game đang gán cứng `config.language = "english"` trong `options.rpy`. Do đó, nếu test bản dịch dùng `translate vietnamese`, cần tạm đổi `config.language = "vietnamese"` trong `options.rpy` (hoặc thêm nút chuyển ngôn ngữ vào màn hình Settings).

---

## 3. Cấu trúc Đa ngôn ngữ (`game/tl/`)

Ngôn ngữ gốc trong `game/rpy/` là **tiếng Trung giản thể**. Bản EN cũ sử dụng thư mục `game/tl/english/` với các file sau:

- `common.rpy` — Chuỗi thông báo và nút mặc định của Ren'Py.
- `rpy/options.rpy` — Tên game và thông tin phiên bản/About.
- `rpy/screen/screens.rpy` — Giao diện màn hình chính, Save/Load, Preferences, History...
- `rpy/screen/gallery.rpy` — Màn hình CG Gallery *(chỉ có ở Phần 2)*.
- `rpy/scripts/script.rpy` — Toàn bộ kịch bản thoại và tự sự.

*(Thư mục `game/tl/None/` chỉ là thư mục rỗng mặc định của Ren'Py.)*

---

## 4. Hệ thống Font chữ (`game/rpy/gui.rpy` & `game/font/`)

Cả hai phần đều đang cấu hình font mặc định hướng tới chữ Hán (CJK):

- **`gui.text_font`** *(font thoại chính)*: `"font/ResourceHanRoundedCN-Normal.ttf"` (15 MB)
- **`gui.name_text_font`** *(font tên nhân vật)*: `"font/ResourceHanRoundedCN-Bold.ttf"` (14 MB)
- **`gui.choice_button_text_font`**: Dùng lại `gui.text_font`

**Danh sách file font hiện có trong bản gốc:**
- **Dùng chung ở cả 2 phần:** `ResourceHanRoundedCN-Normal.ttf`, `ResourceHanRoundedCN-Bold.ttf`, `SourceHanSansLite.ttf` (2.8 MB, cũng có bản sao ở `game/SourceHanSansLite.ttf`).
- **Riêng Phần 1:** Bộ `站酷仓耳渔阳体-W01.ttf` đến `W05.ttf` (5 file).
- **Riêng Phần 2:** `AlimamaFangYuanTiVF-Thin.ttf`, bộ `DreamHanSans-W10.ttc` đến `W25.ttc` (4 file).

> [!WARNING]
> **Rủi ro hiển thị tiếng Việt:** `ResourceHanRoundedCN` là font thiết kế cho tiếng Trung, có thể không hỗ trợ đầy đủ bộ dấu tiếng Việt (`ă, â, đ, ê, ô, ơ, ư` và dấu thanh kết hợp), dẫn đến lỗi mất chữ, sai font hoặc hiện ô vuông. Khi chạy test bản Việt hóa trên engine cũ, cần kiểm tra kỹ hiển thị font; nếu bị lỗi, có thể dùng block `translate vietnamese python:` để gán `gui.text_font` và `gui.name_text_font` sang một font hỗ trợ tiếng Việt đầy đủ.
