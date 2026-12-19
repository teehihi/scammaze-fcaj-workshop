---
title: "Nhật ký tuần 10"
weight: 10
chapter: false
pre: " <b> 1.10. </b> "
---

**Khoảng thời gian:** 30/11–06/12/2026

## Mục tiêu

Em muốn các khu vực mới của Sài Gòn nối được với luồng chơi Chương 1, thay vì chỉ là những cảnh riêng lẻ. Cùng lúc, em cụ thể hóa phần trao đổi dữ liệu giữa game và backend để phần AWS của Workshop có yêu cầu, cách kiểm thử và dự toán rõ ràng.

## Nhật ký theo ngày

<div class="worklog-day">

### 30/11/2026 · Nối khu vực mới vào Chương 1

Em mở rộng bản đồ Sài Gòn, nối thêm các khu vực có thể đi tới và chỉnh ánh sáng ở không gian công cộng. Em rà lại nhiệm vụ di chuyển, hội thoại và tương tác ở trạm xăng Pechonimex để chuẩn bị chơi thử. Với Workshop, em xem lại luồng serverless dự kiến và những điểm cần kiểm về vận hành và chi phí.

</div>

<div class="worklog-day">

### 01/12/2026 · Rà bản đồ, vật liệu và ánh sáng

Em kiểm tra các đoạn nối đường, giao thông, bề mặt đường và ánh sáng trong các khu vực mới. Em cũng xem lại khả năng hiển thị của cảnh để biết chỗ nào cần giảm tải. Sau đó, em chỉnh bản nháp luồng dữ liệu AWS theo những thao tác mà người chơi thực sự cần dùng.

</div>

<div class="worklog-day">

### 02/12/2026 · Làm rõ yêu cầu của API

Em tiếp tục chỉnh chi tiết môi trường và tương tác với phương tiện. Với backend, em ghi rõ dữ liệu cần lưu, yêu cầu nào phải được kiểm tra và quyền nào cần cấp để thao tác với tiến trình. Bảng xếp hạng có được cân nhắc trong lúc thiết kế, nhưng chưa phải chức năng đã triển khai.

</div>

<div class="worklog-day">

### 03/12/2026 · Chơi thử và rà các tình huống lỗi

Em chạy thử Chương 1, tập trung vào những chỗ dễ lạc đường hoặc khó nhận ra cách tương tác. Em song song chuẩn bị các tình huống cần kiểm cho phần AWS: yêu cầu gửi lên không hợp lệ, thao tác lỗi và cách dùng log để tìm nguyên nhân.

</div>

<div class="worklog-day">

### 04/12/2026 · Tổng hợp nội dung Workshop

Em rà tiến độ ba nhiệm vụ đầu của Chương 1 và tổng hợp những phần đã nối được với môi trường, hội thoại, thiết bị và hoạt động ngoài đường. Em cập nhật tài liệu kỹ thuật, phương án kiến trúc AWS, dự toán và danh sách ca kiểm thử để chuẩn bị cho giai đoạn triển khai.

</div>

## Kết quả cuối tuần

Bản đồ có thêm các khu dân cư, công viên, cửa hàng, trạm xăng và showroom. Em đã rà lại đường đi và các thao tác liên quan đến ba nhiệm vụ, đồng thời chỉnh vật liệu, ánh sáng và cây xanh ở các cảnh mới. Phần AWS trong giai đoạn này dừng ở **thiết kế và chuẩn bị triển khai**: xác định cấu trúc API, cách lưu dữ liệu, phân quyền với IAM và theo dõi bằng CloudWatch. Kết quả triển khai được ghi riêng trong [Workshop](../../5-workshop/5.15-results/).

**Tài liệu tham khảo:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) · [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) · [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) · [AWS Pricing Calculator](https://calculator.aws/)
