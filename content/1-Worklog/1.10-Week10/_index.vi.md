---
title: "Nhật ký tuần 10"
weight: 10
chapter: false
pre: " <b> 1.10. </b> "
---

**Khoảng thời gian:** 30/11–04/12/2026

## Mục tiêu

- Nối các khu vực mới của Sài Gòn với luồng chơi Chương 1, thay vì chỉ là những cảnh riêng lẻ.
- Cụ thể hóa phần trao đổi dữ liệu giữa game và backend để phần AWS của Workshop có yêu cầu, cách kiểm thử và dự toán rõ ràng.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="30/11/2026" topic="Nối khu vực mới vào Chương 1" >}}

Mở rộng bản đồ Sài Gòn, nối thêm các khu vực có thể đi tới và chỉnh ánh sáng ở không gian công cộng. Rà lại nhiệm vụ di chuyển, hội thoại và tương tác ở trạm xăng Pechonimex để chuẩn bị chơi thử. Với Workshop, xem lại luồng serverless dự kiến và những điểm cần kiểm về vận hành và chi phí.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="01/12/2026" topic="Rà bản đồ, vật liệu và ánh sáng" >}}

Kiểm tra các đoạn nối đường, giao thông, bề mặt đường và ánh sáng trong các khu vực mới. Rà hiệu năng hiển thị để xác định cảnh nào cần giảm tải. Sau đó, chỉnh bản nháp luồng dữ liệu AWS theo những thao tác mà người chơi thực sự cần dùng.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="02/12/2026" topic="Làm rõ yêu cầu của API" >}}

Tiếp tục chỉnh chi tiết môi trường và tương tác với phương tiện. Với backend, ghi rõ dữ liệu cần lưu, yêu cầu nào phải được kiểm tra và quyền nào cần cấp để thao tác với tiến trình. Bảng xếp hạng có được cân nhắc trong lúc thiết kế, nhưng chưa phải chức năng đã triển khai.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="03/12/2026" topic="Chơi thử và rà các tình huống lỗi" >}}

Chạy thử Chương 1, tập trung vào những chỗ dễ lạc đường hoặc khó nhận ra cách tương tác. Đồng thời chuẩn bị các tình huống cần kiểm thử trên AWS: yêu cầu gửi lên không hợp lệ, thao tác lỗi và cách dùng log để tìm nguyên nhân.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="04/12/2026" topic="Tổng hợp nội dung Workshop" >}}

Rà tiến độ ba nhiệm vụ đầu của Chương 1 và tổng hợp những phần đã kết nối với môi trường, hội thoại, thiết bị và hoạt động ngoài đường. Cập nhật tài liệu kỹ thuật, phương án kiến trúc AWS, dự toán và danh sách ca kiểm thử để chuẩn bị cho giai đoạn triển khai.

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

Bản đồ có thêm các khu dân cư, công viên, cửa hàng, trạm xăng và showroom. Rà lại đường đi và các thao tác liên quan đến ba nhiệm vụ, đồng thời chỉnh vật liệu, ánh sáng và cây xanh ở các cảnh mới. Phần AWS trong giai đoạn này dừng ở **thiết kế và chuẩn bị triển khai**: xác định cấu trúc API, cách lưu dữ liệu, phân quyền với IAM và theo dõi bằng CloudWatch. Kết quả triển khai được ghi riêng trong [Workshop](../../5-workshop/5.15-results/).

**Tài liệu tham khảo:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) · [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) · [AWS Pricing Calculator](https://calculator.aws/)
