---
title: "Xử lý sự cố"
weight: 13
chapter: false
pre: " <b> 5.13. </b> "
---

## Hành vi hiện tại của dự án

| Hiện tượng | Kiểm tra theo mã nguồn và cách xử lý |
| --- | --- |
| Mở phòng trực tiếp thiếu luồng chương 1 | Chọn **New Game** và đi qua đoạn mở đầu. `/roomv2` trực tiếp chọn cảnh độc lập. |
| Continue báo bản lưu cũ | Kiểm tra định dạng và phiên bản nội dung hỗ trợ. Lớp lưu báo phiên bản trước không tương thích. Giữ bản sao cần thiết trước khi chủ động xóa tiến độ. |
| Continue biến mất sau khi tải lại | Kiểm tra cùng origin và quyền lưu trữ trình duyệt. Khi không truy cập được storage, game xem như chưa có bản lưu. |
| Cảnh WebGL không khởi tạo | Kiểm tra WebGL và tăng tốc phần cứng của trình duyệt. Game có kiểm tra khả năng thiết bị và luồng thay thế. |

Tham khảo [tuyến và khởi động](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/app/App.tsx), [kiểm tra WebGL](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/loading/deviceCapabilities.ts) và [xử lý lỗi bản lưu](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts).

## PLANNED — nhật ký sự cố AWS

| Giả thuyết | Hạng mục kiểm tra | Kết quả thực tế |
| --- | --- | --- |
| CloudFront lỗi khi tải tệp | Khóa đối tượng, MIME, OAC, policy bucket và trạng thái distribution. | [EVIDENCE REQUIRED: Cách tái hiện và bản sửa đã kiểm tra] |
| Request khi đăng nhập bị lỗi | Trạng thái API, scope, issuer của token và request ID đã ẩn thông tin. | [EVIDENCE REQUIRED: Cách tái hiện và bản sửa đã kiểm tra] |
| Cập nhật checkpoint bị xung đột | Revision kỳ vọng, revision đã lưu và cách client xử lý. | [EVIDENCE REQUIRED: Cách tái hiện và bản sửa đã kiểm tra] |
