---
title: "Nhật ký tuần 6"
weight: 6
chapter: false
pre: " <b> 1.6. </b> "
---

**Khoảng thời gian:** 02–08/11/2026

## Mục tiêu

- Thực hành tự động hóa triển khai hạ tầng AWS bằng IaC.
- Dùng AWS SAM để định nghĩa, dựng, kiểm tra và triển khai tài nguyên serverless.
- Dùng CloudShell trên trình duyệt để quản lý, triển khai tài nguyên.
- Thiết kế ứng dụng serverless với Lambda, API Gateway và DynamoDB.
- Tổ chức mã nguồn và cấu hình hạ tầng để dễ bảo trì.
- Cải thiện độ tin cậy qua kiểm tra đầu vào, xử lý ngoại lệ và kiểm thử chức năng.
- Tìm hiểu CI/CD để tự động hóa bước dựng và triển khai.
- Rà soát kiến trúc, IAM, giám sát và các bước triển khai.
- Hoàn thành tài liệu kỹ thuật và minh chứng hỗ trợ đề xuất FCAJ.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="02/11/2026" >}}

- Khám phá AWS CloudShell, kiểm tra AWS CLI, SAM CLI, Python và Git.
- Khởi tạo dự án serverless, tổ chức thư mục, mã Lambda và tệp cấu hình hạ tầng.

**Tài liệu tham khảo:** [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS SAM CLI Documentation](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-command-reference.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="03/11/2026" >}}

- Thiết kế Product Catalog API, endpoint REST và cấu trúc dữ liệu quản lý sản phẩm.
- Viết hàm Lambda Python để tạo, đọc, sửa, xóa sản phẩm và cấu hình DynamoDB.

**Tài liệu tham khảo:** [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/pdfs/amazondynamodb/latest/developerguide/dynamodb-dg.pdf) · [Amazon API Gateway Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="04/11/2026" >}}

- Định nghĩa Lambda, API Gateway, DynamoDB, role IAM và biến môi trường trong template.yaml bằng SAM.
- Kiểm tra mẫu SAM, đóng gói và triển khai qua CloudShell.
- Rà soát stack CloudFormation và kiểm tra tài nguyên được tạo.

**Tài liệu tham khảo:** [AWS SAM Template Specification](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/) · [AWS SAM Deployment Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-deploying.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="05/11/2026" >}}

- Kiểm thử Product Catalog API đã triển khai trong bài lab.
- Thử CRUD với yêu cầu hợp lệ, dữ liệu sai, bản ghi không tồn tại và lỗi ứng dụng.
- Đối chiếu DynamoDB và log Lambda trên CloudWatch, đồng thời tìm hiểu CI/CD và cách GitHub Actions tự động kiểm tra, triển khai.

**Tài liệu tham khảo:** [AWS Lambda Testing Documentation](https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html) · [Amazon DynamoDB Documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) · [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/) · [GitHub Actions Documentation](https://docs.github.com/en/actions)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="06/11/2026" >}}

- Kiểm thử toàn luồng.
- Rà soát kiến trúc, quyền IAM, môi trường, log CloudWatch và tính nhất quán khi triển khai.
- Đánh giá độ tin cậy và mức dùng tài nguyên.
- Cập nhật sơ đồ, sắp xếp mã và tài liệu, tổng hợp kết quả cho đề xuất FCAJ.

**Tài liệu tham khảo:** [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS Serverless Applications Lens](https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Thực hành quản lý hạ tầng serverless bằng mẫu khai báo AWS SAM.
- Dùng CloudShell để quản lý mã nguồn, chạy lệnh triển khai và làm việc với AWS trên trình duyệt.
- Thiết kế và thực hiện Product Catalog API bằng Lambda, API Gateway và DynamoDB.
- Thực hành kiểm tra, đóng gói và triển khai bằng SAM CLI và CloudFormation.
- Rèn kỹ năng kiểm thử REST API với dữ liệu sai, bản ghi không tồn tại và lỗi ứng dụng.
- Hiểu rõ hơn giám sát Lambda, CloudWatch Logs, quyền IAM và độ tin cậy.
- Tìm hiểu GitHub Actions để tự động kiểm tra, đóng gói và triển khai.
- Cập nhật sơ đồ, quy trình triển khai, kiểm thử và tài liệu cho đề xuất FCAJ.

## Hình ảnh từ Nhật ký thực tập

Một số ảnh đã được che mã tài khoản và định danh tài nguyên.

{{< figure src="images/worklog/figure-2-26.webp" alt="Cấu trúc thư mục sau khi khởi tạo dự án" caption="Hình 2.26. Cấu trúc thư mục sau khi khởi tạo dự án" >}}

{{< figure src="images/worklog/figure-2-27.webp" alt="Cấu trúc file template.yaml" caption="Hình 2.27. Cấu trúc file template.yaml" >}}

{{< figure src="images/worklog/figure-2-28.webp" alt="Build thành công AWS SAM CLI" caption="Hình 2.28. Build thành công AWS SAM CLI" >}}

{{< figure src="images/worklog/figure-2-29.webp" alt="Deploy lên AWS bằng SAM CLI" caption="Hình 2.29. Deploy lên AWS bằng SAM CLI" >}}

{{< figure src="images/worklog/figure-2-30.webp" alt="Có APi trên CloudFormation" caption="Hình 2.30. Có APi trên CloudFormation" >}}

{{< figure src="images/worklog/figure-2-31.webp" alt="CRUD sản phẩm thành công" caption="Hình 2.31. CRUD sản phẩm thành công" >}}

{{< figure src="images/worklog/figure-2-32.webp" alt="Log trên CloudWatch" caption="Hình 2.32. Log trên CloudWatch" >}}

Các hoạt động AWS trong tuần này thuộc bài lab thực hành, chưa phải triển khai SCAMMAZE.
