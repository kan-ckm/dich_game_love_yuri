# Thư mục Lưu trữ Dự án (`docs/luu_tru/`)

Thư mục này dùng để lưu trữ các tài nguyên quan trọng theo từng mốc thời gian của dự án Việt hóa *Love Yuri* & *More☆Love Yuri*, tách biệt với tài liệu hiện hành ở `docs/`.

## Cấu trúc thư mục con

| Thư mục | Mục đích lưu trữ | Quy ước đặt tên khuyến nghị |
|---|---|---|
| [`ban_goc/`](./ban_goc/) | Bản sao lưu nguyên trạng file gốc, tài liệu trao đổi với NSX/NPH, file bổ sung (UI, font, tool) | `YYYY-MM-DD_<ten_file>` |
| [`ban_giao/`](./ban_giao/) | Các bản dịch `.rpy` đã đóng gói/xuất để gửi NSX build test hoặc phát hành chính thức | `YYYY-MM-DD_v<x.y>_<ten_game>.rpy` |
| [`qa/`](./qa/) | Ảnh chụp màn hình lỗi, log test bản build, danh sách bug/sửa lỗi gửi NSX | `YYYY-MM-DD_qa_<ten_game>_v<x.y>.md` |
| [`tai_lieu_cu/`](./tai_lieu_cu/) | Các phiên bản cũ của tài liệu phân tích, glossary hoặc kế hoạch khi có thay đổi lớn | `YYYY-MM-DD_<ten_tai_lieu>.md` |

## Nguyên tắc lưu trữ

1. **Không sửa trực tiếp file trong `ban_goc/`** để luôn có bản đối chiếu sạch khi cần chạy script kiểm tra hoặc diff.
2. Mỗi lần gửi bản dịch cho NSX, luôn lưu lại đúng file đã gửi vào `ban_giao/` kèm ngày gửi và phiên bản.
3. Sau mỗi đợt test build từ NSX, lưu lại báo cáo kết quả vào `qa/` và cập nhật trạng thái trong [tinh_hinh_du_an.md](../tinh_hinh_du_an.md).
