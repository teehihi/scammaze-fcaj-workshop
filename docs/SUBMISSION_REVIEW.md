# Rà soát hồ sơ SCAMMAZE — 19/12/2026 (ICT)

| Mức | Vị trí | Phát hiện và xử lý |
| --- | --- | --- |
| Cao | Workshop 5.1, 5.3, 5.5, 5.12, 5.15; summary | Các bước Cài đặt dùng mã mới hơn mốc lab cũ. Mốc tái lập và Vercel Production hiện là `8ec0b60`; giữ nguyên `2e7c2fb` khi nói về lần kiểm thử cũ. |
| Cao | Workshop 5.4 | PNG cũ không có nhãn ngân sách mới nhất. Xuất PNG trực tiếp từ bản draw.io nhóm chỉnh; file XML có cùng hai trang và các ô, nhãn, cạnh tương ứng. Chỉ cập nhật ảnh website trong PR, không sửa tài liệu gốc hoặc thay thiết kế. |
| Cao | Workshop 5.11, 5.15 | Bổ sung số liệu AWS thật của API Gateway và Lambda trong cùng cửa sổ đo. Tách ngân sách tài khoản 1 USD/tháng khỏi CloudWatch Alarm chưa được triển khai. |
| Cao | Workshop 5.12, 5.15 | Phân biệt lượt khôi phục trong phòng với lần chụp ở GoGi. Thành công qua hồ sơ trình duyệt không chứng minh hai thiết bị vật lý; thông báo tài khoản B không thay thế kiểm thử quyền cập nhật/xóa. |
| Vừa | Checklist và summary | Bỏ trạng thái thiếu ảnh đã có, ghi rõ ấn phẩm cần nộp và những phần chưa mở được để đối chiếu lại. |

## Hồ sơ cần nộp

- Cá nhân: [Workshop công khai](https://teehihi.github.io/scammaze-fcaj-workshop/vi/) và [cổng Workshop](https://hcm-portal.awsfcaj.com/self-service/workshop-submission).
- Đại diện nhóm: [summary Markdown](../submission/summary.md) và XML draw.io từ file gốc của nhóm. PNG dùng để xem trong Workshop, không thay XML. Theo hướng dẫn đã đối chiếu trước đó: Markdown tối đa 2 MB, XML tối đa 5 MB; chọn đúng trường tại [cổng nộp nhóm](https://fcajsubmission.vercel.app/). Không nộp ZIP thay hai tệp riêng.
- [Game demo](https://scammaze-fcaj-demo.vercel.app/) · [commit Production](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [AWS Pricing Calculator](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791).
- Thông báo lớp ghi hạn hết ngày **20/12/2026 (ICT)**. Tại lần rà soát này, bốn đường dẫn hướng dẫn mới trả trang xác minh Vercel khi truy cập trực tiếp. Có thể đối chiếu lại trên trình duyệt đã đăng nhập; bản được lập chỉ mục của [quy định Workshop](https://hcm-rules.awsfcaj.com/3-project/) và [barem](https://hcm-rules.awsfcaj.com/5-scoring/) hỗ trợ các mục về template, nội dung song ngữ, AWS, sơ đồ, demo và chi phí.
- Không ghi Event 3 là đã tham gia: lịch học trùng và không có ảnh check-in. Không bổ sung minh chứng giả. Chưa xác minh gửi email cảnh báo, hai thiết bị vật lý, hoặc giao dịch thực gửi/nhận OTP; đó không phải kết quả được tuyên bố trong bài.

## Nguồn và ngày quan sát ảnh

Ảnh do nhóm chụp ngày **19/12/2026 (ICT)**; các ảnh không hiện đồng hồ không gán giờ cụ thể. Ảnh đăng nhập không chứa URL tham số, email hoặc mã xác thực.

| Tệp | Nguồn / nội dung còn thấy |
| --- | --- |
| `01-vercel-ready.png`, `02-vercel-env.png` | Vercel Console: bản Production trước đó (2e7c2fb), và tên ba biến môi trường. |
| `03-stack-status.png`, `04-stack-outputs.png` | CloudFormation: trạng thái stack và tên năm đầu ra. |
| `05-cognito-urls.png`, `06-cognito-grant.png`, `login-page.png`, `otp.png` | Cognito Console và trang xác thực: URL hợp lệ, grant/scope, form đăng nhập và màn nhập mã. |
| `07-api-routes.png`, `08-api-jwt.png`, `09-api-cors.png` | API Gateway Console: routes, JWT authorizer và CORS. |
| `10-lambda-runtime.png`, `11-lambda-config.png` | Lambda Console: runtime/handler, bộ nhớ và timeout. |
| `12-dynamodb-table.png` | DynamoDB Console: trạng thái bảng, khóa phân vùng và capacity mode. |
| `13-cloudwatch-log.png` | CloudWatch Console: tên log group và thời hạn giữ 7 ngày. |
| `14-aws-budget.png` | AWS Billing Console: ngân sách 1 USD/tháng; ngưỡng và số action kiểm tra riêng bằng AWS CLI. |
| `15-a1-sao-luu.png` | Demo GoGi, hồ sơ A1: hộp xác nhận trước khi lưu. Không phải ảnh PUT 200. |
| `16-a2-tiep-tuc.png`, `17-a2-khoi-phuc.png`, `18-b-khong-co-save.png` | Demo: Continue khả dụng, cảnh GoGi sau khôi phục và thông báo không có bản lưu ở B. |
| `setting.png` | Demo commit 8ec0b60: mục Cloud Save cùng nút Sign in to save. |
| `scammaze-aws-architecture.png` | Xuất trang 1 của file draw.io nhóm chỉnh; gồm Vercel, AWS Singapore, và ngân sách cấp tài khoản. |

Dữ liệu tổng hợp CloudWatch của cửa sổ **16:30–18:30 ICT** nằm ở [tệp bằng chứng JSON](../static/evidence/scammaze-monitoring-2026-12-19.json). Đây là kết quả AWS CLI đã bỏ định danh tài khoản/API, không phải ảnh Console hay số liệu mô phỏng.
