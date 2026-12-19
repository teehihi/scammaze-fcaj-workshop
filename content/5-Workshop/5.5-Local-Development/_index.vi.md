---
title: "Chạy game trên máy"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

1. Tại repo, cài workspace dependencies. Tạo **apps/game/.env.local** (chỉ máy lab; không push). Điền đúng ba output như bảng ở bước 07. Không đặt port khác nếu Cognito/CORS chỉ có localhost:5175.
2. Chạy Vite với cổng đúng và không tự nhảy cổng. Mở **http://localhost:5175/**. Nếu bị chiếm cổng, giải phóng cổng hoặc đổi allowlist cả hai phía trước khi chạy, không sửa một nửa.

~~~bash
pnpm install --frozen-lockfile
pnpm --filter @scammaze/game exec vite --port 5175 --strictPort
~~~

**Kết quả:** game mở và có nút **Đăng nhập để lưu đám mây** khi ba cấu hình đều hợp lệ. Nếu chưa deploy AWS hoặc bỏ ba biến, nút không có là **đúng thiết kế**, game khách vẫn chơi được. Localhost không truy cập từ điện thoại khác; dùng HTTPS Vercel cho test hai thiết bị.
