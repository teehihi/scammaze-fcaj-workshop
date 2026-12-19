---
title: "Nhật ký tuần 7"
weight: 7
chapter: false
pre: " <b> 1.7. </b> "
---

**Khoảng thời gian:** 09–15/11/2026. Daily Worklog ghi các hoạt động từ ngày 09 đến 13/11.

## Mục tiêu

- Thực hành CI/CD cho ứng dụng serverless bằng GitHub Actions và AWS.
- Tự động kiểm tra ứng dụng, cài thư viện phụ thuộc, đóng gói và triển khai.
- Hiểu cách kết nối kho GitHub với hạ tầng AWS qua xác thực an toàn.
- Dùng OIDC và IAM role để xác thực GitHub Actions với AWS.
- Tìm hiểu chiến lược triển khai, cấu hình theo môi trường và vòng đời ứng dụng.
- Rà soát quyền IAM, quản lý cấu hình an toàn và quyền tối thiểu.
- Đánh giá thời gian thực thi, cấp phát bộ nhớ và cấu hình đồng thời của Lambda.
- Dùng CloudWatch theo dõi ứng dụng, xem log và nhận diện vấn đề vận hành.
- Rà soát độ tin cậy triển khai, xử lý thất bại và quay lui.
- Hoàn thiện kiến trúc, tài liệu triển khai và tài liệu demo cho đề xuất FCAJ.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="09/11/2026" >}}

- Rà soát Product Catalog API và quy trình AWS SAM của tuần trước.
- Tạo kho GitHub, đưa mã nguồn lên và rà soát cách tổ chức thư mục.
- Chuẩn bị cấu hình triển khai và tham số riêng theo môi trường.

**Tài liệu tham khảo:** [GitHub Documentation](https://docs.github.com/en/get-started) · [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="10/11/2026" >}}

- Tìm hiểu GitHub Actions và thiết lập CI để kiểm tra mã, cú pháp Python, mẫu SAM và dựng ứng dụng.
- Cấu hình quyền workflow và secrets cần thiết.
- Thiết lập xác thực GitHub Actions với AWS bằng OIDC và IAM role.

**Tài liệu tham khảo:** [GitHub Actions Documentation](https://docs.github.com/en/actions) · [GitHub Actions OIDC Documentation](https://docs.github.com/en/actions/concepts/security/openid-connect) · [AWS IAM Documentation](https://docs.aws.amazon.com/iam/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="11/11/2026" >}}

- Mở rộng CI thành CI/CD với bước triển khai SAM.
- Cấu hình lệnh, Region và stack CloudFormation.
- Kích hoạt quy trình bằng một thay đổi mã trên GitHub, theo dõi các bước và kiểm tra bản cập nhật được triển khai trong lab.
- Tìm hiểu xử lý thất bại và quay lui.

**Tài liệu tham khảo:** [AWS SAM CI/CD Documentation](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploying-cicd-overview.html) · [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/) · [GitHub Actions Documentation](https://docs.github.com/en/actions) · [AWS SAM Deployment Preferences](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-deploymentpreference.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="12/11/2026" >}}

- Rà soát quyền IAM, trust policy OIDC, biến môi trường và quản lý cấu hình nhạy cảm.
- Xem bộ nhớ, thời gian chạy và mức đồng thời của Lambda.
- Phân tích hành vi và vấn đề hiệu năng qua CloudWatch Logs và Metrics, rồi rà soát cách giám sát.

**Tài liệu tham khảo:** [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS IAM Documentation](https://docs.aws.amazon.com/iam/) · [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/) · [AWS Secrets Manager Documentation](https://docs.aws.amazon.com/secretsmanager/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="13/11/2026" >}}

- Rà soát toàn luồng ứng dụng và CI/CD, gồm kết quả dựng, triển khai, chức năng, bảo mật, giám sát và độ tin cậy.
- Đối chiếu bảo mật, độ tin cậy, hiệu năng và chi phí theo AWS Well-Architected.
- Cập nhật sơ đồ, quy trình triển khai và tài liệu demo cho đề xuất.

**Tài liệu tham khảo:** [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS Serverless Applications Lens](https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html) · [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html) · [AWS Pricing Calculator](https://calculator.aws/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Thực hành dùng GitHub Actions để tự động kiểm tra, dựng và triển khai serverless.
- Tích hợp SAM và CloudFormation với GitHub Actions để triển khai bản cập nhật khi nhánh main đổi.
- Hiểu cách dùng OIDC với IAM role để giảm nhu cầu lưu thông tin xác thực dài hạn.
- Tổ chức mã nguồn và workflow tự động trong kho GitHub.
- Hiểu thêm cách cấp quyền IAM tối thiểu, cấu hình môi trường và thiết lập trust policy cho OIDC.
- Tìm hiểu bộ nhớ, thời gian thực thi và mức đồng thời Lambda cùng giám sát CloudWatch.
- Củng cố cách kiểm tra triển khai, xử lý lỗi workflow, quay lui và thực hành vận hành.
- Rà soát bảo mật, độ tin cậy, hiệu năng và chi phí theo AWS Well-Architected.
- Tổng hợp workflow, sơ đồ, tài liệu, quy trình triển khai và minh chứng demo cho đề xuất FCAJ.

## Hình ảnh từ Nhật ký thực tập

Một số ảnh đã được che mã tài khoản và định danh tài nguyên.

{{< figure src="images/worklog/figure-2-33.webp" alt="Repository mẫu chứa code của tuần 6" caption="Hình 2.33. Repository mẫu chứa code của tuần 6" >}}

{{< figure src="images/worklog/figure-2-34.webp" alt="Cấu hình OIDC Identity Provider" caption="Hình 2.34. Cấu hình OIDC Identity Provider" >}}

{{< figure src="images/worklog/figure-2-35.webp" alt="Cấu hình Github Secrets" caption="Hình 2.35. Cấu hình Github Secrets" >}}

{{< figure src="images/worklog/figure-2-36.webp" alt="Lượt chạy GitHub Actions ở bước cấu hình thông tin xác thực AWS." caption="Hình 2.36. GitHub Actions đang cấu hình thông tin xác thực AWS trong quy trình kiểm tra, build và triển khai." >}}

Các hoạt động AWS trong tuần này thuộc bài lab thực hành, chưa phải triển khai SCAMMAZE.
