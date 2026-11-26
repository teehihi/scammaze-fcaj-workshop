---
title: "Dọn dẹp tài nguyên"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


## Thứ tự dọn dẹp dự kiến

1. Đối chiếu tài khoản, Region, thẻ dự án và chủ sở hữu stack với danh mục thực tế. Xác nhận tài nguyên cần giữ với người phụ trách và lưu minh chứng đã ẩn thông tin.
2. Dừng lưu lượng thử và điểm vào đăng nhập. Nếu CloudFront quản lý riêng, tắt distribution và chờ cấu hình áp dụng trước khi xóa. Chỉ xóa OAC sau khi tách.
3. Nếu cần làm trống bucket S3 dùng một lần, rà soát phiên bản, dấu xóa và tải lên chưa hoàn tất. Giữ tệp theo quyết định lưu trữ. Kiểm tra backup và dữ liệu xuất DynamoDB trước khi xóa bảng.
4. Xóa các stack SAM/CloudFormation theo phụ thuộc. Chính sách lưu giữ có thể để lại tài nguyên. Đối chiếu bucket, nhóm log, cảnh báo, danh tính, role và budget còn giữ hoặc quản lý riêng.
5. Kiểm tra trạng thái xóa và danh sách tài nguyên còn lại ở các Region và dịch vụ toàn cầu liên quan. Kiểm tra lại chi phí khi có dữ liệu.

[EVIDENCE REQUIRED: Danh sách giữ lại đã duyệt, kết quả xóa, tài nguyên còn lại và kiểm tra hóa đơn]

Cập nhật quy trình theo hạ tầng thực tế trước khi chạy. Xem [lệnh xóa SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-delete.html).
