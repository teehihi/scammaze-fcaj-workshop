---
title: "Chuẩn bị tài khoản và công cụ"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

1. Đăng nhập [AWS Management Console](https://console.aws.amazon.com/) bằng phiên FCAJ sandbox đã được cấp. Nhìn menu tài khoản góc trên bên phải, xác nhận đây là **đúng sandbox**, không phải tài khoản production/cá nhân. Nếu không có quyền tạo IAM role hoặc không chắc về chi phí, dừng và hỏi quản trị viên.
2. Bấm bộ chọn region ở thanh trên → **Asia Pacific (Singapore)**. Ở các màn chọn Region sau đó kiểm lại mã **ap-southeast-1**. Vercel không cần đặt cùng region.
3. Mở Terminal ở máy làm lab (không paste credential vào bài). Kiểm tra công cụ và trạng thái phiên:

~~~bash
aws --version
sam --version
node --version    # Node 24 được dùng cho các test
pnpm --version
aws sts get-caller-identity --query Arn --output text
~~~

**Kết quả:** đủ AWS CLI, SAM CLI, Git, Node/pnpm; STS trả đúng phiên sandbox. Nếu hiện ExpiredToken/InvalidClientTokenId, đăng nhập lại qua phương thức đơn vị đã cấp, không tạo access key dài hạn chỉ để chữa lỗi.

**Ảnh 01 · 01-aws-region.png:** bộ chọn Singapore, che phần tài khoản. **Chờ ảnh.**
