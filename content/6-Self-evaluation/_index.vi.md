---
title: "Tự đánh giá"
weight: 6
chapter: false
pre: " <b> 6. </b> "
---

Qua kỳ thực tập, em đã tự triển khai được một API trên AWS, viết tài liệu để người khác làm lại và kiểm tra luồng lưu tiến trình trong SCAMMAZE. Phần em vẫn cần luyện thêm là đo hiệu quả của thay đổi và theo dõi hệ thống sau khi đưa lên chạy.

<div class="self-evaluation-table" role="region" aria-label="Bảng tự đánh giá" tabindex="0">

| Tiêu chí | Tự đánh giá | Việc đã làm và minh chứng |
| --- | --- | --- |
| Kiến thức chuyên môn | Tốt | Triển khai Product Catalog bằng AWS SAM với Lambda (Python), API Gateway, DynamoDB và IAM. Thử yêu cầu hợp lệ, dữ liệu sai và mã sản phẩm không tồn tại; đối chiếu phản hồi với log và dữ liệu. [Cách triển khai và kết quả Tuần 6](../1-worklog/1.6-week6/) |
| Nghiên cứu và tự học | Tốt | Trong bài xử lý ảnh, phát hiện Lambda có thể tự gọi lại nếu ghi kết quả vào vùng S3 đang theo dõi. Tách đầu vào và đầu ra, rà bộ lọc sự kiện rồi thử lại với tệp hợp lệ và tệp lỗi. [Bài lab và hình minh chứng Tuần 5](../1-worklog/1.5-week5/) |
| Tính chủ động | Tốt | Chuyển các bước kiểm tra, build và triển khai Product Catalog từ CloudShell sang GitHub Actions. Dùng OIDC để workflow lấy quyền AWS ngắn hạn, không lưu khóa truy cập dài hạn. [Minh chứng workflow và OIDC Tuần 7](../1-worklog/1.7-week7/) |
| Kỷ luật và trách nhiệm | Tốt | Ghi lại các ca lỗi của bài xử lý ảnh. Sau khi thử xong, dọn dữ liệu và tài nguyên tạm rồi kiểm tra lại phần chi phí. [Nhật ký kiểm thử và dọn tài nguyên Tuần 5](../1-worklog/1.5-week5/) |
| Giao tiếp | Tốt | Viết bài về CloudWatch cho AWS Study Group VN. Dùng tình huống API trả lỗi để chỉ cách xem chỉ số Lambda, đọc log và xác định khi nào cần cảnh báo qua SNS. [Bài viết và minh chứng đăng bài](../3-blogsposted/3.1-blog1/) |
| Làm việc nhóm | Tốt | Phối hợp với Men Le và Khanh-glitch để tích hợp cảnh xe buýt, tuyến 06 và nhiệm vụ giao kiện hàng vào Chương 1. Thống nhất cách tính tiền vé và thời gian đi xe khi ghép các phần. [Tích hợp cảnh xe buýt](https://github.com/teehihi/scam-maze/commit/280845e7e488a3083411bbec88a44d30e8d6144a) · [Tích hợp Chương 1](https://github.com/teehihi/scam-maze/commit/27c743b4ed4ac38a1083b955aec38b0288438726) |
| Giải quyết vấn đề | Tốt | Giảm số lần HUD cập nhật khi xoay camera. Tách cập nhật vị trí mỗi khung hình khỏi React và giữ phần hiển thị khoảng cách theo mét. [Commit tối ưu HUD](https://github.com/teehihi/scam-maze/commit/980732a767c1f150d6508a693c06076018dd7d94) |
| Đóng góp cho workshop | Tốt | Viết hướng dẫn chạy SCAMMAZE, thử sao lưu và khôi phục checkpoint trên AWS. Bổ sung trạng thái xe buýt cho bài kiểm thử và kiểm tra hành trình trên trình duyệt. [Kiểm thử của Workshop](../5-workshop/5.12-testing/) · [Kiểm chứng hành trình xe buýt](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787) |
| Quản lý thời gian | Tốt | Chia công việc theo các mốc trong nhật ký: thử API ở tuần 4, triển khai Product Catalog ở tuần 6 và tự động hóa ở tuần 7. [Nhật ký thực tập](../1-worklog/) |

</div>

## Điểm mạnh

Khi API trả lỗi, em thường lần từ phản hồi đến Lambda, dữ liệu và log trước khi sửa. Với SCAMMAZE, em cũng áp dụng cách đó: xác định phần giao diện nào cập nhật thừa, sửa đúng chỗ rồi ghi lại cách kiểm tra.

## Điểm cần cải thiện

Em cần đo trước và sau khi tối ưu game, trên cùng máy và cùng tuyến chơi. Với phần AWS, em muốn thử kỹ hơn tình huống hai thiết bị cùng lưu và so chi phí thực tế với dự toán sau một thời gian chạy.
