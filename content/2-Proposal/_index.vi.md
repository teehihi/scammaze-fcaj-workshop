---
title: "Đề xuất dự án"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Giới thiệu

Nhóm chọn SCAMMAZE, một trò chơi 3D góc nhìn thứ nhất về nhận diện lừa đảo, vì game đã có mốc lưu để người chơi tiếp tục câu chuyện. Đây là nền tảng sẵn có để giải quyết một vấn đề cụ thể: làm sao chơi tiếp khi đổi trình duyệt mà vẫn cho phép người chơi không cần tài khoản.

## 2.2 Vấn đề cần giải quyết

Bản lưu cũ nằm trong `localStorage`, gắn với địa chỉ web và hồ sơ trình duyệt đã tạo nó. Sang trình duyệt, hồ sơ khác hoặc máy khác, game không đọc được bản lưu đó dù vẫn vào cùng trang chơi. Bản sao trên AWS cần dùng lại cơ chế khôi phục hiện có, chỉ cho mỗi tài khoản truy cập dữ liệu của mình và tránh ghi đè nếu hai phiên cùng cập nhật.

## 2.3 Đối tượng sử dụng

Đề xuất hướng đến sinh viên và những người muốn luyện cách xử lý tình huống có dấu hiệu lừa đảo. Người chỉ chơi thử có thể dùng chế độ khách. Người muốn mang tiến trình sang trình duyệt khác có thể đăng nhập để sao lưu.

## 2.4 Mục tiêu

1. Triển khai lại được phần AWS từ mã nguồn đã chốt và mẫu AWS SAM.
2. Khôi phục bản lưu V3 tương thích gồm vị trí, nhiệm vụ và tiến trình; giữ nguyên cách lưu trên trình duyệt cho khách.
3. Tách bản lưu theo tài khoản. Kiểm tra luồng sao lưu và chơi tiếp, từ chối khi thiếu token hợp lệ, đồng thời kiểm tra quy tắc ngăn ghi đè bản mới bằng `revision`.
4. Ghi rõ phần đã quan sát trên demo, phần kiểm thử mô phỏng và phần dự toán.

## 2.5 Giải pháp

Nhóm chọn kiến trúc serverless trên AWS vì phần máy chủ chỉ cần xác thực và xử lý các lượt đọc, ghi bản lưu. Game 3D vẫn chạy trong trình duyệt; không cần duy trì máy chủ game riêng. Cognito phụ trách đăng nhập, API Gateway và Lambda xử lý yêu cầu, còn DynamoDB lưu bản sao theo tài khoản và tính phí theo mức sử dụng ở chế độ on-demand.

Trên bản demo, người chơi đăng nhập rồi chọn **Sao lưu** để gửi bản lưu lên AWS. Nếu trình duyệt mới chưa có bản lưu cục bộ hợp lệ, **Tiếp tục** có thể mở bản lưu đám mây của cùng tài khoản. Nếu đã có bản lưu cục bộ mà vẫn muốn lấy bản trên AWS, chọn **Chơi tiếp từ đám mây** trong menu. Tự lưu là tùy chọn phải bật trong phiên đăng nhập, không phải điều kiện để dùng sao lưu thủ công.

## 2.6 Nền tảng hiện tại

Mã nguồn gồm ứng dụng game dùng Vite tại `apps/game`, trang giới thiệu riêng và các gói TypeScript dùng chung. Chương 1 mở đầu trong phòng của Alex với nhiệm vụ luận văn. Khi chơi tiếp, game dùng lại các hành động đã lưu để khôi phục trạng thái; Lambda kiểm tra bản lưu chứ không chạy cảnh 3D. Hướng dẫn tái lập Workshop dùng commit **8ec0b60** tại [mục chuẩn bị mã nguồn](../5-workshop/5.3-understanding-scammaze/).

## 2.7 Kiến trúc triển khai

| Thành phần | Vai trò trong demo |
| --- | --- |
| Vercel | Phân phối game qua HTTPS; không lưu tiến trình. |
| Amazon Cognito Lite | Đăng nhập, xác minh email khi tự đăng ký trên demo và cấp access token. Sandbox mới mặc định do quản trị viên tạo tài khoản. |
| API Gateway HTTP API | Nhận `GET`, `PUT`, `DELETE /v1/save`; kiểm tra JWT và scope, giới hạn lưu lượng và cấu hình CORS theo địa chỉ web được phép. |
| Lambda Node.js 22 | Kiểm tra bản lưu V3, xác định tài khoản theo `sub` từ JWT đã xác thực và dùng `revision` khi ghi hoặc xóa. |
| DynamoDB on-demand | Mỗi tài khoản có một bản lưu theo `sub`; đọc nhất quán và cập nhật có điều kiện để tránh ghi đè. |
| IAM và CloudWatch Logs | Giới hạn quyền Lambda vào đúng bảng và nhóm nhật ký. Nhật ký được giữ 7 ngày. |
| AWS SAM và CloudFormation | Đóng gói và triển khai stack tại Singapore. Bucket S3 do SAM quản lý chỉ chứa gói triển khai. |
| AWS Budgets | Tài khoản demo có ngân sách cảnh báo 1 USD/tháng, tách khỏi hạ tầng ứng dụng. |

