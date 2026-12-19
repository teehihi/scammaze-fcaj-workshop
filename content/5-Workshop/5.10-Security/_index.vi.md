---
title: "An toàn dữ liệu"
weight: 10
chapter: false
pre: " <b> 5.10. </b> "
---

| Điều cần giữ | Cách cấu hình và xác minh |
| --- | --- |
| Không đưa bí mật lên web | Ba biến VITE_ chỉ chứa địa chỉ và ID công khai. Không đặt thông tin xác thực AWS, mật khẩu, client secret hay token trong biến Vite hoặc mã nguồn. |
| Khóa truy cập theo tài khoản | API yêu cầu access token của Cognito với scope scammaze-save/progress. Lambda lấy `sub` từ thông tin token đã xác thực, không lấy `userId` do trình duyệt gửi. Thử với hai tài khoản theo [mục 5.12](../5.12-testing/). |
| Chặn ghi đè cũ | DynamoDB chỉ ghi hoặc xóa khi `revision` còn khớp. Nếu có xung đột, kiểm tra bản hiện tại trước khi thử lại. Game không tự thử lại để ghi đè. |
| Phân quyền tối thiểu | Vai trò IAM của Lambda chỉ được đọc, ghi, xóa trên bảng lưu và ghi vào nhóm nhật ký riêng. Trình duyệt không truy cập DynamoDB trực tiếp. |
| Dữ liệu demo có thể chứa chữ người chơi gõ | Sao lưu thủ công và bật tự lưu đều yêu cầu xác nhận; tự lưu chỉ áp dụng trong phiên đăng nhập đó. Nội dung checkpoint không được ghi vào log của Lambda. |
| Lỗi cloud không cản khách chơi | Chế độ khách tiếp tục dùng bản lưu trên trình duyệt. Dùng HTTPS cho bản demo và khai báo chính xác các origin được phép, không dùng ký tự đại diện. |
