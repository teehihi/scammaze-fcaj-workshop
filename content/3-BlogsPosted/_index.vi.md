---
title: "Bài viết kỹ thuật"
weight: 3
chapter: false
pre: " <b> 3. </b> "
---

Bài 1 về Amazon CloudWatch đã đăng trong nhóm AWS Study Group VN. Bài 2 và 3 về lưu trữ ứng dụng tĩnh và đồng bộ tiến độ hiện là bản thảo.

{{< section-links >}}

## Hình minh họa từ bản thảo bổ sung

Sơ đồ này đi kèm bản thảo *Building an Intelligent Document Processing System on AWS* của tôi, về cách trích xuất nội dung tài liệu bằng Amazon Textract và phân tích bằng Amazon Bedrock.

{{< figure src="images/blog-2/document-processing-architecture.webp" alt="Người dùng gửi tài liệu qua API Gateway và Lambda. Hệ thống lưu tệp vào S3, trích xuất văn bản bằng Textract, phân tích bằng Bedrock và lưu kết quả vào DynamoDB." caption="Kiến trúc đề xuất trong bản thảo về xử lý tài liệu." >}}
