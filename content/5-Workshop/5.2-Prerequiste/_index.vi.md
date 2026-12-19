---
title: "Chuẩn bị tài khoản và công cụ"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

## 1. Quyền và môi trường

- Có GitHub và Vercel, cho phép Vercel đọc **fork V2 của bạn**.
- Có AWS sandbox được phép triển khai SAM: CloudFormation, S3 staging, Cognito, API Gateway, Lambda, IAM execution role, DynamoDB và CloudWatch Logs. Nếu chưa rõ quyền hoặc ngân sách, nhờ quản trị viên xác nhận trước. Không dùng tài khoản production hoặc tạo access key dài hạn để thay phiên được cấp.
- Dùng terminal tương thích bash/zsh và trình duyệt hiện đại có WebGL2. Cài Git, curl, Node.js **24.x** (hoặc **22.18+** để chạy test có TypeScript stripping), **pnpm 10.26.0**, AWS CLI v2 và AWS SAM CLI. Lambda dùng Node.js 22, độc lập với phiên bản Node cài ở máy.

~~~bash
git --version
curl --version
node --version
pnpm --version
aws --version
sam --version
~~~

Nếu pnpm không phải 10.26.0, dùng Corepack của bộ Node đã cài hoặc cài đúng bản qua môi trường Node cá nhân: **npm install -g pnpm@10.26.0**. Sau đó chạy lại **pnpm --version**. Không chuyển sang npm để cài workspace; repo dùng pnpm lockfile.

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

**Kết quả:** Account khớp sandbox của nhóm; không bị ExpiredToken. Giữ terminal này để các lệnh phía sau dùng cùng region và phiên. Dùng dữ liệu giả trong game. Khi chụp, che email, ID tài khoản và thông tin đăng nhập.
