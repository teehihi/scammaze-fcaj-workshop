---
title: "Nhật ký tuần 5"
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

**Khoảng thời gian:** 26/10–01/11/2026

## Mục tiêu

- Thực hành ứng dụng serverless theo sự kiện bằng S3, Lambda và CloudWatch.
- Tạo luồng xử lý ảnh tự động và lưu ảnh kết quả trong S3.
- Cấu hình thông báo khi tải đối tượng lên S3 để kích hoạt Lambda.
- Cấu hình execution role và chỉ cấp các quyền IAM cần thiết.
- Kiểm thử chức năng và điều tra lỗi bằng CloudWatch Logs, Metrics.
- Đánh giá bảo mật, độ tin cậy và chi phí theo AWS Well-Architected.
- Ghi lại kết quả triển khai, cập nhật sơ đồ và tổng hợp nội dung cho đề xuất.
- Dọn tài nguyên AWS tạm sau kiểm thử và xác minh tài nguyên có thể tính phí đã được gỡ.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="26/10/2026" >}}

- Chuẩn bị môi trường phát triển và thiết kế luồng xử lý ảnh bằng S3, Lambda, CloudWatch.
- Xác định luồng dữ liệu, quyền cần thiết, ảnh mẫu và các ca thử.

**Tài liệu tham khảo:** [Amazon S3 Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) · [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="27/10/2026" >}}

- Viết hàm Lambda xử lý ảnh, tạo bucket S3 và cấu hình IAM execution role.
- Thử bằng tệp mẫu rồi xác minh ảnh đã xử lý có thể lưu và tải lại.

**Tài liệu tham khảo:** [Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) · [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [AWS IAM Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="28/10/2026" >}}

- Cấu hình S3 Event Notifications để tự gọi Lambda khi có ảnh mới.
- Kiểm thử toàn luồng, xác minh ảnh đầu ra và tìm hiểu nguy cơ Lambda bị gọi trùng hoặc tự kích hoạt lại.

**Tài liệu tham khảo:** [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) · [AWS Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="29/10/2026" >}}

- Thử ảnh hợp lệ và không hợp lệ.
- Xem quá trình thực thi qua CloudWatch Logs và Metrics, điều tra lỗi xử lý, rà soát quyền IAM, timeout và cách xử lý thất bại.
- Ghi kết quả và kiểm tra hành vi kỳ vọng.

**Tài liệu tham khảo:** [Monitoring AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="30/10/2026" >}}

- Rà soát kết quả, bảo mật, độ tin cậy và chi phí theo AWS Well-Architected.
- Cập nhật sơ đồ và tài liệu.
- Dọn đối tượng, bucket S3, cấu hình sự kiện, Lambda, role và policy tạm khi không còn cần.
- Xác minh tài nguyên đã được gỡ, xem hóa đơn AWS và chốt ghi chú cho đề xuất.

**Tài liệu tham khảo:** [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Pricing Calculator](https://calculator.aws/) · [Deleting an S3 Bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html) · [AWS Lambda Function Management](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-common.html)

{{< /worklog-entry >}}

{{< worklog-entry day="31/10/2026" date="FCAJ Community Day" >}}

Tham dự các phiên về nguồn học AWS, AI trong phát triển, game web nhiều người, Lambda, SQS và mã nguồn mở. [Báo cáo sự kiện](../../4-eventparticipated/4.2-event2/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Thực hành thiết kế và triển khai luồng xử lý ảnh theo sự kiện bằng S3 và Lambda.
- Hiểu cách sự kiện khi tải ảnh lên S3 kích hoạt Lambda để xử lý tự động.
- Áp dụng quyền IAM tối thiểu cho Lambda và truy cập S3.
- Dùng CloudWatch Logs và Metrics để theo dõi thực thi, xác định lỗi ảnh và đánh giá hành vi.
- Rà soát kiểm tra đầu vào, xử lý lỗi, tài nguyên và chi phí để tăng độ tin cậy.
- Dọn tài nguyên lab tạm và rà soát tài nguyên còn lại để giảm nguy cơ phát sinh chi phí.
- Ghi kiến trúc, cách triển khai, kiểm thử, dọn tài nguyên và chi phí cho đề xuất FCAJ.

## Hình ảnh từ Nhật ký thực tập

Một số ảnh đã được che mã tài khoản và định danh tài nguyên.

{{< figure src="images/worklog/figure-2-18.webp" alt="Sơ đồ kiến trúc Serverless cho hệ thống xử lý ảnh sử dụng Amazon S3, AWS Lambda và Amazon CloudWatch." caption="Hình 2.18. Sơ đồ kiến trúc Serverless cho hệ thống xử lý ảnh sử dụng Amazon S3, AWS Lambda và Amazon CloudWatch." >}}

{{< figure src="images/worklog/figure-2-19.webp" alt="Tạo Amazon S3 bucket và tổ chức thư mục lưu trữ dữ liệu đầu vào, đầu ra" caption="Hình 2.19. Tạo Amazon S3 bucket và tổ chức thư mục lưu trữ dữ liệu đầu vào, đầu ra" >}}

{{< figure src="images/worklog/figure-2-20.webp" alt="Cấu hình IAM Execution Role và quyền truy cập Amazon S3 theo nguyên tắc Least Privilege." caption="Hình 2.20. Cấu hình IAM Execution Role và quyền truy cập Amazon S3 theo nguyên tắc Least Privilege." >}}

{{< figure src="images/worklog/figure-2-21.webp" alt="Xây dựng và triển khai AWS Lambda function xử lý thông tin ảnh." caption="Hình 2.21. Xây dựng và triển khai AWS Lambda function xử lý thông tin ảnh." >}}

{{< figure src="images/worklog/figure-2-22.webp" alt="Cấu hình S3 Event Notification để tự động kích hoạt AWS Lambda khi tải ảnh." caption="Hình 2.22. Cấu hình S3 Event Notification để tự động kích hoạt AWS Lambda khi tải ảnh." >}}

{{< figure src="images/worklog/figure-2-23.webp" alt="Kiểm thử quá trình xử lý ảnh và xác nhận kết quả JSON được lưu trữ trên Amazon S3." caption="Hình 2.23. Kiểm thử quá trình xử lý ảnh và xác nhận kết quả JSON được lưu trữ trên Amazon S3." >}}

{{< figure src="images/worklog/figure-2-24.webp" alt="Theo dõi nhật ký thực thi AWS Lambda thông qua Amazon CloudWatch Logs." caption="Hình 2.24. Theo dõi nhật ký thực thi AWS Lambda thông qua Amazon CloudWatch Logs." >}}

{{< figure src="images/worklog/figure-2-25.webp" alt="Theo dõi các chỉ số hoạt động của AWS Lambda thông qua CloudWatch Metrics." caption="Hình 2.25. Theo dõi các chỉ số hoạt động của AWS Lambda thông qua CloudWatch Metrics." >}}

Các hoạt động AWS trong tuần này thuộc bài lab thực hành, chưa phải triển khai SCAMMAZE.
