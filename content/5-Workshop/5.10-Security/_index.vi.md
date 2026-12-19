---
title: "An toàn dữ liệu"
weight: 10
chapter: false
pre: " <b> 5.10. </b> "
---

| Điều cần giữ | Cách cấu hình và xác minh |
| --- | --- |
| Không đưa bí mật lên web | Ba VITE_ values là URL/ID công khai. Không có AWS credentials, mật khẩu, client secret hoặc token trong Vite hay repo. |
| Khóa truy cập theo tài khoản | JWT bắt buộc, Cognito access token có scope scammaze-save/progress. Lambda chỉ nhận sub từ claim đã xác thực, không dùng userId từ nội dung request. Test A/B ở [mục 5.12](../5.12-testing/). |
| Chặn ghi đè cũ | DynamoDB conditional write/delete dựa trên revision; bấm lại sau khi kiểm bản mới, không tự retry ghi đè. |
| Phân quyền tối thiểu | IAM cho Lambda GetItem/PutItem/DeleteItem chỉ trên bảng save và quyền ghi log riêng. Không cấp DynamoDB cho browser. |
| Dữ liệu demo có thể chứa chữ người chơi gõ | Sao lưu thủ công và bật tự lưu đều yêu cầu xác nhận; tự lưu chỉ áp dụng trong phiên đăng nhập đó. Nội dung checkpoint không được ghi vào log của Lambda. |
| Lỗi cloud không cản khách chơi | Chế độ khách tiếp tục dùng local. Giữ HTTPS cho demo, allowlist URL chính xác, không mở wildcard. |
