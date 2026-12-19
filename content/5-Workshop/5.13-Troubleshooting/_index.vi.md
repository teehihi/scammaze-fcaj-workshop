---
title: "Xử lý lỗi thường gặp"
weight: 13
chapter: false
pre: " <b> 5.13. </b> "
---

| Triệu chứng | Cách kiểm tra |
| --- | --- |
| Không thấy nút đăng nhập để lưu trên Vercel | Project V2 → Settings → Environment Variables, kiểm tra ba biến trong **Production**, địa chỉ HTTPS và **Root Directory: apps/game**. Triển khai lại để bản game đọc được biến mới. |
| Đăng nhập localhost không vào | Mở đúng **http://localhost:5174/** thay vì IP 127.0.0.1 hoặc cổng khác; chuỗi callback phải khớp từng ký tự. |
| Cognito báo redirect mismatch | User pools → App clients → Login pages, callback/logout phải cùng hostname và có dấu /. AWS SAM GameOrigin/AdditionalGameOrigin không có dấu / để template thêm đúng một lần. |
| 401 hoặc đăng nhập hết hạn | Đăng nhập lại. API Gateway → Authorization ở cả ba route: đúng issuer, app client và scope. Không gỡ quyền JWT. |
| Trình duyệt báo lỗi CORS | API Gateway → CORS; địa chỉ đang mở phải khớp một origin đã khai báo, gồm cả giao thức và cổng nếu có. Dùng địa chỉ HTTPS của bản Production, không dùng URL Preview. |
| GET trả 404 hoặc TIẾP TỤC chưa bật sau đăng nhập | Kiểm đúng tài khoản và request **GET /v1/save**. **404** nghĩa là chưa có bản cloud cho tài khoản này. Trên máy đã chơi, sao lưu một checkpoint hợp lệ rồi thử lại bằng cùng tài khoản. Nếu **200** nhưng TIẾP TỤC chưa bật, kiểm phiên bản và thử **Lưu đám mây → Chơi tiếp từ đám mây** để xem thông báo cụ thể. |
| PUT 400/413 | Checkpoint không đúng bản game hoặc vượt 50 KiB. Lưu tiến trình mới trên bản tương thích; không xóa save local để chữa lỗi. |
| PUT/DELETE 409 | Máy khác vừa thay revision. Đọc lại và quyết định có thay bản mới không. |
| CloudFormation quay lui | Singapore → CloudFormation → Events: tìm tài nguyên lỗi đầu tiên và kiểm tra quyền, tiền tố Cognito và giới hạn sandbox. |
| Không thấy luồng nhật ký | Thực hiện thao tác game trước, đợi vài phút rồi kiểm tra lại CloudWatch Logs. Không ghi token hoặc nội dung bản lưu để gỡ lỗi. |
