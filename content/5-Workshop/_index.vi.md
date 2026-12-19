---
title: "Workshop: Lưu đám mây trong SCAMMAZE V2"
weight: 5
chapter: false
pre: " <b> 5. </b> "
menuTitle: "Workshop"
---

## Mục tiêu

Triển khai và kiểm thử luồng sao lưu checkpoint của SCAMMAZE V2: trình duyệt đăng nhập qua Cognito; API Gateway xác thực; Lambda kiểm tra bản lưu và DynamoDB giữ một slot theo tài khoản. Vercel phục vụ web game. Chế độ khách tiếp tục dùng bản lưu cục bộ. Lab **không** triển khai CloudFront hoặc analytics.

- **Đọc và thử bản nhóm đã triển khai:** [Mở game demo](https://scammaze-fcaj-demo.vercel.app/) → [Tạo/đăng nhập tài khoản](./5.9-dynamodb-cognito/) → [Kiểm thử chức năng](./5.12-testing/). Không tạo lại tài nguyên trong sandbox của nhóm.
- **Tự triển khai từ đầu:** làm theo thứ tự bên dưới, giữ cùng thư mục mã nguồn và phiên terminal từ lúc tạo biến môi trường.

| Thứ tự | Kết quả cần đạt |
| --- | --- |
| [5.2. Chuẩn bị](./5.2-prerequiste/) → [5.3. Chuẩn bị mã nguồn](./5.3-understanding-scammaze/) | Đúng sandbox, region và commit đã kiểm. |
| [5.5. Phát hành chế độ khách](./5.5-local-development/) | Có URL Production HTTPS ổn định, chưa kết nối AWS. |
| [5.6. Triển khai AWS](./5.6-aws-preparation/) | Stack hoàn thành và có đủ 5 output. |
| [5.7. Kết nối web game](./5.7-s3-cloudfront/) | Cấu hình 3 biến, redeploy và thấy nút đăng nhập. |
| [5.8. Kiểm tra API](./5.8-api-gateway-lambda/) → [5.9. Chuẩn bị tài khoản](./5.9-dynamodb-cognito/) | Kiểm được 204/401, đúng phạm vi JWT và hai tài khoản thử. |
| [5.12. Nghiệm thu](./5.12-testing/) | A1 sao lưu, A2 cùng tài khoản chơi tiếp, B không thấy bản của A. |

[Kiến trúc](./5.4-architecture/) · [Giám sát và chi phí](./5.11-monitoring-and-cost/) · [Xử lý lỗi](./5.13-troubleshooting/) · [Dọn tài nguyên](./5.14-cleanup/) · [Kết quả](./5.15-results/).

{{< section-links >}}
