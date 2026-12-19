---
title: "Nhật ký tuần 3"
weight: 3
chapter: false
pre: " <b> 1.3. </b> "
---

**Khoảng thời gian:** 12–18/10/2026

## Mục tiêu

- Ôn các dịch vụ và khái niệm AWS đã học.
- Hiểu Amazon CloudWatch và vai trò giám sát tài nguyên, ứng dụng AWS.
- Tìm hiểu Logs, Metrics, Dashboards và Alarms để giám sát và xử lý lỗi.
- Cải thiện kỹ năng AWS CLI và nắm thao tác quản lý tài nguyên cơ bản.
- Tìm hiểu IAM role cho EC2 và cách truy cập dịch vụ AWS an toàn.
- Nghiên cứu đề tài workshop và quy định FCAJ.
- Học cách vẽ sơ đồ kiến trúc theo thực hành tốt của AWS.
- Nghiên cứu và chuẩn bị bài CloudWatch về giám sát ứng dụng serverless.
- Phác thảo ý tưởng đề xuất workshop cá nhân.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="12/10/2026" >}}

- Ôn kiến thức tuần 2, AWS Free Plan, AWS Budgets và dọn tài nguyên.
- Phân biệt Logs, Metrics, Alarms và Dashboards trong CloudWatch.
- Xem cách dịch vụ AWS phát sinh log và chỉ số giám sát.

**Tài liệu tham khảo:** [AWS CloudWatch Workshop](https://000008.awsstudygroup.com/) · [What is Amazon CloudWatch?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) · [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="13/10/2026" >}}

- Thực hành dùng AWS CLI kiểm tra tài nguyên.
- Tìm hiểu IAM role cho EC2, thông tin xác thực tạm thời, execution role và quyền tối thiểu.
- Đọc các thực hành bảo mật khi truy cập dịch vụ AWS.

**Tài liệu tham khảo:** [AWS CLI](https://000011.awsstudygroup.com/) · [IAM role for EC2](https://000048.awsstudygroup.com/) · [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="14/10/2026" >}}

- Nghiên cứu kiến trúc giám sát serverless với API Gateway, Lambda, DynamoDB, CloudWatch và SNS.
- Tìm hiểu xác thực Cognito và ủy quyền JWT.
- Vẽ sơ đồ bằng biểu tượng AWS và draw.io rồi rà soát theo AWS Well-Architected, chú trọng bảo mật và vận hành.

**Tài liệu tham khảo:** [AWS architecture icons](https://aws.amazon.com/vi/architecture/icons/) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS CloudWatch Workshop](https://000008.awsstudygroup.com/) · [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="15/10/2026" >}}

- Soạn bài CloudWatch giải thích Logs, Metrics, Alarms và Dashboards, rồi mô tả kiến trúc giám sát, cảnh báo serverless.
- Rà soát sơ đồ cùng luồng dữ liệu, chuẩn bị bài và hình minh họa cho AWS Study Group.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [AWS Lambda Monitoring](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html) · [AWS Study Group VN](https://www.facebook.com/groups/awsstudygroupfcj)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="16/10/2026" >}}

- Đọc tiêu chí workshop, tìm đề tài thực tế đáp ứng tối thiểu ba dịch vụ AWS.
- Tìm hiểu template website FCAJ và cấu trúc tài liệu.
- Phác thảo ý tưởng, mục tiêu, kiến trúc và phạm vi rồi tổng kết tuần, lên kế hoạch học tiếp.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [FCAJ Regulations](https://hcm-rules.awsfcaj.com/) · [FCAJ Workshop Template](https://github.com/thienluhoan/fcj-workshop-template) · [Workshop Sample](https://workshop-sample.awsfcaj.com/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Hiểu rõ hơn CloudWatch Logs, Metrics, Alarms và Dashboards.
- Hiểu cách CloudWatch và SNS giám sát ứng dụng serverless và gửi cảnh báo tự động.
- Củng cố kiến thức AWS CLI, IAM role và quyền tối thiểu.
- Hiểu kiến trúc serverless cơ bản với API Gateway, Lambda, DynamoDB và Cognito.
- Vẽ sơ đồ bằng draw.io và bộ biểu tượng kiến trúc chính thức của AWS.
- Tìm hiểu AWS Well-Architected, nhất là bảo mật, vận hành và tối ưu chi phí.
- Hoàn thành bản thảo về CloudWatch và giám sát ứng dụng serverless.
- Rà soát yêu cầu FCAJ và tìm hướng đề xuất workshop cá nhân.

## Hình ảnh từ Nhật ký thực tập

{{< figure src="images/worklog/figure-2-08.webp" alt="Kiến trúc Serverless với AWS CloudWatch (sơ đồ dự kiến)" caption="Hình 2.8. Kiến trúc Serverless với AWS CloudWatch (sơ đồ dự kiến)" >}}

{{< figure src="images/worklog/figure-2-09.webp" alt="Nội dung bài Blog 01" caption="Hình 2.9. Nội dung bài Blog 01" >}}

{{< figure src="images/worklog/figure-2-10.webp" alt="Kho mã mẫu Workshop trên GitHub" caption="Hình 2.10. Kho mã mẫu Workshop trên GitHub" >}}
