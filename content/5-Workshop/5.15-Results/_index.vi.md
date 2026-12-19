---
title: "Kết quả và minh chứng"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Đã xác minh ngày 19/12/2026

[Game demo trên Vercel](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn Cloud Save trên nhánh main](https://github.com/teehihi/scam-maze-v2/commit/3bd4879712bc7d0f86395974395b825cced296ee) · [Thay đổi bố cục menu](https://github.com/teehihi/scam-maze-v2/commit/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [Kết quả CLI đã lọc](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Hạng mục | Kết quả |
| --- | --- |
| Hạ tầng | Stack **scammaze-fcaj-cloud-save** hoàn thành tại Singapore; Cognito có code grant và scope riêng; API có ba route JWT; DynamoDB hoạt động và CloudWatch giữ log 7 ngày. Tệp CLI riêng ghi nội dung kiểm mà không để lộ tài khoản hay thông tin người chơi. |
| API không có token | GET /v1/save trả **401**. |
| Kiểm thử trò chơi thực tế tại local | Trên localhost:5175, tài khoản kiểm thử đăng nhập, sao lưu và dùng Cloud continue thành công; Alex quay về phòng, đúng nhiệm vụ luận văn. Đây là kiểm thử qua AWS thật nhưng **chưa phải bằng chứng hai thiết bị** hoặc bằng chứng quay lại trên tên miền công khai mới. |
| Kiểm thử mã | Bộ mock API 6/6, typecheck và SAM lint đã qua. Mock A/B và revision 409 được báo là **kiểm thử mô phỏng**, không thay kết quả trình duyệt thực. |
| Môi trường demo | Vercel Production ở trạng thái **Ready**, gắn domain demo và chạy đúng commit **b7c10c6** (bố cục Lưu đám mây góc dưới bên phải). AWS xử lý riêng Cloud Save. Không tuyên bố S3/CloudFront phục vụ game, không có số liệu chi phí thực hay phục hồi đa vùng trong lab. |

## Việc còn cần thu minh chứng

- Ảnh Console từng bước (01–14) theo tên file trên từng mục; kết quả CLI ở trên **không** được ghi nhãn ảnh Console.
- Ảnh A1 sao lưu, A2 vào đúng checkpoint ở một browser profile sạch/thiết bị khác, B không có slot A; chụp sau khi kiểm trên cùng URL ổn định. Tài khoản, token và dữ liệu save phải che. Chưa đánh dấu có ảnh 15–19.
- Bản vẽ draw.io XML do nhóm tự làm là sản phẩm riêng; không dùng hình blog Product Catalog để thay sơ đồ SCAMMAZE. Dọn bản demo sau khi chấm, không xóa stack đang được dùng chỉ để chụp ảnh.

[Quay lại bước kiểm thử](../5.12-testing/) · [Hướng dẫn kiểm chi phí](../5.11-monitoring-and-cost/).
