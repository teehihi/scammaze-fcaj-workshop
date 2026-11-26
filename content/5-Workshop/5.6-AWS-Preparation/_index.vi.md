---
title: "Chuẩn bị hạ tầng AWS"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

{{% notice warning %}}
**PLANNED** — Bài lab mô tả phương án AWS dự kiến. Ghi lại kết quả thực tế sau khi triển khai.
{{% /notice %}}


1. Xác nhận tài khoản được phép, role, tên môi trường và Region. Ghi minh chứng đã ẩn thông tin tài khoản, chọn thẻ tài nguyên, người phụ trách và chính sách lưu giữ.
2. Tạo lại dự toán cho Region đã chọn và duyệt giới hạn triển khai. Đặt cảnh báo thực tế/dự báo rồi xác nhận người nhận.
3. Trong kho SCAMMAZE riêng, chuẩn bị change set SAM cho API, hàm, dữ liệu và giám sát. Quyết định quản lý phân phối và danh tính trong cùng stack hay stack liên kết. Rà soát change set và role triển khai, role lúc chạy.
4. Ghi đầu ra stack cho origin frontend, stage API và client ID đã xác minh. Cấu hình URL callback và đăng xuất chính xác. Giữ thông tin mật và thông tin xác thực ngoài Git.
5. Lập danh mục dọn dẹp trước lần triển khai đầu tiên, gồm tài nguyên ngoài stack và dữ liệu cần giữ.

[EVIDENCE REQUIRED: Role và Region đã duyệt, revision SAM, change set đã kiểm tra và cấu hình cảnh báo]

Xem [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) và [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html).
