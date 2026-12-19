---
title: "Chuẩn bị tài khoản và công cụ"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

## 1. Quyền và môi trường

- Có tài khoản GitHub và Vercel. Cấp cho Vercel quyền đọc bản fork **scam-maze-v2** của bạn.
- Có AWS sandbox được phép triển khai SAM: CloudFormation, S3 staging, Cognito, API Gateway, Lambda, IAM execution role, DynamoDB và CloudWatch Logs. Nếu chưa rõ quyền hoặc ngân sách, nhờ quản trị viên xác nhận trước. Không dùng tài khoản production hoặc tạo khóa truy cập dài hạn thay cho phiên được cấp.
- Dùng terminal tương thích bash/zsh và trình duyệt hiện đại có WebGL2. Cài Git, curl, Node.js **24.x** (hoặc **22.18+** để Node chạy được tệp kiểm thử có TypeScript), **pnpm 10.26.0**, AWS CLI v2 và AWS SAM CLI. Lambda dùng Node.js 22, độc lập với phiên bản Node cài ở máy.

~~~bash
git --version
curl --version
node --version
pnpm --version
aws --version
sam --version
~~~

Nếu phiên bản pnpm khác 10.26.0, dùng Corepack đi kèm Node hoặc chạy **npm install -g pnpm@10.26.0**. Kiểm tra lại bằng **pnpm --version**. Vẫn dùng pnpm để cài các gói của dự án.

## 2. Chọn đúng sandbox

1. [AWS Console](https://console.aws.amazon.com/) → menu tài khoản góc phải, xác nhận sandbox được cấp → bộ chọn region → **Asia Pacific (Singapore)**.
2. Trong terminal, dùng phiên thông tin xác thực đã được chương trình cấp. Nếu dùng profile đã cấu hình, chạy **export AWS_PROFILE=ten-profile-cua-ban** trước; chỉ dùng **aws sso login --profile ten-profile-cua-ban** nếu profile đó thực sự là IAM Identity Center. Nếu đã có thông tin xác thực tạm thời trên shell thì không đặt thêm profile.
3. Kiểm đúng tài khoản trong terminal trước khi chuyển sang [chuẩn bị mã nguồn](../5.3-understanding-scammaze/). Không ghi giá trị trả về vào hồ sơ công khai.

~~~bash
export AWS_REGION=ap-southeast-1
export AWS_DEFAULT_REGION="$AWS_REGION"
export AWS_PAGER=''
aws sts get-caller-identity --query Account --output text
~~~

**Kiểm tra:** Mã tài khoản phải khớp với sandbox được cấp và lệnh không báo **ExpiredToken**. Dùng tiếp cửa sổ terminal này để giữ nguyên vùng AWS và phiên đăng nhập. Dùng dữ liệu giả trong game. Khi chụp, che email, ID tài khoản và thông tin đăng nhập.
