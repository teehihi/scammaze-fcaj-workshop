---
title: "Backend với API Gateway và Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


## Hợp đồng HTTP đề xuất

| Route | Yêu cầu và phản hồi kỳ vọng |
| --- | --- |
| `GET /v1/chapters/{chapterId}/save` | Đọc checkpoint của người đã đăng nhập. Trả `200` kèm revision và bản lưu, hoặc `404` nếu chưa có. |
| `PUT /v1/chapters/{chapterId}/save` | Nhận gói bản lưu đã kiểm tra cấu trúc và revision kỳ vọng, với giá trị 0 dành cho tạo mới. Trả `200` kèm revision mới hoặc `409` khi revision cũ. |
| `POST /v1/learning-events` | Lô sự kiện tự chọn trong danh sách cho phép. Mỗi sự kiện có ID ổn định, mã chương và loại. Trả `202` sau khi lưu bền vững hoặc xác định trùng. |

## Trình tự triển khai và kiểm tra

1. Định nghĩa route và schema kiểm tra trong kho SCAMMAZE riêng. Từ chối request sai và phiên bản nội dung không hỗ trợ. Giới hạn kích thước và số hành động.
2. Gán scope access token cho đọc, ghi và analytics. Cấu hình CORS đúng origin game. Lấy chủ sở hữu đã xác thực từ claim của JWT.
3. Dùng role Lambda giới hạn quyền và ghi DynamoDB có điều kiện. Chuẩn hóa phản hồi lỗi kèm request ID. Dự kiến `400` sai đầu vào, `401` token lỗi, `403` thiếu scope và `429` bị giới hạn lưu lượng.
4. Kiểm tra với tài khoản thử và origin staging. Thử lại sau timeout, xử lý xung đột và kiểm tra không có yêu cầu API khi chơi với tư cách khách. Giữ tiến độ cục bộ khi lỗi.

[EVIDENCE REQUIRED: Hợp đồng đã duyệt, phản hồi staging và log đã ẩn thông tin]

Tham khảo [JWT authorizer cho API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html).
