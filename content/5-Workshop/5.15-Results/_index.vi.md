---
title: "Kết quả và minh chứng"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Kết quả kiểm tra ngày 19/12/2026

[Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn bản Production (8ec0b60)](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · {{< evidence-link file="scammaze-cloud-save-cli.txt" label="Kết quả CLI đã loại thông tin nhạy cảm" >}}.

| Hạng mục | Quan sát |
| --- | --- |
| CloudFormation / AWS | Stack `scammaze-fcaj-cloud-save` tại Singapore: UPDATE_COMPLETE. Lambda nodejs22.x, x86_64, index.handler, 256 MB, 10 giây; DynamoDB ACTIVE/on-demand; log giữ 7 ngày. |
| JWT và CORS | Cả ba route yêu cầu JWT và scope. GET thiếu token hoặc dùng token sai đều trả **401**. Cả ba phép thử OPTIONS trả **204**, nhưng chỉ hai origin đã khai báo có header `Access-Control-Allow-Origin` tương ứng. |
| Cognito | Đã mở được trang **Sign up** và màn hình nhập mã xác minh. Ảnh chỉ cho thấy giao diện, không xác nhận mã đã được gửi qua email. |
| Kiểm thử mã | Đã qua sáu ca kiểm tra API dùng kho dữ liệu mô phỏng, kiểm tra kiểu dữ liệu và SAM lint. Ca B dùng `revision` của A và ca hai lượt ghi xung đột **409** không chạy trên AWS. |
| Frontend | Vercel Production hiện chạy commit **8ec0b60**. Lần kiểm tra menu đầu tiên dùng commit **2e7c2fb**. Bản sửa nút **TIẾP TỤC** đã qua 20 ca kiểm tra liên quan và bước kiểm tra kiểu dữ liệu: đọc bản đám mây sau khi đăng nhập, ưu tiên bản trên trình duyệt và không ghi đè chỉ vì đăng nhập. Ảnh nghiệm thu cho thấy riêng trạng thái nút, cảnh khôi phục và thông báo khi tài khoản chưa có bản lưu. |

## Số liệu CloudWatch của bài lab

Khoảng quan sát: **19/12/2026, 16:30–18:30 ICT** (09:30–11:30 UTC). Trên đúng Lambda của stack demo, CloudWatch ghi nhận **8 lượt gọi**, **0 lỗi thực thi Lambda** và **thời lượng tối đa 412,98 ms**. Các số liệu chỉ phản ánh lần kiểm tra này. Lambda không báo lỗi thực thi không có nghĩa mọi phản hồi HTTP đều thành công. API Gateway ghi nhận **33 yêu cầu, 8 phản hồi 4xx và 0 phản hồi 5xx** trong cùng khoảng thời gian. {{< evidence-link file="scammaze-monitoring-2026-12-19.json" label="Số liệu AWS CLI" >}}. Nhóm nhật ký được giữ **7 ngày**. Không tìm thấy CloudWatch Alarm mang tiền tố của stack demo. Cảnh báo lỗi API ở mục Giám sát là phương án bổ sung, chưa được triển khai và kiểm thử trên bản demo.

## Ca 1: Khôi phục tại phòng Alex

Nhóm mở cùng địa chỉ demo bằng hồ sơ trình duyệt khác. Nút **TIẾP TỤC** ban đầu chưa bấm được. Sau khi dùng lại phiên Cognito của tài khoản A, mục **Chơi tiếp từ đám mây** hiện bản lưu lúc **16:57:30 ngày 19/12/2026 (giờ Việt Nam)**. Xác nhận xong, Alex trở về phòng, quay mặt về bàn, với **2.500.000 ₫** và tiến độ luận văn **60%**. Mục tiêu là **TYPE TWO SENTENCES OF YOUR THESIS**; đồng hồ trong game tiếp tục từ khoảng **17:00**. Nhóm không thử nhập lại mật khẩu hoặc chuyển sang thiết bị vật lý khác trong ca này.

## Ca 2: Ảnh kiểm thử tại GoGi

Ảnh A1 cho thấy hộp xác nhận **Lưu ngay**. Ảnh A2 cho thấy nút **Continue** đã dùng được và cảnh game sau khi quay lại GoGi. Ở hồ sơ B, game báo chưa có bản lưu đám mây và nút **Continue** chưa bấm được. Đây là ảnh kiểm thử qua các hồ sơ trình duyệt, không phải bằng chứng thử trên hai thiết bị vật lý.

- [Ảnh triển khai stack](../5.6-aws-preparation/) và [cấu hình Vercel](../5.7-s3-cloudfront/).
- [API Gateway và Lambda](../5.8-api-gateway-lambda/), [Cognito và DynamoDB](../5.9-dynamodb-cognito/), [CloudWatch và AWS Budget](../5.11-monitoring-and-cost/).
- [Ảnh sao lưu, khôi phục và tài khoản B](../5.12-testing/).
