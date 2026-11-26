---
title: "Đề xuất dự án"
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

## 2.1 Giới thiệu

SCAMMAZE là game mô phỏng cốt truyện 3D góc nhìn thứ nhất giúp người chơi nhận biết và ứng phó với kỹ thuật thao túng tâm lý. Khu phố và căn hộ hư cấu đặt các manh mối, sinh hoạt thường ngày và thông điệp đáng ngờ trong cùng một môi trường. Đề xuất bổ sung phương án phân phối trò chơi và đồng bộ tiến độ tự chọn trên AWS.

## 2.2 Vấn đề cần giải quyết

Một vụ lừa đảo có thể diễn ra qua nhiều lần liên hệ. Cuộc gọi khẩn cấp tạo áp lực, sau đó lời đề nghị hỗ trợ có thể tiếp tục dẫn dắt nạn nhân. Tài liệu đọc giúp nhận biết dấu hiệu, nhưng người học ít có cơ hội thực hành xác minh giữa tình huống bất ngờ. Trò chơi biến quy trình xác minh thành các thao tác có thể luyện tập và nhìn lại trong môi trường an toàn.

## 2.3 Đối tượng sử dụng

Đối tượng chính là sinh viên và người trẻ, đồng thời phù hợp với người dùng Internet tại Việt Nam và các nước khác. Giảng viên và người tổ chức đào tạo có thể dùng chương song ngữ làm bài tập có hướng dẫn rồi thảo luận. Tài khoản là lựa chọn bổ sung để người học có thể trải nghiệm với tư cách khách.

## 2.4 Mục tiêu

- **Giáo dục.** Luyện dừng lại khi bị gây áp lực, đối chiếu thông tin số với bằng chứng độc lập và chọn kênh xác minh phù hợp. Dùng phần tổng kết để giải thích quyết định và chứng cứ.
- **Sản phẩm.** Duy trì hành trình điều tra 3D, tương tác song ngữ, lựa chọn có hệ quả và khả năng tiếp tục tiến độ. Chế độ khách vẫn hoạt động khi lớp đám mây gặp sự cố.
- **Kỹ thuật đám mây.** Phân phối bản dựng có phiên bản qua HTTPS, cô lập dữ liệu người dùng và tái lập lab bằng hạ tầng dưới dạng mã, giám sát, cảnh báo chi phí và minh chứng dọn dẹp.

## 2.5 Giải pháp đề xuất

Người chơi khám phá, gặp một liên hệ đáng ngờ, xem lịch sử thiết bị hoặc manh mối vật lý, đưa ra quyết định rồi xem lại dòng thời gian. Chương 1, *The Urgent Call*, tái hiện cuộc gọi giả danh bộ phận an ninh ngân hàng và một hành vi lừa đảo tiếp theo được ngụy trang dưới dạng trợ giúp. Chứng cứ và suy luận dẫn tới các nhánh kết cục và phần phân tích cuối chương. Đồng bộ đám mây dự kiến giới hạn ở mốc tiến độ. Phân tích học tập bắt đầu với danh sách nhỏ các sự kiện cho phép và số liệu tổng hợp sau khi rà soát quyền riêng tư.

## 2.6 Kiến trúc sản phẩm hiện tại

**IMPLEMENTED.** Workspace pnpm có trang giới thiệu React/Vite (`apps/landing`), game React/Vite riêng (`apps/game`) và kiểu TypeScript dùng chung (`packages/shared-types`). Three.js, React Three Fiber và Drei dựng cảnh. React hiển thị giao diện tương tác, còn i18next quản lý chuỗi tiếng Anh và tiếng Việt. Reducer TypeScript xử lý hành động hợp lệ theo quy tắc xác định độc lập với khâu dựng cảnh.

