---
title: "Bảo mật"
weight: 10
chapter: false
pre: " <b> 5.10. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


| Ranh giới | Kiểm soát dự kiến | Cách kiểm tra |
| --- | --- | --- |
| Trình duyệt đến CloudFront | HTTPS, origin dự kiến và header bảo mật tương thích WebGL và tài nguyên. | Kiểm tra HTTPS, lỗi trình duyệt và nội dung không an toàn bị chặn. |
| CloudFront đến S3 | Origin Access Control có chữ ký, Block Public Access và mã hóa dữ liệu lưu trữ. | Đọc ẩn danh trực tiếp bị từ chối, distribution đọc thành công. |
| Trình duyệt đến API | JWT theo scope, kiểm tra issuer, hạn dùng và audience/client. Giới hạn origin chính xác. | Token thiếu, hết hạn, sai scope bị từ chối. Kiểm tra riêng CORS và cô lập dữ liệu. |
| Lambda đến DynamoDB | IAM riêng cho từng hàm, chủ sở hữu từ subject đã xác minh, ghi có điều kiện và chính sách mã hóa. | Tài khoản thứ hai không thể xem hoặc sửa dữ liệu người khác. |
| Vận hành | Hạn lưu log ngắn, giới hạn quyền đọc, chỉ ghi trường đã lọc, tránh toàn bộ request và bí mật. | Kiểm tra log đã ẩn thông tin và ranh giới IAM. |

Dùng tài khoản thử và checkpoint giả lập. Giới hạn kích thước, tốc độ request và retry, đồng thời rà soát thông tin xác thực, callback và lưu giữ trước khi demo bên ngoài.

[EVIDENCE REQUIRED: Rà soát IAM, log bảo mật đã ẩn thông tin và kết quả kiểm tra cô lập]

Xem [thực hành tốt IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) và [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
