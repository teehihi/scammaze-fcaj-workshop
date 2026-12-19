---
title: "Đề xuất dự án"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Giới thiệu

SCAMMAZE là trò chơi 3D góc nhìn thứ nhất, đặt người chơi vào tình huống đời thường để luyện cách nhận biết và đối chiếu dấu hiệu lừa đảo. Lab FCAJ giải quyết một phần hẹp của sản phẩm: **người chơi có thể sao lưu và tiếp tục một checkpoint trên trình duyệt hoặc thiết bị khác mà không bắt buộc mọi người phải tạo tài khoản**.

## 2.2 Vấn đề cần giải quyết

Checkpoint trước đây gắn với localStorage của một browser origin. Người chơi đổi thiết bị, đổi profile hoặc muốn hoàn thành bài tập ở nơi khác thì không có bản sao dùng chung. Công cụ cloud phải bảo toàn các quy tắc lưu và khôi phục đã có, phân tách account, tránh ghi đè khi hai phiên cùng cập nhật và không cản chế độ chơi khách.

## 2.3 Đối tượng sử dụng

Sinh viên và người học sử dụng game như một bài thực hành xử lý tình huống đáng ngờ. Giảng viên hoặc người tổ chức có thể chia lượt chơi theo thiết bị. Tài khoản là lựa chọn bổ sung cho người cần chuyển tiến trình.

## 2.4 Mục tiêu

1. Tái lập backend từ một bản nguồn và một template SAM.
2. Khôi phục đúng checkpoint V3: vị trí, nhiệm vụ và tiến trình tương thích; giữ chế độ khách.
3. Bảo vệ luồng dữ liệu bằng JWT, subject theo account, giới hạn bản lưu và revision có điều kiện. Kiểm bằng các ca khách, A1/A2, B, lỗi 401 và xung đột 409.
4. Ghi lại cấu hình quan sát được và nêu rõ đâu là kết quả kiểm thử, đâu là dự toán.

## 2.5 Giải pháp

Frontend Vercel chạy game TypeScript. Luồng nghiệm thu dùng thao tác **Sao lưu** sau khi người chơi đăng nhập Cognito. Tự lưu trên bản mới là tùy chọn theo phiên, không cần bật để làm bài. Game lấy revision hiện tại, kiểm checkpoint của phiên chơi rồi gửi bản V3. Khi người chơi đăng nhập cùng account ở nơi khác, **TIẾP TỤC** dùng bản cloud nếu thiết bị chưa có checkpoint cục bộ hợp lệ; **Chơi tiếp từ đám mây** luôn cho phép chọn bản cloud riêng. Cả hai đưa checkpoint vào cơ chế replay sẵn có. Game khách vẫn tiếp tục từ localStorage và không cần gọi API cloud.

## 2.6 Nền tảng hiện tại

Workspace pnpm gồm game Vite tại **apps/game**, landing riêng và gói TypeScript dùng chung. V2 mở Chapter 1 ở căn phòng của Alex; có thể tiếp tục công việc luận văn và các hoạt động của chương. Game chấm gameplay theo reducer có thể replay, không đặt logic ở Lambda. Backend chỉ xác nhận dữ liệu trước khi lưu; không chạy mô phỏng 3D hay sao lưu đa vùng. Bản nguồn tái lập của Workshop là **2e7c2fb**.

## 2.7 Kiến trúc triển khai

| Thành phần | Vai trò trong demo |
| --- | --- |
| Vercel | Phục vụ frontend V2 trên HTTPS; không giữ checkpoint. |
| Cognito Lite | Danh tính và access token; demo cho tự đăng ký kèm xác minh email, sandbox mới mặc định dùng admin tạo account. |
| API Gateway HTTP API | GET, PUT, DELETE /v1/save; JWT issuer/audience/scope, giới hạn request và CORS theo origin. |
| Lambda Node.js 22 | Kiểm save V3/replay; dùng JWT sub để chọn slot; chuyển tiếp thao tác ghi/xóa theo revision. |
| DynamoDB on-demand | Một slot mỗi sub, đọc nhất quán, ghi có điều kiện. |
| IAM, CloudWatch Logs | Role Lambda chỉ dùng đúng bảng/log group, log giữ 7 ngày. |
| AWS SAM/CloudFormation | Đóng gói và dựng stack tại Singapore. S3 chỉ làm staging cho gói Lambda. |

**Luồng:** game HTTPS → Cognito cấp token → API Gateway kiểm quyền → Lambda xử lý theo sub → DynamoDB. Bản demo **không** có CloudFront phân phối game, thu thập analytics hay API AI. [Kiến trúc của Workshop](../5-workshop/5.4-architecture/).

