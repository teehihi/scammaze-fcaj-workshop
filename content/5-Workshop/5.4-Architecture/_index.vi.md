---
title: "Kiến trúc Cloud Save"
weight: 4
chapter: false
pre: " <b> 5.4. </b> "
---

## Kiến trúc đã triển khai

[SCAMMAZE](https://scammaze-fcaj-demo.vercel.app/) chạy trên Vercel. Dịch vụ lưu tiến trình chạy trên AWS tại vùng Singapore (`ap-southeast-1`), trong stack `scammaze-fcaj-cloud-save`. Người chơi không đăng nhập vẫn có thể chơi và lưu trên trình duyệt. Khi đăng nhập, họ có thể sao lưu tiến trình lên AWS để chơi tiếp ở trình duyệt khác.

{{< figure src="images/workshop/scammaze-aws-architecture.png" alt="Kiến trúc Cloud Save đã triển khai của SCAMMAZE, từ trình duyệt và Vercel đến Cognito, API Gateway, Lambda, DynamoDB, CloudWatch và AWS Budgets" caption="Kiến trúc triển khai Cloud Save của SCAMMAZE." >}}

## Luồng đăng nhập, sao lưu và khôi phục

1. **Đăng nhập.** Trình duyệt mở trang đăng nhập của Amazon Cognito. Sau khi xác thực, ứng dụng đổi mã đăng nhập lấy access token bằng Authorization Code Grant với PKCE.
2. **Sao lưu.** Trình duyệt gọi **GET /v1/save** để đọc bản hiện tại. Khi người chơi xác nhận, trình duyệt gửi **PUT /v1/save** cùng bản lưu mới và mã phiên bản (`revision`). API Gateway kiểm tra token và quyền `scammaze-save/progress` trước khi chuyển yêu cầu đến Lambda. Lambda kiểm tra dữ liệu rồi lưu vào DynamoDB theo mã định danh tài khoản (`sub`), không dùng ID do người chơi gửi. Nếu bản lưu đã được cập nhật ở nơi khác, API trả **409** thay vì ghi đè. Mặc định không tự gửi bản lưu lên AWS. Nếu người chơi bật tự lưu, game dùng cùng API để lưu ở các mốc chơi trong phiên đăng nhập đó.
3. **Chơi tiếp.** Khi cùng tài khoản đăng nhập ở trình duyệt khác, game gọi **GET /v1/save**. Nếu trình duyệt chưa có bản lưu hợp lệ, nút **Tiếp tục** dùng bản lưu đám mây. Nếu đã có bản lưu trên máy, nút **Tiếp tục** ưu tiên bản đó; người chơi vẫn có thể chọn bản đám mây từ menu **Lưu đám mây**.
4. **Xóa bản đám mây.** **DELETE /v1/save** chỉ xóa bản lưu của tài khoản đang đăng nhập, không xóa bản lưu trên trình duyệt.

## Vai trò từng thành phần

| Thành phần | Cách dùng trong SCAMMAZE |
| --- | --- |
| Vercel | Phân phối game web. Tiến trình đám mây được lưu trên AWS, không lưu ở Vercel. |
| Amazon Cognito | Đăng ký bằng email, xác minh và cấp access token. |
| Amazon API Gateway | Cung cấp ba phương thức trên `/v1/save`, kiểm tra JWT và scope, giới hạn lưu lượng và chỉ cho phép các origin đã cấu hình. |
| AWS Lambda và IAM | Kiểm tra dữ liệu bản lưu và chỉ đọc, ghi, xóa trên bảng DynamoDB của hệ thống bằng quyền IAM được cấp. |
| Amazon DynamoDB | Lưu một bản cho mỗi tài khoản, dùng `sub` làm khóa phân vùng. Bảng chạy ở chế độ On-demand và kiểm tra `revision` khi ghi hoặc xóa. |
| Amazon CloudWatch Logs | Giữ nhật ký thực thi của Lambda trong 7 ngày. |
| AWS Budgets | Theo dõi chi phí với ngân sách 1 USD/tháng; cảnh báo không tự ngắt dịch vụ. |
| AWS SAM và CloudFormation | Đóng gói Lambda và triển khai stack. Bucket S3 do SAM quản lý chỉ giữ gói triển khai. |

[Xem ảnh cấu hình và kiểm thử trên bản demo](../5.15-results/).
