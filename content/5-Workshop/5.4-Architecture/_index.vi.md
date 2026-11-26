---
title: "Thiết kế kiến trúc"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

## IMPLEMENTED — kiến trúc trình duyệt

Trang giới thiệu và game dựng độc lập. Game tải cảnh, xử lý quyết định trong reducer, cập nhật giao diện và lưu checkpoint qua lớp lưu cục bộ. Xem [ghi chú kiến trúc dự án](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md). Phương án hosting AWS trong workshop cần được rà soát trong dự án nguồn trước khi áp dụng.

## PLANNED — các luồng AWS

| Luồng | Trình tự và ranh giới |
| --- | --- |
| Phân phối nội dung | Trình duyệt tải tệp qua HTTPS từ CloudFront. Khi cache miss, CloudFront đọc có chữ ký từ origin REST S3 riêng tư. |
| Xác thực | Trình duyệt mở đăng nhập Cognito theo authorization code và PKCE, đổi code rồi dùng access token với HTTP API. |
| Đồng bộ checkpoint | API Gateway kiểm tra token và scope. Lambda kiểm tra yêu cầu và tạo khóa DynamoDB theo subject đã xác thực. DynamoDB trả bản lưu hoặc cập nhật theo revision có điều kiện. |
| Mốc học tập | Lô sự kiện xác thực có thể gửi các loại sự kiện cho phép với ID ổn định để loại trùng. Gameplay tiếp tục ở máy khách. |
| Vận hành | AWS SAM định nghĩa môi trường. IAM giới hạn quyền triển khai và quyền lúc chạy. CloudWatch thu tín hiệu vận hành, AWS Budgets gửi cảnh báo chi phí. |

## Sơ đồ do chủ báo cáo tự vẽ

[EVIDENCE REQUIRED: Tệp draw.io do chủ báo cáo tự vẽ và bản xuất sơ đồ]

Dùng biểu tượng AWS chính thức, thể hiện tài khoản/Region, ranh giới tin cậy của trình duyệt, quyền truy cập kho riêng, luồng access token và đường giám sát riêng. Sau triển khai, đối chiếu sơ đồ với stack thực tế và giải thích từng kết nối. Xem [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) và [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
