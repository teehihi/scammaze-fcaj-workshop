---
title: "Nhật ký tuần 2"
weight: 2
chapter: false
pre: " <b> 1.2. </b> "
---

**Khoảng thời gian:** 05–11/10/2026

## Mục tiêu

- Hiểu AWS Free Plan, cách dùng credit và quản lý chi phí cơ bản.
- Tìm hiểu AWS Identity and Access Management (IAM) và kiểm soát truy cập.
- Hiểu nền tảng mạng AWS gồm VPC, subnet, bảng định tuyến, Internet Gateway và security group.
- Nắm khái niệm và cách vận hành Amazon EC2.
- Tìm hiểu lưu trữ đối tượng với Amazon S3.
- Hiểu cơ sở dữ liệu quan hệ cơ bản với Amazon RDS.
- Thực hành quản lý và dọn tài nguyên để tránh tiêu tốn credit không cần thiết.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="05/10/2026" >}}

- Ôn AWS Free Plan và cách theo dõi mức sử dụng tài nguyên và credit.
- Tìm hiểu tài nguyên nào dễ tiêu tốn credit, cách dọn tài nguyên và cách đặt cảnh báo ngân sách bằng AWS Budgets.
- Rà soát tài khoản để tìm tài nguyên đang chạy mà không còn cần.

**Tài liệu tham khảo:** [AWS Study Group - AWS Credit & Cost Management](https://000001.awsstudygroup.com/) · [AWS Budgets](https://000007.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="06/10/2026" >}}

- Học IAM user, group, role và policy.
- Tìm hiểu quyền tối thiểu, thực hành tạo và quản lý tài nguyên IAM, rồi đọc các thực hành bảo mật IAM cho tài khoản AWS.

**Tài liệu tham khảo:** [AWS IAM](https://000002.awsstudygroup.com/) · [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="07/10/2026" >}}

- Học Amazon VPC, subnet, bảng định tuyến, Internet Gateway và mục đích của security group.
- Tìm hiểu cách tài nguyên giao tiếp trong VPC, thực hành tạo và khảo sát một môi trường mạng cơ bản.

**Tài liệu tham khảo:** [AWS VPC](https://000003.awsstudygroup.com/) · [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="08/10/2026" >}}

- Tìm hiểu EC2 instance, AMI, loại máy, key pair và security group.
- Khởi tạo máy EC2 cơ bản, thực hành kết nối và quản lý, rồi học cách dừng và hủy máy sau bài lab.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [AWS EC2](https://000004.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="09/10/2026" >}}

- Học S3 bucket, object và khái niệm lưu trữ.
- Tạo bucket và tải đối tượng lên.
- Tìm hiểu dịch vụ cơ sở dữ liệu quan hệ Amazon RDS và cách cấu hình mạng, quyền truy cập bằng VPC và security group.
- Ôn nội dung tuần và kiểm tra tài nguyên không cần thiết đã được dừng hoặc gỡ.

**Tài liệu tham khảo:** [The First Cloud Journey](https://cloudjourney.awsstudygroup.com/) · [AWS S3](https://000057.awsstudygroup.com/) · [AWS RDS](https://000005.awsstudygroup.com/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Hiểu nguyên lý AWS Free Plan, credit và quản lý chi phí.
- Hiểu AWS Budgets và tầm quan trọng của theo dõi tài nguyên.
- Nhận diện tài nguyên dễ tiêu tốn credit và học cách dọn tài nguyên cơ bản.
- Nắm khái niệm IAM.
- Hiểu vai trò của user, group, role và policy khi kiểm soát truy cập AWS.
- Nắm nền tảng Amazon VPC và mạng AWS.
- Hiểu VPC, subnet, route table, Internet Gateway và security group.
- Có kinh nghiệm khởi tạo và quản lý một EC2 instance cơ bản.
- Hiểu bucket, object và lưu trữ cơ bản trên S3.
- Có hiểu biết ban đầu về RDS và cơ sở dữ liệu quan hệ được quản lý.
- Thực hành quản lý, dọn tài nguyên sau các bài lab.
- Củng cố nền tảng để khám phá dịch vụ và triển khai ứng dụng ở các tuần sau.

## Hình ảnh từ Nhật ký thực tập

Một số ảnh đã được che mã tài khoản và định danh tài nguyên.

{{< figure src="images/worklog/figure-2-07.webp" alt="Tìm hiểu Billing and Cost Management và AWS Budgets." caption="Hình 2.7. Tìm hiểu Billing and Cost Management và AWS Budgets." >}}
