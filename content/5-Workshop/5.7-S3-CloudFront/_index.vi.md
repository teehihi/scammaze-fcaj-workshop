---
title: "Lưu trữ với S3 và CloudFront"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


| Bước | Thao tác dự kiến | Minh chứng cần thu |
| --- | --- | --- |
| 1. Dựng | Dựng game, kiểm tra `apps/game/dist`. Ghi revision, kích thước và MIME. | [EVIDENCE REQUIRED: Danh sách tệp bản dựng] |
| 2. Tạo origin | Bật S3 Block Public Access. Dùng origin REST của S3 và OAC có chữ ký. Giới hạn policy theo distribution. | [EVIDENCE REQUIRED: Cấu hình OAC và chính sách đã ẩn thông tin] |
| 3. Cấu hình phân phối | Bật HTTPS và chọn cache policy. Đặt game ở gốc và chuyển tuyến SPA đã biết tới `index.html`. Giữ phản hồi lỗi cho tài nguyên thiếu. | [EVIDENCE REQUIRED: Cấu hình distribution và tải lại tuyến hợp lệ] |
| 4. Phát hành | Tải tệp có phiên bản trước, HTML sau. Cache dài cho tệp có hash, ngắn cho HTML. Giữ bản cũ trong thời gian cho phép quay lui. | [EVIDENCE REQUIRED: Kết quả phát hành, header và kiểm tra quay lui] |
| 5. Kiểm chứng | Mở distribution, kiểm tra mô hình/âm thanh và xác nhận S3 từ chối đọc ẩn danh trực tiếp. Kiểm tra riêng đối tượng không tồn tại. | [EVIDENCE REQUIRED: URL HTTPS, request tài nguyên và truy cập bị từ chối] |

Lab này dành cho hosting game trên AWS. Báo cáo thực tập có quy trình GitHub Pages riêng. Xem [hướng dẫn kiểm soát truy cập origin CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html).
