---
title: "Giới thiệu kiến trúc Serverless cho SCAMMAZE"
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
menuTitle: "Bài viết 1"
---

{{% notice warning %}}
Trạng thái: DRAFT — Chưa xuất bản
{{% /notice %}}

- Đường dẫn bài viết — [EVIDENCE REQUIRED: URL bài đã đăng]
- Ngày xuất bản — [EVIDENCE REQUIRED: Ngày đăng thực tế]
- Liên kết AWS Study Group — [EVIDENCE REQUIRED: URL bài trong nhóm]
- Ảnh minh chứng — [EVIDENCE REQUIRED: Ảnh công bố được phép chia sẻ]


## Giới thiệu và vấn đề

SCAMMAZE dựng cảnh điều tra góc nhìn thứ nhất và xử lý quyết định trên trình duyệt. Checkpoint hiện nằm trong bộ nhớ cục bộ. Đồng bộ nhiều thiết bị là một bài toán riêng, cần danh tính và lưu trữ bền vững, trong khi di chuyển, quan sát và trả lời vẫn có thể xử lý tại máy.

## Khái niệm kỹ thuật và kiến trúc đề xuất

**PLANNED.** Thành phần serverless xử lý yêu cầu khi phát sinh. CloudFront phân phối tệp có phiên bản từ S3 riêng tư. Sau khi đăng nhập, người dùng gửi access token Cognito tới API Gateway. Lambda kiểm tra cấu trúc checkpoint và ghi có điều kiện vào DynamoDB. Khách dùng chức năng lưu trên trình duyệt. SAM định nghĩa môi trường lab có thể tái lập, còn CloudWatch ghi nhận chỉ số vận hành.

## Triển khai, bảo mật và chi phí

Bắt đầu với một thao tác đọc và một thao tác ghi theo revision. Thử toàn luồng với hai tài khoản thử nghiệm, revision cũ và token hết hạn. Giữ checkpoint cục bộ khi quá thời gian và giới hạn số lần thử lại. Lấy chủ sở hữu từ claim đã xác thực, giới hạn IAM theo hành động cần thiết trên bảng và loại token cùng nội dung bản lưu khỏi log.

Chi phí phụ thuộc lưu lượng CDN, mức sử dụng API và Lambda, truy cập DynamoDB và hạn giữ log. Đo từng nhóm riêng. Gửi mọi thao tác vào API làm tăng số request và log mà chế độ khách không cần.

## Kết quả học tập

Người đọc có thể vẽ ranh giới trình duyệt và đám mây, đồng thời giải thích vai trò của từng dịch vụ trong phân phối ứng dụng và bảo vệ tính năng đám mây tự chọn.

## Tài liệu tham khảo

- [SCAMMAZE architecture](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md)
- [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