Sau khi Cognito cấp token, trình duyệt gửi yêu cầu lưu hoặc đọc qua API Gateway. API Gateway kiểm tra quyền trước khi chuyển cho Lambda; Lambda làm việc với đúng bản lưu trong DynamoDB. Xem [sơ đồ và luồng đã triển khai](../5-workshop/5.4-architecture/). Phạm vi đề xuất không gồm phân phối game qua CloudFront, phân tích hành vi hay API AI.

## 2.8 Bảo mật và rủi ro

- Đăng nhập dùng Authorization Code với PKCE. Cả ba route đều yêu cầu access token đúng scope; CORS chỉ giới hạn địa chỉ web được phép, không thay cho xác thực.
- API xác định bản lưu từ `sub` trong token đã xác thực, không tin mã tài khoản gửi trong yêu cầu. Chỉ nhận bản lưu V3 tương thích, tối đa 50 KiB; ghi hoặc xóa phải đúng `revision`.
- Dùng dữ liệu giả khi thử tính năng luận văn. Thao tác sao lưu có bước xác nhận vì bản lưu có thể chứa chữ người chơi đã nhập; nội dung này không đưa vào nhật ký ứng dụng.
- Nếu AWS không truy cập được, người chơi vẫn dùng được bản lưu trên trình duyệt. Khi dọn bài lab, chỉ xóa tài nguyên do mình tạo trong sandbox; giữ nguyên stack demo của nhóm.

## 2.9 Dự toán chi phí

Với giả định 20 người dùng thử, 1.500 yêu cầu ứng dụng và tối đa 3.000 yêu cầu HTTP khi tính cả CORS preflight, [mô hình chi phí tại Singapore](../5-workshop/5.11-monitoring-and-cost/) cho kết quả khoảng **0,0218 USD/tháng**. Mô hình giả định Cognito Lite còn trong mức miễn phí nếu tài khoản đủ điều kiện; không tính Vercel, thuế, dữ liệu ra Internet vượt hạn mức gộp hay CloudWatch Alarm chưa triển khai. Con số này là dự toán, không phải hóa đơn. Mức 1 USD/tháng trong AWS Budgets dùng để cảnh báo, không chặn chi phí phát sinh.

[Bản dự toán đã lưu trên AWS Pricing Calculator](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) hiển thị 0,02 USD/tháng cho năm hạng mục có đơn giá; xem Workshop để đối chiếu phạm vi và cách làm tròn.

## 2.10 Kế hoạch và thời gian thực hiện

Các mốc dưới đây là kế hoạch dự kiến của đề xuất, không phải ngày hoàn thành hay nghiệm thu.

| Thời gian dự kiến | Công việc | Đầu ra dự kiến |
| --- | --- | --- |
| 12–23/10/2026 | Xác định bài toán lưu tiến trình giữa các trình duyệt và khảo sát lựa chọn AWS. | Phạm vi lab, yêu cầu kỹ thuật và quy tắc dữ liệu thử. |
| 02–13/11/2026 | Thiết kế luồng đăng nhập, đọc/ghi checkpoint và phân quyền theo tài khoản. | Sơ đồ kiến trúc sơ bộ, hợp đồng API và kế hoạch kiểm thử. |
| 23/11–04/12/2026 | Chuẩn bị tích hợp web game và triển khai thử hạ tầng trong sandbox. | Bản demo tích hợp, mẫu SAM và hướng dẫn cấu hình. |
| 07–11/12/2026 | Kiểm tra đăng nhập, lưu/khôi phục, cách ly tài khoản và theo dõi trên CloudWatch. | Kịch bản nghiệm thu, kết quả kiểm thử cần thu thập và dự toán. |
| 14–18/12/2026 | Hoàn thiện tài liệu song ngữ, đối chiếu sơ đồ với demo và chuẩn bị minh chứng nộp. | Workshop, bộ minh chứng và tóm tắt dự án. |

Các ngày triển khai, phép đo và kết quả **thực tế** được ghi riêng tại [Kết quả và minh chứng](../5-workshop/5.15-results/).

## 2.11 Kết quả kỳ vọng

Người thực hành có thể dựng lại stack, sao lưu trong một trình duyệt rồi đăng nhập cùng tài khoản ở trình duyệt khác để chơi tiếp. Tài khoản khác không thấy bản lưu này, còn người chơi khách vẫn dùng bản lưu tại chỗ. Xem kết quả đã ghi nhận và phạm vi từng phép thử tại [Kết quả và minh chứng](../5-workshop/5.15-results/).

## 2.12 Tài liệu tham khảo

- [Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Repo `scam-maze-v2`, mốc 8ec0b60](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [Hướng dẫn Workshop](../5-workshop/).
- [Cognito OAuth authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) · [API Gateway JWT](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [Biểu thức điều kiện DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) · [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html).
