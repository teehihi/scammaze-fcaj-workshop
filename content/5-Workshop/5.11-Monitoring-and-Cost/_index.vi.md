---
title: "Giám sát và dự toán chi phí"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

## 1. Xem nhật ký và số liệu có sẵn

1. Sau một lần sao lưu, mở **AWS Console → CloudWatch → Logs → Log groups → /aws/lambda/[STACK_NAME]-save**. Kiểm tra **Retention** là **7 days**. Mở luồng nhật ký mới nhất và tìm các dòng **START**, **END**, **REPORT** để xem thời gian chạy và bộ nhớ đã dùng. Không ghi nội dung bản lưu hoặc token vào nhật ký.
2. **Lambda → Functions → [STACK_NAME]-save → Monitor**: xem Invocations, Errors, Duration, chọn cửa sổ 1 giờ. **API Gateway → APIs → [HTTP API] → Monitor** hoặc **CloudWatch → Metrics → All metrics → API Gateway**: xem **Count**, **4xx** và **5xx** theo API và stage. Tài khoản chưa có bản lưu có thể nhận **GET 404** dù hệ thống vẫn hoạt động bình thường. **Errors = 0** ở Lambda không có nghĩa mọi phản hồi HTTP đều thành công. Số liệu có thể xuất hiện chậm hơn nhật ký.

Trong khoảng **19/12/2026, 16:30–18:30 (giờ Việt Nam)**, API Gateway ghi nhận **33 yêu cầu, 8 phản hồi 4xx và 0 phản hồi 5xx**. Lambda ghi nhận **8 lượt gọi, 0 lỗi thực thi**; lần lâu nhất mất **412,98 ms**. {{< evidence-link file="scammaze-monitoring-2026-12-19.json" label="Số liệu trích từ CloudWatch qua AWS CLI" >}}.

**Cảnh báo lỗi API (chưa triển khai):** Nhóm không tìm thấy CloudWatch Alarm gắn với API hoặc Lambda của bản demo. Nếu quản trị viên duyệt, có thể tạo cảnh báo cho **5xx** ở stage **$default**: cảnh báo khi **Sum ≥ 1** trong **5 phút**, với **1/1** điểm đo vượt ngưỡng; không cảnh báo chỉ vì thiếu dữ liệu. Cảnh báo chuẩn dựa trên một chỉ số có giá niêm yết khoảng **0,10 USD/tháng** ở Singapore trước khi áp dụng mức miễn phí, chưa tính SNS nếu dùng. Nếu không cấu hình hành động, cảnh báo chỉ đổi trạng thái trong CloudWatch, không gửi thông báo. [Chỉ số HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-metrics.html) · [Đơn giá CloudWatch tại Singapore](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/ap-southeast-1/index.json).

{{< figure src="images/workshop/13-cloudwatch-log.png" alt="AWS Console, 19/12/2026 khoảng 19:44 ICT: log group của Lambda giữ nhật ký 7 ngày." caption="AWS Console, 19/12/2026 khoảng 19:44 ICT: log group của Lambda giữ nhật ký 7 ngày." >}}

## 2. Ước tính chi phí mỗi tháng ở Singapore

Giả định **20 người dùng**, mỗi người **25 lần sao lưu và 25 lần chơi tiếp từ đám mây**. Mỗi lần sao lưu gọi GET lấy revision rồi PUT; mỗi lần chơi tiếp gọi một GET. Tổng **1.000 GET + 500 PUT**. Dự phòng thêm tối đa 1.500 yêu cầu kiểm tra trước (**OPTIONS**) do CORS; các yêu cầu này không gọi Lambda. Bản lưu điển hình 20 KiB, làm tròn **21 KiB** gồm metadata; lần đọc mạnh tính 6 RRU, lần ghi 21 WRU. Ở Lambda giả định 0,2 giây và 0,25 GB mỗi invocation; đây không phải số liệu đo hiệu năng.