Chương 1 bắt đầu bằng **New Game**, qua đoạn mở đầu ở khu phố rồi vào căn hộ. Lớp lưu tiến độ dùng `localStorage` của trình duyệt. Gói v3 chứa phiên bản nội dung và lịch sử hành động giới hạn. **Continue** khôi phục checkpoint tương thích bằng kiểm tra và phát lại hành động. Tiến độ gắn với origin của trình duyệt. Xác thực, đồng bộ thiết bị và phân tích tập trung ở trạng thái **PLANNED**.

## 2.7 Kiến trúc AWS đề xuất

| Thành phần | Vai trò dự kiến |
| --- | --- |
| Amazon S3 và Amazon CloudFront | Lưu tệp có phiên bản trong S3 riêng tư và phân phối qua HTTPS bằng CloudFront với Origin Access Control. |
| Amazon Cognito | Đăng nhập qua user pool và cấp access token cho tính năng đám mây tự chọn. |
| Amazon API Gateway và AWS Lambda | Xác thực, giới hạn lưu lượng HTTP API và gọi hàm đọc, ghi checkpoint hoặc nhận mốc học tập hợp lệ. |
| Amazon DynamoDB | Đánh giá chế độ on-demand, khóa theo danh tính đã xác thực và ghi có điều kiện để tránh ghi đè âm thầm. |
| Amazon CloudWatch và AWS Budgets | Theo dõi lỗi, độ trễ và giới hạn lưu lượng, đặt hạn giữ log và cảnh báo chi phí thực tế hoặc dự báo. |
| AWS IAM và AWS SAM | Giới hạn quyền triển khai, quyền lúc chạy và quản lý phiên bản cấu hình trong kho SCAMMAZE. |

Game tải từ CloudFront và xử lý quyết định trong trình duyệt. Người đã đăng nhập có thể tải hoặc đồng bộ checkpoint qua API Gateway. Lambda kiểm tra yêu cầu và tạo khóa dữ liệu từ token đã xác thực trước khi truy cập DynamoDB. Lỗi phân phối và lỗi đồng bộ có hướng khôi phục riêng.

## 2.8 Bảo mật và rủi ro

- Giới hạn quyền truy cập S3 theo distribution CloudFront. Bắt buộc HTTPS, giới hạn CORS theo origin ứng dụng và dùng luồng authorization code với PKCE cho trình duyệt.
- Bắt buộc scope của route và access token. Kiểm tra tổ chức cấp token, audience hoặc client ID và hạn dùng. Dùng subject đã xác thực để xác định chủ sở hữu và kiểm thử bằng hai tài khoản độc lập.
- Dùng IAM role giới hạn quyền, kiểm tra cấu trúc và kích thước checkpoint, ghi theo revision có điều kiện, mã hóa dữ liệu lưu trữ và đặt hạn giữ log ngắn. Loại token, thông tin liên hệ và nội dung request khỏi log.
- Giữ tiến độ cục bộ nếu đồng bộ lỗi hoặc xung đột phiên bản. Đo dung lượng tài nguyên 3D, cache tệp có hash và kiểm tra truy cập trực tiếp cùng tệp thiếu trước khi phát hành.

## 2.9 Dự toán chi phí

**PLANNED.** [Dự toán FinOps gốc](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/finops/COST_ESTIMATION.md) mô hình hóa ba tháng tại Singapore (`ap-southeast-1`). Kịch bản thận trọng cho tháng giữa giả định 300 người dùng hoạt động, 1.200 phiên, 300.000 request API, 5 GB S3, 2 GB DynamoDB và 15 GB lưu lượng CDN. Đây là đầu vào dự toán. Gameplay chạy cục bộ có thể giảm đáng kể số request API.

