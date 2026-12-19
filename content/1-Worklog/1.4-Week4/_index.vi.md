---
title: "Nhật ký tuần 4"
weight: 4
chapter: false
pre: " <b> 1.4. </b> "
---

**Khoảng thời gian:** 19–25/10/2026

## Mục tiêu

- Xây dựng REST API serverless với API Gateway, Lambda và DynamoDB.
- Nắm quy trình thiết kế API, kiểm tra request, xử lý lỗi và tích hợp cơ sở dữ liệu.
- Áp dụng quyền IAM tối thiểu cho Lambda và quyền truy cập tài nguyên.
- Triển khai, kiểm thử trên AWS Console và tìm hiểu IaC với SAM hoặc CloudFormation.
- Giám sát bằng CloudWatch Logs, Metrics, Alarms và gửi thông báo qua SNS.
- Mô phỏng lỗi ứng dụng, phân tích log, metric và phản hồi HTTP.
- Đánh giá bảo mật, vận hành, độ tin cậy và chi phí theo AWS Well-Architected.
- Hoàn thiện bài toán, yêu cầu, kiến trúc, phạm vi và cách kiểm chứng đề xuất FCAJ.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="19/10/2026" >}}

- Xem lại kiến trúc tuần 3.
- Xác định bài toán cho REST API serverless, các endpoint, cấu trúc yêu cầu và phản hồi, cùng mô hình dữ liệu DynamoDB.

**Tài liệu tham khảo:** [Amazon API Gateway - HTTP API with DynamoDB](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-dynamo-db.html) · [Amazon DynamoDB - Data modeling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-modeling-nosql.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="20/10/2026" >}}

- Tích hợp API Gateway, Lambda và DynamoDB, thử CRUD và xử lý dữ liệu không hợp lệ, bản ghi không tồn tại và lỗi ứng dụng.

**Tài liệu tham khảo:** [Tutorial: Build an HTTP API with API Gateway and Lambda](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway-tutorial.html) · [API Gateway - HTTP API with DynamoDB](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-dynamo-db.html)

Cùng ngày, đăng Blog 1 về Amazon CloudWatch. [Blog 1](../../3-blogsposted/3.1-blog1/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="21/10/2026" >}}

- Cấu hình IAM execution role và quyền tối thiểu.
- Tìm hiểu SAM hoặc CloudFormation để định nghĩa và triển khai hạ tầng có thể tái lập.

**Tài liệu tham khảo:** [Lambda execution roles](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="22/10/2026" >}}

- Cấu hình giám sát CloudWatch và cảnh báo SNS.
- Mô phỏng lỗi, xem log và metric, ghi lại các bước chẩn đoán.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [Monitoring Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html) · [Using CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) · [Using SNS with CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="23/10/2026" >}}

- Kiểm thử toàn luồng, rà soát bảo mật, độ tin cậy và chi phí.
- Cập nhật sơ đồ kiến trúc và đề xuất workshop FCAJ.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [FCAJ Regulations](https://hcm-rules.awsfcaj.com/) · [FCAJ Workshop Template](https://github.com/thienluhoan/fcj-workshop-template) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Lambda best practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Hiểu qua thực hành cách xây dựng REST API serverless với API Gateway, Lambda và DynamoDB.
- Thực hành CRUD, kiểm tra request, xử lý bản ghi không tồn tại và lỗi ứng dụng.
- Hiểu rõ hơn execution role và quyền tối thiểu. Tìm hiểu SAM hoặc CloudFormation để triển khai có thể tái lập.
- Dùng CloudWatch Logs, Metrics và Alarms để theo dõi và phân tích lỗi. Tìm hiểu cách SNS chuyển thông báo.
- Rà soát ứng dụng theo AWS Well-Architected và cập nhật sơ đồ, phương pháp kiểm thử và chi phí cho đề xuất FCAJ.

## Hình ảnh từ Nhật ký thực tập

Một số ảnh đã được che mã tài khoản và định danh tài nguyên.

{{< figure src="images/blog-1/publication.png" alt="Bài đăng Blog 01 trên AWS Study Group VN" caption="Hình 2.11. Bài đăng Blog 01 trên AWS Study Group VN" >}}

{{< figure src="images/worklog/figure-2-12.webp" alt="Tạo bảng Week4Tasks trên Amazon DynamoDB để lưu trữ dữ liệu công việc." caption="Hình 2.12. Tạo bảng Week4Tasks trên Amazon DynamoDB để lưu trữ dữ liệu công việc." >}}

{{< figure src="images/worklog/figure-2-13.webp" alt="Kiểm thử hàm AWS Lambda và xác nhận khả năng truy vấn dữ liệu từ Amazon DynamoDB." caption="Hình 2.13. Kiểm thử hàm AWS Lambda và xác nhận khả năng truy vấn dữ liệu từ Amazon DynamoDB." >}}

{{< figure src="images/worklog/figure-2-14.webp" alt="Cấu hình IAM Execution Role và quyền truy cập DynamoDB theo nguyên tắc Least Privilege." caption="Hình 2.14. Cấu hình IAM Execution Role và quyền truy cập DynamoDB theo nguyên tắc Least Privilege." >}}

{{< figure src="images/worklog/figure-2-15.webp" alt="Xem Log Event bằng CloudWatch" caption="Hình 2.15. Xem Log Event bằng CloudWatch" >}}

{{< figure src="images/worklog/figure-2-16.webp" alt="Theo dõi CloudWatch Metrics" caption="Hình 2.16. Theo dõi CloudWatch Metrics" >}}

{{< figure src="images/worklog/figure-2-08.webp" alt="Sơ đồ minh họa Amazon CloudWatch được dùng lại trong phần lab Task Manager của nhật ký." caption="Hình 2.17. Sơ đồ minh họa Amazon CloudWatch được dùng lại trong phần lab Task Manager của nhật ký." >}}

Các hoạt động AWS trong tuần này thuộc bài lab thực hành, chưa phải triển khai SCAMMAZE.
