---
title: "Kết quả và minh chứng"
weight: 15
chapter: false
pre: " <b> 5.15. </b> "
---

## Xác minh ngày 19/12/2026

[Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn tái lập 2e7c2fb](https://github.com/teehihi/scam-maze-v2/tree/2e7c2fb31b91504298e6a9995f9a1eec53588d45) · [Kết quả CLI đã lọc](https://teehihi.github.io/scammaze-fcaj-workshop/evidence/scammaze-cloud-save-cli.txt).

| Hạng mục | Quan sát |
| --- | --- |
| CloudFormation / AWS | Stack ở Singapore UPDATE_COMPLETE. Lambda nodejs22.x, x86_64, index.handler, 256 MB, 10 giây; DynamoDB ACTIVE/on-demand; log giữ 7 ngày. |
| JWT và CORS | Ba route yêu cầu JWT/scope. GET không token và GET bằng token giả trả 401. Hai origin đã đăng ký nhận OPTIONS 204 và allow-origin khớp; origin không đăng ký cũng trả 204 nhưng không có header allow-origin. |
| Cognito | Trang đăng nhập và Sign up mở được. Cấu hình Cognito tự xác minh qua email; chưa kiểm thử gửi/nhận mã. |
| Kiểm thử mã | 6 ca mô phỏng, typecheck và SAM lint đã qua. Ca B dùng revision của A và xung đột 409 là test hợp đồng mô phỏng. |
| Frontend | Vercel Production chạy đúng commit **2e7c2fb** và đã mở được menu. 20 kiểm thử tập trung và kiểm tra kiểu dữ liệu đã qua cho bản sửa TIẾP TỤC, gồm tìm bản cloud sau đăng nhập, ưu tiên bản local và không ghi đè khi chỉ đăng nhập. Lượt khôi phục bên dưới dùng mục **Chơi tiếp từ đám mây** ở bản trước; chưa ghi nhận lượt chơi hoàn chỉnh qua nút TIẾP TỤC mới. |

## Số liệu CloudWatch của bài lab

Khoảng quan sát: **19/12/2026, 16:30–18:30 ICT** (09:30–11:30 UTC). Trên đúng Lambda của stack demo, CloudWatch ghi nhận **8 lượt gọi**, **0 lỗi thực thi Lambda** và **thời lượng tối đa 412,98 ms**. Số liệu chỉ mô tả cửa sổ thử này; không suy ra rằng mọi HTTP request đều trả 2xx. Log group giữ **7 ngày**. Không tìm thấy CloudWatch Alarm mang tiền tố stack demo, nên phần cấu hình và kiểm báo động ở mục Theo dõi là bài tập, không phải báo động đã được kiểm thử trên bản triển khai này.

## Khôi phục qua trình duyệt riêng

Nhóm đã mở domain công khai trong browser riêng, thấy **TIẾP TỤC** local chưa khả dụng, sau đó đăng nhập lại bằng **phiên Cognito thử A đang có**. **Chơi tiếp từ đám mây** hiện checkpoint lưu **16:57:30, 19/12/2026 (ICT)**. Khi xác nhận, Alex về phòng nhìn về phía bàn, có **2.500.000 ₫** và tiến độ luận văn **60%**. Mục tiêu hiển thị **TYPE TWO SENTENCES OF YOUR THESIS**; đồng hồ trong game tiếp tục từ khoảng **17:00**. Đây là kiểm tra qua browser/origin khác, không phải đăng nhập bằng mật khẩu mới hay kiểm thử trên hai thiết bị vật lý.

## Phần còn cần kiểm/chứng minh

Chưa ghép ảnh AWS Console và bản vẽ draw.io do nhóm chuẩn bị vào hồ sơ. Cần ghi nhận thêm việc đăng nhập B trên browser và ca chuyển giữa hai thiết bị vật lý nếu dùng để trình diễn. Không dùng test mô phỏng hoặc kết quả CLI để thay hai ca trên.

[Quay lại kiểm thử](../5.12-testing/) · [Theo dõi và dự toán](../5.11-monitoring-and-cost/).
