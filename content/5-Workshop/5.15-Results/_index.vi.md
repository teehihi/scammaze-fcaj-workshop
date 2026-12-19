---
title: "Kết quả và minh chứng"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Đã xác minh ngày 19/12/2026

[Game demo trên Vercel](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn Cloud Save trên nhánh main](https://github.com/teehihi/scam-maze-v2/commit/3bd4879712bc7d0f86395974395b825cced296ee) · [Mã cấu hình SAM hiện tại](https://github.com/teehihi/scam-maze-v2/blob/22aa9c4704e0f10342625c026e5370388b1cf7f0/infrastructure/fcaj-cloud-save/template.json) · [Thay đổi bố cục menu](https://github.com/teehihi/scam-maze-v2/commit/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [Kết quả CLI đã lọc](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Hạng mục | Kết quả |
| --- | --- |
| Hạ tầng | Stack **scammaze-fcaj-cloud-save** hoàn thành tại Singapore; Cognito có code grant và scope riêng; API có ba route JWT; DynamoDB hoạt động và CloudWatch giữ log 7 ngày. Tệp CLI riêng ghi nội dung kiểm mà không để lộ tài khoản hay thông tin người chơi. |
| API không có token | GET /v1/save trả **401**. |
| Tự đăng ký bản demo | Đã mở được trang đăng nhập và biểu mẫu **Sign up**. Cognito được cấu hình xác minh email; chưa kiểm thử gửi và nhận mã. |
| Kiểm thử trò chơi thực tế tại local | Trong bản chạy local, tài khoản kiểm thử đăng nhập, sao lưu và dùng Cloud continue thành công; Alex quay về phòng, đúng nhiệm vụ luận văn. Đây là kiểm thử qua AWS thật nhưng **chưa phải bằng chứng hai thiết bị** hoặc bằng chứng quay lại trên tên miền công khai mới. |
| Kiểm thử mã | Bộ mock API 6/6, typecheck và SAM lint đã qua. Mock A/B và revision 409 được báo là **kiểm thử mô phỏng**, không thay kết quả trình duyệt thực. |
| Môi trường demo | Bản Vercel Production được đối chiếu ở commit **b7c10c6**, trạng thái **Ready** trên domain demo, với nút Lưu đám mây ở góc dưới bên phải. AWS xử lý riêng Cloud Save. Không tuyên bố S3/CloudFront phục vụ game, không có số liệu chi phí thực hay phục hồi đa vùng trong lab. |

## Phần chưa có minh chứng

Chưa có bộ ảnh AWS Console và lượt ghi hình đầy đủ trên domain công khai: A sao lưu, mở lại cùng checkpoint trên thiết bị hoặc profile sạch thứ hai, rồi xác nhận B không thấy bản của A. Bản vẽ draw.io của nhóm nộp riêng; sơ đồ Product Catalog trong Blog 3 không phải sơ đồ SCAMMAZE.

[Quay lại bước kiểm thử](../5.12-testing/) · [Hướng dẫn kiểm chi phí](../5.11-monitoring-and-cost/).
