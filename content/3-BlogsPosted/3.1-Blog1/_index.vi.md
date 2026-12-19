---
title: "Amazon CloudWatch – Làm sao biết ứng dụng serverless đang gặp lỗi?"
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
menuTitle: "Bài viết 1"
---

Em đăng bài này trong nhóm AWS Study Group VN ngày **20/10/2026**. [Bài đăng gốc trên Facebook](https://www.facebook.com/photo?fbid=2559514877847641&set=gm.2310918799673079&idorvanity=660548818043427)

## Vấn đề giám sát

Ứng dụng có thể triển khai thành công rồi phát sinh lỗi hoặc phản hồi chậm. Amazon CloudWatch cung cấp các tín hiệu giúp người vận hành nhận biết và điều tra sự cố mà không phải theo dõi AWS Console liên tục.

- **Logs** ghi lại điều xảy ra trong lúc thực thi để phục vụ điều tra lỗi.
- **Metrics** theo dõi sự thay đổi của chỉ số như `Invocations`, `Errors` và `Duration` của Lambda.
- **Alarms** đánh giá chỉ số theo các kỳ đã cấu hình và có thể gửi thông báo khi trạng thái thay đổi.
- **Dashboards** đặt nhiều tín hiệu cạnh nhau để so sánh số lỗi, lưu lượng và thời gian thực thi.

## Kiến trúc minh họa

Trong ví dụ của bài viết, Cognito cấp token cho client đã đăng nhập. API Gateway HTTP API kiểm tra token và scope của route trước khi gọi Lambda. Hàm sử dụng IAM execution role để đọc hoặc ghi dữ liệu cần thiết trong DynamoDB và gửi nhật ký ứng dụng sang CloudWatch Logs. Ví dụ đặt thời gian giữ log là bảy ngày.

Lambda gửi metric thực thi độc lập với log ứng dụng. CloudWatch Alarm đánh giá metric `Errors` và có thể gửi sự kiện đến SNS topic khi chuyển sang `ALARM`. Người nhận đã xác nhận đăng ký sẽ nhận email. AWS Budgets theo dõi chi phí qua luồng thông báo riêng.

{{< figure src="images/blog-1/cloudwatch-architecture.png" alt="Ví dụ CloudWatch với client đã đăng nhập gọi API Gateway và Lambda, metric Lambda được cảnh báo đánh giá rồi thông báo qua Amazon SNS" caption="Sơ đồ giám sát và cảnh báo minh họa trong bài viết." >}}

## Phân tích khi có sự cố

Nếu Lambda gặp ngoại lệ chưa xử lý, kiểm tra metric lỗi và xem log tương ứng. HTTP 4xx hoặc 5xx cũng có thể phát sinh ở API Gateway hoặc đến từ phản hồi nghiệp vụ của một lần gọi Lambda đã thực thi thành công. Đối chiếu chỉ số tầng API với metric của Lambda để xác định nơi cần kiểm tra.

Cấp quyền IAM tối thiểu, tránh ghi token và thông tin xác thực vào log, chọn thời gian lưu phù hợp và điều chỉnh ngưỡng cảnh báo theo lưu lượng kỳ vọng. Theo dõi chi phí nạp, lưu log và cảnh báo. Sơ đồ trên minh họa một cách giám sát API, không phải sơ đồ đã triển khai của SCAMMAZE. [Phần giám sát trong Workshop](../../5-workshop/5.11-monitoring-and-cost/) trình bày riêng số liệu đã đo và bài thực hành cấu hình cảnh báo.

## Minh chứng bài đăng

{{< figure src="images/blog-1/publication.png" alt="Ảnh chụp bài CloudWatch tiếng Việt trong nhóm AWS Study Group VN và ngày đăng 20 tháng 10" caption="Bài viết đăng trong nhóm AWS Study Group VN ngày 20/10/2026." >}}

## Tài liệu tham khảo

- [Tổng quan Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)
- [Chỉ số Lambda](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html)
- [Cảnh báo CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html)
- [JWT authorizer cho API Gateway HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