## 2.8 Bảo mật và rủi ro

- Code flow + PKCE; lấy token ở Cognito và kiểm scope trên cả ba route. Không lưu secret trong Vite.
- CORS theo origin chính xác và không dùng làm cơ chế thay cho JWT. Không nhận account ID từ request để chọn slot.
- Một checkpoint tối đa 50 KiB, version V3 tương thích; ghi/xóa chỉ với revision khớp. Lỗi hoặc xung đột không tự ghi đè.
- Tài khoản demo và luận văn dùng dữ liệu giả. Checkpoint không được ghi ra log; schema có thể mang nội dung người chơi đã nhập nên thao tác upload có xác nhận.
- Nếu backend lỗi, game vẫn có chế độ guest và lưu local. Dọn theo quyền sandbox; không xóa stack demo trước khi chấm.

## 2.9 Dự toán chi phí

[Phép tính và đơn giá Singapore](../5-workshop/5.11-monitoring-and-cost/) cho 20 người dùng thử, 1.500 yêu cầu ứng dụng và tối đa 3.000 yêu cầu HTTP khi tính CORS, cho kết quả mô hình khoảng **0,0218 USD/tháng**. Tổng dùng đơn giá công bố trước các miễn phí/tín dụng khác, với Cognito Lite trong lượng MAU trực tiếp được bao gồm nếu đủ điều kiện. Đây là **dự toán**, không phải chi phí phát sinh. Không tính Vercel, thuế, dữ liệu ra Internet vượt hạn mức gộp, alarm tùy chọn hoặc dịch vụ ngoài phạm vi lab. AWS Budget là cảnh báo tùy chọn, không phải hạn mức cứng.

[Bản dự toán đã lưu trên AWS Pricing Calculator](https://calculator.aws/#/estimate?id=0e0587cd334e3c2d6497d2ff1ce88f8f9cb22791) hiển thị 0,02 USD/tháng cho năm hạng mục có đơn giá; xem Workshop để đối chiếu phạm vi và cách làm tròn.

## 2.10 Kế hoạch và thời gian thực hiện

Đây là **lịch dự kiến của Proposal** trong kỳ thực tập FCAJ, không phải nhật ký thực hiện hay ngày nghiệm thu thực tế.

| Thời gian dự kiến | Công việc | Đầu ra dự kiến |
| --- | --- | --- |
| 12–23/10/2026 | Xác định bài toán lưu tiến trình giữa các trình duyệt và khảo sát lựa chọn AWS. | Phạm vi lab, yêu cầu kỹ thuật và quy tắc dữ liệu thử. |
| 02–13/11/2026 | Thiết kế luồng đăng nhập, đọc/ghi checkpoint và phân quyền theo tài khoản. | Sơ đồ kiến trúc sơ bộ, hợp đồng API và kế hoạch kiểm thử. |
| 23/11–04/12/2026 | Chuẩn bị tích hợp web game và triển khai thử hạ tầng trong sandbox. | Bản demo tích hợp, mẫu SAM và hướng dẫn cấu hình. |
| 07–11/12/2026 | Kiểm tra đăng nhập, lưu/khôi phục, cách ly tài khoản và theo dõi trên CloudWatch. | Kịch bản nghiệm thu, kết quả kiểm thử cần thu thập và dự toán. |
| 14–18/12/2026 | Hoàn thiện tài liệu song ngữ, đối chiếu sơ đồ với demo và chuẩn bị minh chứng nộp. | Workshop, bộ minh chứng và tóm tắt dự án. |

Các ngày triển khai, phép đo và kết quả **thực tế** được ghi riêng tại [Kết quả và minh chứng](../5-workshop/5.15-results/).

## 2.11 Kết quả kỳ vọng

Người thực hành triển khai lại được stack, xác định chức năng của mỗi service, kiểm tra kho lưu theo tài khoản và mô tả được cách tiếp tục trò chơi sau khi đổi trình duyệt. Người xem phân biệt giữa kết quả quan sát, kiểm thử mô phỏng và dự toán chi phí.

## 2.12 Tài liệu tham khảo

- [Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Repo `scam-maze-v2`, mốc 2e7c2fb](https://github.com/teehihi/scam-maze-v2/tree/2e7c2fb31b91504298e6a9995f9a1eec53588d45) · [Hướng dẫn Workshop](../5-workshop/).
- [Cognito OAuth authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) · [API Gateway JWT](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [Biểu thức điều kiện DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) · [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html).