| Dịch vụ / hạng mục AWS | Tháng 1 | Tháng 2 | Tháng 3 | Tổng (USD) |
| --- | ---: | ---: | ---: | ---: |
| AWS Lambda | 0.34 | 0.57 | 0.80 | 1.71 |
| API Gateway HTTP API | 0.18 | 0.30 | 0.42 | 0.90 |
| DynamoDB On-Demand | 0.59 | 0.84 | 1.09 | 2.52 |
| Amazon S3 Standard | 0.14 | 0.17 | 0.20 | 0.51 |
| Lưu lượng ra CloudFront | 1.09 | 1.82 | 2.55 | 5.46 |
| CloudWatch Logs & Metrics | 2.91 | 2.91 | 2.91 | 8.73 |
| Amazon Cognito | 0.00 | 0.00 | 0.00 | 0.00 |
| Truyền dữ liệu AWS khác | 0.27 | 0.45 | 0.63 | 1.35 |
| Dự phòng và kiểm thử | 3.00 | 2.50 | 2.00 | 7.50 |
| **Tổng** | **8.52** | **9.56** | **10.60** | **28.68** |

Tổng gồm **$21.18** chi phí dịch vụ ước tính và **$7.50** dự phòng. Với giả định tín dụng khuyến mãi $200 của dự án, số dư dự kiến là $171.32. Cần kiểm tra điều kiện, hạn dùng, gói Cognito, dung lượng log và lưu lượng ra trên tài khoản dự kiến. Chi phí tên miền, DNS, thuế và AI tùy chọn nằm ngoài đường cơ sở. Chi phí thực tế ở trạng thái **EVIDENCE REQUIRED** sau khi triển khai.

- Liên kết dự toán [AWS Pricing Calculator](https://calculator.aws/) — [EVIDENCE REQUIRED: URL chia sẻ]
- Ảnh chụp dự toán — [EVIDENCE REQUIRED: Thông số từng dịch vụ và tổng chi phí]

## 2.10 Lộ trình triển khai

| Giai đoạn | Trạng thái và tiêu chí hoàn tất |
| --- | --- |
| Game hiện tại | **IMPLEMENTED** — Chương 1, logic cốt truyện xác định, giao diện song ngữ và lưu cục bộ. Dùng phiên bản mã nguồn và các bước kiểm tra tái lập. |
| Website workshop | **IMPLEMENTED** — Tài liệu Hugo song ngữ, quy trình kiểm tra và phát hành. Việc xuất bản qua Pages cần xác nhận riêng. |
| Backend AWS | **PLANNED** — Chốt hợp đồng lưu tiến độ, kiểu truy cập dữ liệu và quyền. Triển khai trong kho dự án nguồn. |
| Tích hợp | **PLANNED** — Kết nối đăng nhập và đồng bộ theo mốc, giữ chơi với tư cách khách và xử lý xung đột. |
| Kiểm thử và triển khai | **PLANNED** — Triển khai lab nhỏ, kiểm tra phân phối, cô lập dữ liệu và cảnh báo rồi thu thập minh chứng đã ẩn thông tin. |
| Kiểm chứng cuối cùng | **PLANNED** — Đối chiếu chi phí đo được, xác nhận dọn dẹp, hoàn thiện sơ đồ tự vẽ và hồ sơ nộp. |

[PERSONAL INPUT REQUIRED: Ngày rà soát, người phụ trách từng mốc và ngày dự kiến nộp]

## 2.11 Kết quả kỳ vọng

Người học có thể giải thích vì sao một thông tin đáng ngờ và cách xác minh qua kênh độc lập. Người thực hành workshop có thể giải thích ranh giới trình duyệt và đám mây, tái lập triển khai, chứng minh cô lập dữ liệu và đối chiếu lưu lượng, chi phí thực tế với giả định. Sử dụng phần tổng kết và ma trận kiểm thử để đánh giá khi có kết quả đã xác minh.

## 2.12 Tài liệu tham khảo

- SCAMMAZE [tổng quan sản phẩm và gameplay](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/README.md), [định vị sản phẩm](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/product/PRODUCT_POSITIONING.md) và [ghi chú quy hoạch kiến trúc](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/docs/architecture/OVERVIEW.md).
- [Reducer xử lý cốt truyện](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/reducer.ts) và [lớp lưu tiến độ cục bộ](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts).
- [Kiểm soát truy cập origin CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html), [Xác thực JWT trên API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html), [Endpoint xác thực Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) và [Biểu thức điều kiện DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html).
- [AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html), [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) và [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
