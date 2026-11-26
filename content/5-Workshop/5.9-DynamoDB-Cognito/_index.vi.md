---
title: "DynamoDB và Cognito"
weight: 9
chapter: false
pre: " <b> 5.9. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


## Danh tính và truy cập

Dùng Cognito user pool với client công khai cho trình duyệt, origin callback/đăng xuất đã đăng ký và PKCE. Route đám mây yêu cầu access token có scope phù hợp. Dùng subject của token đã xác minh làm mã người dùng trong pool. Đồng bộ là lựa chọn chủ động, còn khách lưu trên trình duyệt.

## Mô hình lưu trữ đang xem xét

| Mục | Khóa và thuộc tính |
| --- | --- |
| Checkpoint | Khóa phân vùng `USER#<subject>`, khóa sắp xếp `CHAPTER#<chapterId>`. Lưu payload, phiên bản định dạng/nội dung, revision và thời gian máy chủ. |
| Mốc tự chọn | Khóa trong phân vùng của người đã xác thực, theo ID sự kiện. Lưu loại cho phép, chương và hạn dùng sau khi duyệt quyền riêng tư. |

Đọc một checkpoint hoặc truy vấn theo phân vùng đã xác thực. Chỉ tạo khi chưa có và chỉ cập nhật nếu revision kỳ vọng khớp. Nếu mất phản hồi, đọc revision máy chủ trước khi thử lại. So sánh bản lưu tương thích ở máy và từ xa. Nếu xung đột, giữ cả hai bản cho tới khi người chơi chọn. Xác định hành vi rõ ràng khi xóa dữ liệu cục bộ trên một thiết bị.

Thử tài khoản A và B với bản lưu riêng. Xác nhận đổi người dùng sẽ bỏ dữ liệu tài khoản trước khỏi giao diện. Chốt đồng ý, xóa, lưu giữ và phục hồi trước khi bật analytics.

[EVIDENCE REQUIRED: Thiết kế khóa, luồng đọc ghi xác thực và kiểm thử xung đột, cô lập]

Tham khảo [endpoint xác thực Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) và [ghi có điều kiện DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html).
