---
title: "Giám sát và chi phí"
weight: 11
chapter: false
pre: " <b> 5.11. </b> "
---

**CloudWatch → Logs → Log groups** (thu gọn menu có thể hiện **Log groups** trực tiếp) → **/aws/lambda/scammaze-fcaj-cloud-save-save**. Kiểm retention **7 days**. Sau thao tác game, mở log stream mới theo thời gian, xem START/END/REPORT; không cần log nội dung save. Trong **Lambda → Monitor**, xem Invocations/Errors/Duration khi có dữ liệu. Có thể chờ vài phút cho CloudWatch cập nhật. **Lambda Errors = 0 không có nghĩa không có HTTP 4xx**; dùng API Gateway metrics hoặc chỉ cột Method/Status của Network khi cần.

**Ảnh 11 · 11-cloudwatch-log-group.png:** log group và retention; nếu chưa có invocation ghi rõ chưa có log stream. **Chờ ảnh.**


## Ước tính và đặt cảnh báo

1. Tạo dự toán ở [AWS Pricing Calculator](https://calculator.aws/) với region **Asia Pacific (Singapore)** cho dịch vụ vùng. Ví dụ **20 tài khoản demo**, **1.000 GET + 1.000 PUT/tháng**, **~0,2 s/lần**, **256 MB** là kịch bản ước lượng, không phải hóa đơn. Nhập **2.000 API requests**, **2.000 Lambda requests** và **100 GB-s** (0,25 GB × 0,2 s × 2.000); DynamoDB mạnh nhất với item ~51 KiB kể cả metadata: khoảng **13.000 strong RRUs + 51.000 WRUs** cho các lần đọc/ghi đã nêu, chưa tính retry, GET kiểm trước ghi hoặc DELETE; nếu GET 1.000 chỉ là lượt chơi tiếp, cộng thêm GET preflight nghiệp vụ của mỗi lần sao lưu. Ước lượng thêm CloudWatch ingest/7-day storage, Cognito MAU, S3 gói SAM, băng thông ngoài AWS/Vercel. Không áp giá hay free-tier của region khác và không coi credit là tiền đã chi.
2. Console → **Billing and Cost Management → Budgets → Create budget** → **Use a template (simplified) → Monthly cost budget** → điền tên riêng, **Budgeted amount** do quản trị viên đồng ý, email cảnh báo thuộc sandbox → **Create budget**. Budget là cảnh báo, **không tự chặn** tài nguyên phát sinh chi phí. Nếu bạn không có quyền Billing, ghi rõ và nhờ quản trị viên theo dõi; không đoán hóa đơn.
