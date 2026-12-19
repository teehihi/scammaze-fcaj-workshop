---
title: "Workshop: Lưu đám mây trong SCAMMAZE"
weight: 5
chapter: false
pre: " <b> 5. </b> "
menuTitle: "Workshop"
---

## Mục tiêu

Triển khai và thử tính năng sao lưu tiến trình của SCAMMAZE. Game chạy trên Vercel. Khi đăng nhập, người chơi có thể sao lưu lên AWS rồi mở lại bản lưu từ một hồ sơ trình duyệt khác. Người chơi ở chế độ khách vẫn dùng bản lưu trên trình duyệt. Bài này không triển khai CloudFront hay thu thập dữ liệu phân tích.

- **Thử bản demo của nhóm:** [Mở game demo](https://scammaze-fcaj-demo.vercel.app/) → [Tạo/đăng nhập tài khoản](./5.9-dynamodb-cognito/) → [Kiểm thử chức năng](./5.12-testing/). Không tạo lại tài nguyên trong sandbox của nhóm.
- **Tự triển khai từ đầu:** làm theo thứ tự dưới đây. Dùng cùng thư mục mã nguồn và cửa sổ terminal để giữ các biến đã đặt.

| Thứ tự | Kết quả cần đạt |
| --- | --- |
| [5.2. Chuẩn bị](./5.2-prerequiste/) → [5.3. Chuẩn bị mã nguồn](./5.3-understanding-scammaze/) | Chọn đúng sandbox, vùng AWS và commit dùng cho bài lab. |
| [5.5. Phát hành chế độ khách](./5.5-local-development/) | Có URL Production HTTPS ổn định, chưa kết nối AWS. |
| [5.6. Triển khai AWS](./5.6-aws-preparation/) | Stack tạo xong và có đủ năm giá trị đầu ra. |
| [5.7. Kết nối web game](./5.7-s3-cloudfront/) | Thêm ba biến, triển khai lại và kiểm tra nút đăng nhập. |
| [5.8. Kiểm tra API](./5.8-api-gateway-lambda/) → [5.9. Chuẩn bị tài khoản](./5.9-dynamodb-cognito/) | Đối chiếu mã 204/401, kiểm tra scope của JWT và chuẩn bị hai tài khoản thử. |
| [5.12. Nghiệm thu](./5.12-testing/) | A1 sao lưu, A2 cùng tài khoản chơi tiếp, B không thấy bản của A. |

[Kiến trúc](./5.4-architecture/) · [Giám sát và chi phí](./5.11-monitoring-and-cost/) · [Xử lý lỗi](./5.13-troubleshooting/) · [Dọn tài nguyên](./5.14-cleanup/) · [Kết quả](./5.15-results/).

{{< section-links >}}