| Dịch vụ | Lượng dùng × đơn giá Singapore | USD/tháng |
| --- | --- | ---: |
| API Gateway HTTP API | 3.000 request × $1,25/triệu | 0,00375 |
| Lambda x86 | 1.500 request × $0,20/triệu + 75 GB-giây × $0,0000166667 | 0,00155 |
| DynamoDB Standard on-demand | 6.000 RRU × $0,1425/triệu + 10.500 WRU × $0,71/triệu + 0,001 GB-tháng × $0,285 | 0,00860 |
| CloudWatch Logs | 0,01 GB ingest × $0,70 + 0,003 GB-tháng lưu × $0,03 | 0,00709 |
| S3 Standard của SAM | 0,02 GB-tháng × $0,025 + 50 PUT × $0,005/1.000 + 100 GET × $0,0004/1.000 | 0,00079 |
| Cognito Lite | 20 MAU trực tiếp nằm trong mức 10.000 MAU miễn phí công bố, nếu tài khoản đủ điều kiện | 0,00000 |
| **Tổng ước tính** | **Chưa trừ miễn phí/tín dụng khác** | **≈ 0,0218** |

Dùng giá niêm yết kiểm tra ngày **19/12/2026**: [HTTP API](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonApiGateway/current/ap-southeast-1/index.json), [Lambda](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSLambda/current/ap-southeast-1/index.json), [DynamoDB](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonDynamoDB/current/ap-southeast-1/index.json), [CloudWatch](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/ap-southeast-1/index.json), [S3](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/ap-southeast-1/index.json), [Cognito](https://aws.amazon.com/cognito/pricing/). Dòng DynamoDB dùng giá lưu trữ trước khi áp mức miễn phí đã có. Không tính Vercel, thuế, truyền Internet vượt hạn mức miễn phí gộp của tài khoản AWS, alarm tùy chọn hoặc dịch vụ chưa dựng. Đây **không** phải hóa đơn hay cam kết giá. Khi lượng sử dụng thay đổi, tính lại số lần đọc và ghi, yêu cầu OPTIONS, yêu cầu gửi lại và kích thước bản lưu thực tế.

[Bản dự toán đã lưu trên AWS Pricing Calculator](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) hiển thị **0,02 USD/tháng** và **0,24 USD/12 tháng** cho năm hạng mục tại Singapore: HTTP API, Lambda, DynamoDB, CloudWatch Logs và S3 lưu gói SAM. Calculator làm tròn số hiển thị và dùng giả định lưu trữ riêng. Mô hình chi tiết ở bảng trên tính khoảng 0,0218 USD/tháng và ghi riêng điều kiện miễn phí Cognito Lite; bản Calculator không có dòng Cognito. Cả hai đều không phải chi phí thực tế phát sinh.

{{< figure src="images/workshop/15-aws-pricing-calculator.png" alt="Bản dự toán AWS cho SCAMMAZE, với năm hạng mục tại Singapore." caption="AWS Pricing Calculator, 19/12/2026: 0,02 USD/tháng và 0,24 USD cho 12 tháng. Đây là chi phí dự toán, không phải số tiền đã phát sinh." >}}

Để lập bản tính riêng: [AWS Pricing Calculator](https://calculator.aws/) → **Create estimate → Add service** → chọn **Asia Pacific (Singapore)** cho từng dịch vụ; nhập số request/dung lượng từ bảng. Chọn **HTTP API**, **on-demand**, **x86**, **Standard Logs/Standard S3** tương ứng; không chọn REST API hoặc provisioned DynamoDB.

## 3. Ngân sách tài khoản AWS

AWS Budgets của tài khoản demo đặt **1 USD/tháng**, ngưỡng chi phí thực tế **85% và 100%**, ngưỡng dự báo **100%**. Đây là cảnh báo **chi phí cấp tài khoản**, không phải alarm theo dõi lỗi API và không tự ngắt dịch vụ. Ảnh bên dưới xác nhận mức ngân sách đã đặt, không xác nhận email đã được gửi hay nhận.

Nếu được phép cấu hình ngân sách cho sandbox riêng, vào **Billing and Cost Management → Budgets → Create budget → Use a template (simplified) → Monthly cost budget**. Nhập tên, số tiền được chủ sandbox phê duyệt và email nhận cảnh báo rồi chọn **Create budget**.

{{< figure src="images/workshop/14-aws-budget.png" alt="AWS Billing Console, 19/12/2026: bảng Budgets hiển thị mức 1 USD/tháng." caption="AWS Billing Console, 19/12/2026: bảng Budgets hiển thị mức 1 USD/tháng." >}}
