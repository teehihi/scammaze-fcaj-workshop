---
title: "Tự đánh giá"
weight: 6
chapter: false
pre: " <b> 6. </b> "
---

Tôi thực hiện báo cáo thực tập và tài liệu workshop theo hình thức cá nhân. Phần tự đánh giá dựa trên các bài lab AWS đã ghi trong nhật ký, bài viết CloudWatch tôi đã đăng và phần đóng góp của tôi trong kho mã chung SCAMMAZE.

| Tiêu chí | Tự đánh giá | Nhận xét |
| --- | --- | --- |
| Kiến thức chuyên môn | Tốt | Tôi thiết kế và triển khai Product Catalog API dưới dạng bài lab serverless. Tôi viết hàm Lambda bằng Python cho các thao tác CRUD, khai báo API Gateway, DynamoDB và vai trò IAM bằng AWS SAM, rồi kiểm tra tài nguyên CloudFormation tạo ra. Sau khi triển khai, tôi thử CRUD, dữ liệu đầu vào sai và bản ghi không tồn tại, đồng thời đối chiếu phản hồi API với dữ liệu DynamoDB và log CloudWatch. [Cách triển khai và kết quả Tuần 6](../1-worklog/1.6-week6/) |
| Nghiên cứu và tự học | Tốt | Trong lab xử lý ảnh, tôi lần theo luồng từ lúc tải ảnh lên S3, kích hoạt Lambda đến lúc kết quả JSON được ghi về S3. Tôi tìm hiểu cách bộ lọc sự kiện và việc tách đường dẫn đầu vào, đầu ra ảnh hưởng đến nguy cơ hàm bị kích hoạt lặp. Tôi cũng rà quyền S3 của vai trò thực thi và đối chiếu kết quả thử tệp hợp lệ, tệp sai với dữ liệu đầu ra và CloudWatch. [Bài lab và hình minh chứng Tuần 5](../1-worklog/1.5-week5/) |
| Tính chủ động | Tốt | Sau lần triển khai Product Catalog API bằng CloudShell, tôi xây dựng quy trình GitHub Actions để tự động kiểm tra cú pháp Python, xác thực SAM template, build và triển khai. Tôi cấu hình GitHub OIDC với vai trò IAM để workflow dùng thông tin xác thực AWS ngắn hạn. Nhờ đó, tôi có thể lặp lại và kiểm tra từng bước từ lúc thay đổi mã đến lúc API được cập nhật. [Minh chứng workflow và OIDC Tuần 7](../1-worklog/1.7-week7/) |
| Kỷ luật và trách nhiệm | Tốt | Sau khi kiểm thử lab xử lý ảnh, tôi ghi lại các trường hợp lỗi và kết quả giám sát, rồi dọn đối tượng và tài nguyên S3 tạm cùng cấu hình sự kiện và quyền IAM liên quan. Tôi kiểm tra lại tài nguyên còn tồn tại và thông tin billing để giảm nguy cơ phát sinh phí sau buổi lab. [Nhật ký kiểm thử và dọn tài nguyên Tuần 5](../1-worklog/1.5-week5/) |
| Giao tiếp | Tốt | Tôi đăng bài Amazon CloudWatch trên AWS Study Group VN để giải thích cách điều tra lỗi serverless. Tôi dùng luồng xử lý của một API minh họa để chỉ ra khi nào cần đối chiếu lỗi API Gateway với metric Lambda, dùng log để tìm nguyên nhân và chuyển cảnh báo CloudWatch qua SNS. [Bài viết và minh chứng đăng bài](../3-blogsposted/3.1-blog1/) |
| Làm việc nhóm | Tốt | Tôi tích hợp cảnh xe buýt do Men Le dựng lại vào `/testbus` và tận dụng tài nguyên 3D đã tối ưu của game. Tôi cùng Khanh-glitch tích hợp Chợ Lớn, tuyến xe buýt 06 và nhiệm vụ giao kiện hàng tùy chọn vào Chương 1. Phần tích hợp giữ các tình tiết phỏng vấn và gặp Chú Long, đồng thời dùng một cơ chế chung để tính tiền vé và thời gian di chuyển. [Tích hợp cảnh xe buýt](https://github.com/teehihi/scam-maze/commit/280845e7e488a3083411bbec88a44d30e8d6144a) · [Tích hợp Chương 1](https://github.com/teehihi/scam-maze/commit/27c743b4ed4ac38a1083b955aec38b0288438726) |
| Giải quyết vấn đề | Tốt | Tôi xác định hai nguồn cập nhật khiến HUD Chương 1 render liên tục khi xoay camera. Gợi ý tương tác thay đổi theo camera, còn vị trí dấu nhiệm vụ được lưu trong React state. Tôi dùng `React.memo` cho lớp HUD và chuyển phần cập nhật vị trí theo từng khung hình sang DOM. Bộ theo dõi nhiệm vụ chỉ giữ khoảng cách đã làm tròn theo mét. [Commit tối ưu HUD](https://github.com/teehihi/scam-maze/commit/980732a767c1f150d6508a693c06076018dd7d94) |
| Đóng góp cho workshop | Tốt | Tôi viết hướng dẫn chạy và kiểm thử frontend SCAMMAZE, đồng thời xác định các bước xác minh cho phương án tích hợp AWS. Trong kho mã game, tôi bổ sung trạng thái HUD của `/testbus` để bài kiểm thử đầu cuối đọc được và sửa lỗi khiến bước build TypeScript thất bại. Commit ghi lại lượt kiểm thử trên trình duyệt từ lúc lên xe, trả vé 7.000 đồng, ngồi và di chuyển đến khi xuống xe tại Chợ Lớn. [Kiểm thử của Workshop](../5-workshop/5.12-testing/) · [Kiểm chứng hành trình xe buýt](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787) |
| Quản lý thời gian | Tốt | Tôi chia công việc thành các mốc có kết quả kiểm tra được. Tuần 4 tôi xác minh API quản lý công việc, Tuần 6 triển khai và kiểm thử lab Product Catalog, rồi Tuần 7 tự động hóa quy trình triển khai. 39 mục nhật ký theo ngày đến hết Tuần 8 giúp tôi đối chiếu mục tiêu, việc thực hiện và minh chứng của từng tuần. [Daily Worklog](../1-worklog/) |

## Điểm mạnh

Điểm mạnh của tôi là theo sát một tính năng từ lúc viết mã đến lúc chạy và kiểm chứng. Với AWS, tôi có thể lần theo một yêu cầu từ API qua Lambda đến dữ liệu và nhật ký. Với game trên trình duyệt, tôi có thể xác định phần nào thay đổi theo từng khung hình, giảm công việc React phải lặp lại và cung cấp trạng thái để kiểm thử. Tôi ghi lại cách làm và minh chứng để có thể tái hiện kết quả và giải thích các quyết định kỹ thuật.

## Điểm cần cải thiện

Tôi muốn định lượng rõ hơn hiệu quả của các quyết định kỹ thuật. Khi tối ưu kết xuất, tôi sẽ đo thời gian khung hình trước và sau trên cùng thiết bị và cùng hành trình trong game. Với phương án triển khai SCAMMAZE trên AWS, tôi muốn đặt tiêu chí đạt cho việc cách ly dữ liệu giữa tài khoản, rollback và độ trễ API, rồi so sánh mức sử dụng tài nguyên quan sát được với dự toán chi phí sau khi chạy lab.
