---
title: "Cognito và DynamoDB"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

1. Console → **Amazon Cognito** → **User pools** → chọn pool có ID trùng output **CognitoPool**. Ở menu bên trái, mở **App clients** dưới **Applications** → chọn client trùng **CognitoClientId** → **Login pages**. Kiểm phần callback, sign-out, OAuth grants và custom scopes; tên menu có thể khác ở giao diện hiện tại, hãy đi từ client có ID khớp chứ không tạo app client mới.
2. Với demo thực tế, hai callback và hai trang logout đều có dấu / cuối: **http://localhost:5175/** và **https://scammaze-fcaj-demo.vercel.app/**. Với sandbox riêng thay bằng hostname đã đăng ký. Grant: **Authorization code grant**, không dùng implicit; custom scope **scammaze-save/progress**; client công khai **không secret**. Domain phải trùng output **CognitoDomain**. Client game tự tạo PKCE S256 và state khi bấm đăng nhập. Không điền client secret vào trình duyệt.
3. Quay lại pool → **Users** → **Create user**. Nhập địa chỉ email **demo** đã được phép dùng, không lấy email cá nhân/người ngoài. Ở **Invitation message** chọn **Don't send an invitation** nếu bạn trực tiếp vận hành cả hai profile. Dưới phần mật khẩu chọn **Create a password** và nhập mật khẩu tạm riêng (ít nhất 12 ký tự; đủ chữ thường, hoa, số, ký hiệu). Tick đánh dấu email verified **chỉ khi bạn được quyền/đã kiểm soát địa chỉ đó**. Bấm **Create user**.
4. Lặp lại tạo **B** bằng định danh demo khác. Không dùng tài khoản A cho kiểm tra cách ly. Lần đăng nhập đầu có thể yêu cầu thay mật khẩu tạm trước khi thấy menu; không chụp bước nhập mật khẩu. Không bật self-signup để làm bài lab.

**Kết quả:** một public app client, callback đúng dấu /, scope đúng và hai user thử riêng.

**Ảnh 04 · 04-cognito-login-settings.png:** OAuth grant + scope + callback, không có token hoặc password. **Chờ ảnh.**

**Ảnh 05 · 05-cognito-test-users.png:** hai hàng trạng thái, che email/username thật. **Chờ ảnh.**

[AWS Cognito: tạo user bằng quyền quản trị](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) · [Cấu hình app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

## Xác minh DynamoDB

**DynamoDB → Tables → [SaveTable] → Overview**: trạng thái **Active**, partition key **sub** loại String; billing mode **On-demand**. **Explore table items** chỉ để đọc số dòng ở sandbox sau khi upload; không bấm **Create item** vì mục tiêu là bản ghi đến từ game. Không chụp body của slot, sub hoặc nhật ký luận văn. Mỗi tài khoản chỉ có một slot; xóa trên cloud không xóa local.

**Ảnh 10 · 10-dynamodb-table.png:** Overview với key, mode, status; không cần ảnh dữ liệu item. **Chờ ảnh.**
