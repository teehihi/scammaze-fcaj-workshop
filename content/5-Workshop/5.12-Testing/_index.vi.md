---
title: "Kiểm thử và xác thực"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

Chạy kiểm tra cục bộ với mã nguồn đã chốt (`307619b0b9cc`), ghi môi trường, lệnh và kết quả. Dùng tài khoản thử mới cho bước xác thực đám mây.

| Hạng mục | Cách tái lập và kết quả kỳ vọng | Trạng thái / minh chứng |
| --- | --- | --- |
| Kiểm thử tự động frontend | `pnpm test` và `pnpm typecheck`. Vitest và kiểm tra kiểu kết thúc mã 0. | **VERIFIED** — Kiểm tra kiểu đạt. Lần chạy lại với cấu hình mặc định đạt 2.501/2.502 bài, một bài vượt 5 giây. Với `pnpm --filter @scammaze/game test --testTimeout=15000`, toàn bộ 2.502 bài trong 278 tệp đều đạt. |
| Dựng frontend | `pnpm build:landing` và `pnpm build:game`. Cả hai tạo thư mục dist của Vite. | **VERIFIED** — Cả hai lệnh dựng kết thúc với mã 0 trên Node 22.20.0 và pnpm 10.26.0. |
| Kiểm tra máy chủ phát triển | `pnpm dev:landing` và `pnpm dev:game`. Cả hai trả HTML qua loopback. | **VERIFIED** — Cả hai ứng dụng trả đúng HTML. Game còn phân phối thành công mô hình glTF dạng nhị phân. |
| Chơi chương 1 trên trình duyệt | Chọn New Game, vào chương 1, thu bằng chứng, tới tổng kết rồi tải lại và dùng Continue. | **EVIDENCE REQUIRED** — Phiên bản trình duyệt và minh chứng chơi. |
| Phân phối | Kiểm tra HTTPS CloudFront, truy cập tuyến trực tiếp và tệp thiếu, rồi kiểm tra S3 từ chối đọc ẩn danh. | **PLANNED** — Header và minh chứng từ chối. |
| Danh tính và bản lưu | Đăng nhập hai người dùng, kiểm tra cô lập, token thiếu/sai và xung đột ghi. | **PLANNED** — Cặp request và kết quả đã ẩn thông tin. |
| Khả năng chơi với tư cách khách | Ngắt mạng tới API đồng bộ rồi xác nhận gameplay và checkpoint vẫn khôi phục được. | **PLANNED** — Ghi lại thao tác trình duyệt. |
| Giám sát và dọn dẹp | Tạo cảnh báo thử, kiểm tra chi phí sau khi dữ liệu xuất hiện và kiểm kê sau dọn lab. | **PLANNED** — Cảnh báo, chi phí đã ẩn thông tin và danh sách kiểm kê. |

Với mỗi lần chạy sau, đính kèm commit, môi trường, kết quả kỳ vọng, kết quả quan sát và minh chứng đã ẩn thông tin.
