---
title: "Cognito và DynamoDB"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

1. Console → **Amazon Cognito** → **User pools** → chọn pool có ID trùng output **CognitoPool**. Ở menu bên trái, mở **App clients** dưới **Applications** → chọn client trùng **CognitoClientId** → **Login pages**. Kiểm phần callback, sign-out, OAuth grants và custom scopes; tên menu có thể khác ở giao diện hiện tại, hãy đi từ client có ID khớp chứ không tạo app client mới.
2. Với demo thực tế, hai callback và hai trang logout đều có dấu / cuối: **http://localhost:5174/** và **https://scammaze-fcaj-demo.vercel.app/**. Với sandbox riêng thay bằng hostname đã đăng ký. Grant: **Authorization code grant**, không dùng implicit; custom scope **scammaze-save/progress**; client công khai **không secret**. Domain phải trùng output **CognitoDomain**. Client game tự tạo PKCE S256 và state khi bấm đăng nhập. Không điền client secret vào trình duyệt.
{{< figure src="images/workshop/05-cognito-urls.png" alt="Callback và sign-out URL trên app client Cognito." caption="Callback và sign-out URL trên app client Cognito." >}}

{{< figure src="images/workshop/06-cognito-grant.png" alt="Cognito dùng Authorization code grant và scope scammaze-save/progress." caption="Cognito dùng Authorization code grant và scope scammaze-save/progress." >}}

### Tự đăng ký trên bản demo công khai

1. Mở [game demo](https://scammaze-fcaj-demo.vercel.app/), bấm **Đăng nhập để lưu đám mây**, sau đó chọn **Sign up** trên trang Cognito.
2. Nhập email mình kiểm soát. Dùng hai địa chỉ khác nhau cho hai danh tính kiểm thử. Mật khẩu tối thiểu 12 ký tự, gồm chữ hoa, chữ thường, số và ký hiệu.
3. Mở email, nhập mã xác minh Cognito gửi, xác nhận tài khoản rồi đăng nhập. Khi trở lại menu, mở **Lưu đám mây** ở góc dưới bên phải. Nếu chưa nhận mã, kiểm thư rác và đợi trước khi yêu cầu lại.

Tự đăng ký và xác minh email chỉ bật ở bản demo công khai này. Với sandbox riêng, **AllowPublicSignUp** mặc định là **false**. Chỉ bật trong phạm vi được cấp phép ở [bước triển khai AWS](../5.6-aws-preparation/). Để kiểm tra, mở **Cognito → User pools → [CognitoPool] → Sign-up → Self-service sign-up**. Email mặc định của Cognito có giới hạn gửi mỗi ngày, chưa phải cấu hình cho lưu lượng production ([AWS email configuration](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html)).

{{< figure-row >}}
{{< figure src="images/workshop/login-page.png" alt="Trang đăng nhập Cognito của SCAMMAZE có liên kết Sign up." caption="Trang đăng nhập Cognito của SCAMMAZE có liên kết Sign up." >}}

{{< figure src="images/workshop/otp.png" alt="Màn xác nhận tài khoản yêu cầu mã qua email." caption="Màn xác nhận tài khoản yêu cầu mã qua email." >}}
{{< /figure-row >}}

### Tạo hai user kiểm thử trong sandbox riêng

1. Quay lại pool → **Users** → **Create user**. Nhập địa chỉ email **demo** đã được phép dùng, không lấy email cá nhân/người ngoài. Ở **Invitation message** chọn **Don't send an invitation** nếu bạn trực tiếp vận hành cả hai profile. Dưới phần mật khẩu chọn **Create a password** và nhập mật khẩu tạm riêng (ít nhất 12 ký tự; đủ chữ thường, hoa, số, ký hiệu). Tick đánh dấu email verified **chỉ khi bạn được quyền/đã kiểm soát địa chỉ đó**. Bấm **Create user**.
2. Lặp lại tạo **B** bằng định danh demo khác. Không dùng tài khoản A cho kiểm tra cách ly. Lần đăng nhập đầu có thể yêu cầu thay mật khẩu tạm.

**Kết quả:** một public app client, callback đúng dấu /, scope đúng và hai user thử riêng.

[AWS Cognito: tạo user bằng quyền quản trị](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) · [Cấu hình app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

## Xác minh DynamoDB

**DynamoDB → Tables → [SaveTable] → Overview**: trạng thái **Active**, partition key **sub** loại String; billing mode **On-demand**. **Explore table items** chỉ để đọc số dòng ở sandbox sau khi upload; không bấm **Create item** vì mục tiêu là bản ghi đến từ game. Mỗi tài khoản chỉ có một slot; xóa trên cloud không xóa local.

{{< figure src="images/workshop/12-dynamodb-table.png" alt="Bảng DynamoDB đang hoạt động, dùng khóa phân vùng sub và chế độ On-demand." caption="Bảng DynamoDB đang hoạt động, dùng khóa phân vùng sub và chế độ On-demand." >}}
