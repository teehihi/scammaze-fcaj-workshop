---
title: "Kết quả và minh chứng"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Xác minh ngày 19/12/2026

[Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn Production 8ec0b60](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [Kết quả CLI đã lọc](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Hạng mục | Quan sát |
| --- | --- |
| CloudFormation / AWS | Stack `scammaze-fcaj-cloud-save` tại Singapore: UPDATE_COMPLETE. Lambda nodejs22.x, x86_64, index.handler, 256 MB, 10 giây; DynamoDB ACTIVE/on-demand; log giữ 7 ngày. |
| JWT và CORS | Ba route yêu cầu JWT/scope. GET không token và GET bằng token giả trả 401. Hai origin đã đăng ký nhận OPTIONS 204 và allow-origin khớp; origin không đăng ký cũng trả 204 nhưng không có header allow-origin. |
| Cognito | Trang đăng nhập có mục Sign up và luồng đăng ký mở được màn nhập mã xác minh. Ảnh không ghi nhận nội dung email hoặc mã. |
| Kiểm thử mã | 6 ca mô phỏng, typecheck và SAM lint đã qua. Ca B dùng revision của A và xung đột 409 là test hợp đồng mô phỏng. |
| Frontend | Vercel Production hiện chạy commit **8ec0b60**. Lần kiểm tra menu đầu tiên dùng commit **2e7c2fb**. 20 kiểm thử tập trung và kiểm tra kiểu dữ liệu đã qua cho bản sửa TIẾP TỤC, gồm tìm bản cloud sau đăng nhập, ưu tiên bản local và không ghi đè khi chỉ đăng nhập. Ảnh nghiệm thu ghi riêng trạng thái nút **TIẾP TỤC**, cảnh khôi phục và trường hợp tài khoản không có bản lưu. |

## Số liệu CloudWatch của bài lab

Khoảng quan sát: **19/12/2026, 16:30–18:30 ICT** (09:30–11:30 UTC). Trên đúng Lambda của stack demo, CloudWatch ghi nhận **8 lượt gọi**, **0 lỗi thực thi Lambda** và **thời lượng tối đa 412,98 ms**. Số liệu chỉ mô tả cửa sổ thử này; không suy ra rằng mọi HTTP request đều trả 2xx. API Gateway ghi nhận **33 yêu cầu, 8 phản hồi 4xx và 0 phản hồi 5xx** trong cùng khoảng thời gian. [Số liệu AWS CLI](/scammaze-fcaj-workshop/evidence/scammaze-monitoring-2026-12-19.json). Log group giữ **7 ngày**. Không tìm thấy CloudWatch Alarm mang tiền tố stack demo, nên phần cấu hình và kiểm báo động ở mục Theo dõi là bài tập, không phải báo động đã được kiểm thử trên bản triển khai này.

## Khôi phục qua trình duyệt riêng

Nhóm đã mở domain công khai trong browser riêng, thấy **TIẾP TỤC** local chưa khả dụng, sau đó đăng nhập lại bằng **phiên Cognito thử A đang có**. **Chơi tiếp từ đám mây** hiện checkpoint lưu **16:57:30, 19/12/2026 (ICT)**. Khi xác nhận, Alex về phòng nhìn về phía bàn, có **2.500.000 ₫** và tiến độ luận văn **60%**. Mục tiêu hiển thị **TYPE TWO SENTENCES OF YOUR THESIS**; đồng hồ trong game tiếp tục từ khoảng **17:00**. Đây là kiểm tra qua hồ sơ trình duyệt khác trên cùng địa chỉ demo, không phải đăng nhập bằng mật khẩu mới hay kiểm thử trên hai thiết bị vật lý.

## Ảnh nghiệm thu trên bản demo

Trong lần chụp tại GoGi, A1 mở hộp xác nhận lưu; A2 thấy **Continue** khả dụng và trở lại khu vực GoGi. Tài khoản B nhận thông báo chưa có bản lưu đám mây và nút **Continue** vẫn khóa. Đây là minh chứng giao diện trên các phiên trình duyệt; bài lab không kết luận từ ảnh rằng ca này đã chạy qua hai thiết bị vật lý.

- [Ảnh triển khai stack](../5.6-aws-preparation/) và [cấu hình Vercel](../5.7-s3-cloudfront/).
- [API Gateway và Lambda](../5.8-api-gateway-lambda/), [Cognito và DynamoDB](../5.9-dynamodb-cognito/), [CloudWatch và AWS Budget](../5.11-monitoring-and-cost/).
- [Ảnh sao lưu, khôi phục và tài khoản B](../5.12-testing/).
