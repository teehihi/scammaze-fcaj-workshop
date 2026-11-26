---
title: "Thiết kế lưu tiến độ và phân tích học tập với Lambda và DynamoDB"
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
menuTitle: "Bài viết 3"
---

{{% notice warning %}}
Trạng thái: DRAFT — Chưa xuất bản
{{% /notice %}}

- Đường dẫn bài viết — [EVIDENCE REQUIRED: URL bài đã đăng]
- Ngày xuất bản — [EVIDENCE REQUIRED: Ngày đăng thực tế]
- Liên kết AWS Study Group — [EVIDENCE REQUIRED: URL bài trong nhóm]
- Ảnh minh chứng — [EVIDENCE REQUIRED: Ảnh công bố được phép chia sẻ]


## Giới thiệu và vấn đề

Bản lưu cục bộ giúp tiếp tục chương trên cùng origin. Đồng bộ tùy chọn phát sinh xung đột giữa thiết bị, thay đổi phiên bản nội dung và vấn đề chủ sở hữu. Với phân tích học tập, cần chọn quan sát có ích cho đánh giá và giảm dữ liệu thu thập.

## Khái niệm kỹ thuật và kiến trúc đề xuất

**PLANNED.** API Gateway kiểm tra access token Cognito trước khi định tuyến request hợp lệ. Lambda xác định phạm vi khóa phân vùng từ subject của token. Mục checkpoint lưu khóa chương, phiên bản định dạng, phiên bản nội dung và revision do máy chủ quản lý. DynamoDB kiểm tra revision kỳ vọng trước khi cập nhật. Có thể gom lô mốc học tập và loại trùng theo mã sự kiện, báo cáo tổng hợp và giới hạn lưu giữ sau khi rà soát quyền riêng tư.

## Triển khai, bảo mật và chi phí

Thử khi không có bản lưu, revision cũ, dữ liệu sai cấu trúc và retry. Giữ bản lưu cục bộ để khôi phục và để người dùng xử lý rõ ràng khi hai thiết bị lệch nhau. Giới hạn quyền theo từng route. Loại văn bản tự do, dữ liệu thiết bị và nhật ký hành động thô khỏi analytics. Bắt đầu với dữ liệu thử và tổng hợp số lượng theo chương và loại sự kiện.

Ước tính đơn vị đọc ghi bằng kích thước mục và tần suất thật. Tính thêm lượt ghi để loại trùng khi cần. Tránh sự kiện mỗi khung hình và ghi nhiều lần một mốc. Đo dung lượng nạp CloudWatch và đặt hạn giữ log.

## Kết quả học tập

Người đọc có thể giải thích cách token xác định chủ sở hữu, cách ghi có điều kiện tránh mất dữ liệu và ảnh hưởng của việc tối thiểu hóa đến quyền riêng tư và chi phí.

## Tài liệu tham khảo

- [Local save contract](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts)
- [API Gateway JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
- [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html)
