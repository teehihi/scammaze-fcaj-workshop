---
title: "Tổng quan workshop"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

SCAMMAZE là game mô phỏng nhận thức lừa đảo góc nhìn thứ nhất. Chơi chương 1, *The Urgent Call*, để tìm hiểu cách hành vi tiếp theo có thể nối tiếp một thông tin giả mạo và cách phần tổng kết liên hệ quyết định với bằng chứng.

## Đối tượng và mục tiêu

Workshop dành cho người đã quen với Git, JavaScript và kiến thức AWS cơ bản. Bạn sẽ chạy hai ứng dụng frontend, theo dõi một hành động từ cảnh 3D đến reducer và giải thích nơi trình duyệt lưu checkpoint. Lab sau đó hướng đến thiết kế và kiểm tra lưu trữ riêng tư, đồng bộ có xác thực và kiểm soát chi phí.

## Đầu ra và phạm vi

| Phần | Đầu ra kỳ vọng |
| --- | --- |
| Frontend cục bộ **IMPLEMENTED** | Trang giới thiệu, menu trò chơi, chương 1 và luồng tiếp tục từ bản lưu. |
| Lab AWS **PLANNED** | S3 riêng tư và CloudFront, đăng nhập Cognito, đồng bộ qua API Gateway và Lambda, lưu trên DynamoDB. |
| Vận hành **PLANNED** | IAM quyền tối thiểu, triển khai tái lập bằng SAM, cảnh báo CloudWatch, AWS Budgets và kiểm chứng dọn dẹp. |

Thực hiện theo thứ tự. Bài tập cục bộ tạo đường cơ sở trước khi bổ sung kết quả quan sát thực tế vào các bước đám mây. Xem [tổng quan dự án](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/README.md).
