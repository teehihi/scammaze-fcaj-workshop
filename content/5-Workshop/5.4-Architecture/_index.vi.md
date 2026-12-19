---
title: "Kiến trúc Cloud Save"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

### Các bước xử lý yêu cầu

1. Người chơi A đăng nhập từ menu. Cognito dùng authorization code + PKCE S256, cấp access token.
2. Sao lưu: browser đọc revision hiện có, xin xác nhận dữ liệu và gửi **PUT /v1/save**. API Gateway kiểm token trước khi Lambda xử lý.
3. Lambda kiểm và replay V3, chỉ ghi vào slot của **sub** đã xác thực. Nếu revision không còn đúng, trả **409**, không đè thay đổi từ thiết bị khác.
4. Chơi tiếp: **GET /v1/save** lấy slot cùng tài khoản. Người chơi xác nhận rồi game dùng luồng khôi phục Chapter 1 sẵn có. **DELETE /v1/save** chỉ xóa slot cloud và cũng kiểm revision.

| Thành phần | Vai trò |
| --- | --- |
| Vercel | Phục vụ web game V2, không lưu checkpoint. |
| Amazon Cognito | Bản demo công khai cho tự đăng ký và xác minh email; sandbox mới mặc định do admin tạo user. Code grant + PKCE, access token có thời hạn. |
| Amazon API Gateway | Ba phương thức HTTPS /v1/save, kiểm JWT issuer/audience/scope, CORS allowlist, throttling. |
| AWS Lambda | Kiểm V3 + replay, lấy sub từ token đã qua xác thực, kiểm revision khi ghi/xóa. |
| Amazon DynamoDB | Một slot mỗi tài khoản, khóa sub, mã hóa khi lưu, on-demand. |
| AWS IAM | Role Lambda chỉ thao tác cần thiết trên đúng bảng và ghi đúng log group. |
| Amazon CloudWatch Logs | Báo cáo invocation giữ 7 ngày, không ghi chủ động checkpoint/email/token. |
| AWS SAM / CloudFormation | Triển khai và quản lý stack. Bucket S3 của SAM chỉ chứa gói build. |

Dùng luồng này để nhóm tự giải thích thiết kế và vẽ file XML draw.io riêng. Không coi nội dung đề xuất CDN, analytics, đồng bộ nền hay phục hồi đa vùng là thành phần đã triển khai.
