---
title: "Xử lý lỗi thường gặp"
weight: 13
chapter: false
pre: " <b> 5.13. </b> "
---

| Triệu chứng | Mở đâu và làm gì |
| --- | --- |
| Game lên Vercel nhưng không có nút cloud | Project V2 → Settings → Environment Variables, kiểm đủ ba biến Production, HTTPS và Root Directory apps/game. Redeploy; bản build cũ không đọc env mới. |
| Đăng nhập localhost không vào | Mở đúng **http://localhost:5174/** thay vì IP 127.0.0.1 hoặc cổng khác; chuỗi callback phải khớp từng ký tự. |
| Cognito báo redirect mismatch | User pools → App clients → Login pages, callback/logout phải cùng hostname và có dấu /. AWS SAM GameOrigin/AdditionalGameOrigin không có dấu / để template thêm đúng một lần. |
| 401 hoặc đăng nhập hết hạn | Đăng nhập lại. API Gateway → Authorization ở cả ba route: đúng issuer, app client và scope. Không gỡ quyền JWT. |
| Browser báo CORS | API Gateway → CORS; hostname được truy cập phải khớp origin. Dùng ổn định production HTTPS, không dùng preview URL ngẫu nhiên. |
| GET trả 404 hoặc TIẾP TỤC chưa bật sau đăng nhập | Kiểm đúng tài khoản và request **GET /v1/save**. **404** nghĩa là chưa có bản cloud cho tài khoản này. Trên máy đã chơi, sao lưu một checkpoint hợp lệ rồi thử lại bằng cùng tài khoản. Nếu **200** nhưng TIẾP TỤC chưa bật, kiểm phiên bản và thử **Lưu đám mây → Chơi tiếp từ đám mây** để xem thông báo cụ thể. |
| PUT 400/413 | Checkpoint không đúng bản game hoặc vượt 50 KiB. Lưu tiến trình mới trên bản tương thích; không xóa save local để chữa lỗi. |
| PUT/DELETE 409 | Máy khác vừa thay revision. Đọc lại và quyết định có thay bản mới không. |
| CloudFormation rollback | Singapore → CloudFormation → Events: đọc sự kiện resource fail đầu tiên, kiểm quyền, domain prefix và giới hạn sandbox. |
| Không có stream log | Thực hiện thao tác game trước, đợi vài phút rồi xem Logs. Không ghi token/bản lưu để “debug”. |
