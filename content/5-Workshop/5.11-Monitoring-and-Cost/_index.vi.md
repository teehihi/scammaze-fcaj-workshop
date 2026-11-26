---
title: "Giám sát và chi phí"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


## Kế hoạch CloudWatch

Ghi request ID, route, nhóm trạng thái và thời gian. Dùng lỗi 4xx/5xx và độ trễ API, lỗi và throttle Lambda, cùng throttle hoặc điều kiện ghi thất bại của DynamoDB để phân biệt lỗi danh tính, ứng dụng và dữ liệu. Trong demo, tạo lỗi kiểm tra hợp lệ có kiểm soát để xem metric và log đã lọc. Đặt cảnh báo lỗi máy chủ kéo dài và ghi lại thử nghiệm thông báo. Khởi đầu với 7–14 ngày giữ log rồi điều chỉnh theo minh chứng.

## Kế hoạch FinOps

Đường cơ sở tại Singapore ước tính **$28.68** trong ba tháng, gồm $7.50 dự phòng. Dự toán lại theo số request và dung lượng thật, tách rõ khoản $8.73 cho log và metric. Tính riêng lưu lượng CDN và API. Giữ tương tác tại máy, cache tệp bất biến và gom lô sự kiện tự chọn. Đặt cảnh báo chi phí thực tế và dự báo bằng AWS Budgets, xác nhận đã nhận thông báo. Theo dõi chi tiêu và tín dụng riêng vì cảnh báo có thể đến sau khi đã phát sinh chi phí.

- Giả định và chi phí từng dịch vụ. [Đường cơ sở FinOps SCAMMAZE](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/finops/COST_ESTIMATION.md)
- Tài liệu vận hành. [CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) và [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [EVIDENCE REQUIRED: Liên kết Calculator, cấu hình và thử cảnh báo, đối chiếu hóa đơn đã ẩn thông tin]
