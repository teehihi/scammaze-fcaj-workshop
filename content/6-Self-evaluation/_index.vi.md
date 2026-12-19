---
title: "Tự đánh giá"
weight: 6
chapter: false
pre: " <b> 6. </b> "
---

Nhìn lại kỳ thực tập, tôi thấy mình tiến bộ nhất ở chỗ không còn dừng lại khi code chạy được. Qua các bài lab AWS và phần việc trong SCAMMAZE, tôi tập cách kiểm tra kết quả, tìm nguyên nhân khi có lỗi và ghi lại cách làm để người khác có thể thử lại.

<div class="self-evaluation-table" role="region" aria-label="Bảng tự đánh giá" tabindex="0">

| Tiêu chí | Tự đánh giá | Nhận xét |
| --- | --- | --- |
| Kiến thức chuyên môn | Tốt | Ở bài Product Catalog, tôi viết Lambda bằng Python rồi dùng AWS SAM để triển khai API Gateway, DynamoDB và quyền IAM. Sau khi chạy được, tôi thử cả yêu cầu hợp lệ, dữ liệu sai và mã sản phẩm không tồn tại. Tôi đối chiếu phản hồi API với dữ liệu trong bảng và log để biết lỗi nằm ở đâu. [Cách triển khai và kết quả Tuần 6](../1-worklog/1.6-week6/) |
| Nghiên cứu và tự học | Tốt | Khi làm bài xử lý ảnh, tôi để ý rằng nếu Lambda ghi kết quả vào đúng chỗ đang theo dõi trên S3, hàm có thể bị gọi lại. Tôi tách thư mục ảnh đầu vào và kết quả, rà bộ lọc sự kiện và quyền S3, rồi thử lại với cả tệp hợp lệ lẫn tệp lỗi. [Bài lab và hình minh chứng Tuần 5](../1-worklog/1.5-week5/) |
| Tính chủ động | Tốt | Lần đầu tôi triển khai Product Catalog bằng CloudShell. Sau đó tôi đưa các bước kiểm tra Python, xác thực mẫu SAM, build và triển khai vào GitHub Actions. Tôi dùng OIDC để workflow lấy quyền AWS ngắn hạn thay vì phải lưu khóa truy cập. [Minh chứng workflow và OIDC Tuần 7](../1-worklog/1.7-week7/) |
| Kỷ luật và trách nhiệm | Tốt | Sau bài xử lý ảnh, tôi ghi lại những ca lỗi đã gặp rồi dọn tệp thử, tài nguyên S3 tạm, cấu hình sự kiện và quyền liên quan. Trước khi rời bài lab, tôi kiểm tra lại tài nguyên và trang chi phí để tránh bỏ sót thứ vẫn còn chạy. [Nhật ký kiểm thử và dọn tài nguyên Tuần 5](../1-worklog/1.5-week5/) |
| Giao tiếp | Tốt | Khi viết bài CloudWatch cho AWS Study Group VN, tôi dùng một API làm ví dụ: nếu API Gateway báo lỗi, nên nhìn chỉ số Lambda lúc nào, mở log ở đâu và khi nào cần gửi cảnh báo qua SNS. Cách giải thích theo một tình huống cụ thể dễ theo dõi hơn liệt kê từng dịch vụ. [Bài viết và minh chứng đăng bài](../3-blogsposted/3.1-blog1/) |
| Làm việc nhóm | Tốt | Tôi nối cảnh xe buýt do Men Le dựng vào bản thử và dùng lại các tài nguyên 3D sẵn có. Tôi cũng phối hợp với Khanh-glitch để đưa Chợ Lớn, tuyến 06 và nhiệm vụ giao kiện hàng vào Chương 1. Khi ghép các phần, nhóm giữ mạch phỏng vấn và cuộc gặp Chú Long, đồng thời dùng chung cách tính tiền vé và thời gian đi xe. [Tích hợp cảnh xe buýt](https://github.com/teehihi/scam-maze/commit/280845e7e488a3083411bbec88a44d30e8d6144a) · [Tích hợp Chương 1](https://github.com/teehihi/scam-maze/commit/27c743b4ed4ac38a1083b955aec38b0288438726) |
| Giải quyết vấn đề | Tốt | Khi xoay camera, tôi thấy HUD bị vẽ lại liên tục vì cả gợi ý tương tác lẫn dấu nhiệm vụ đều thay đổi. Tôi dùng `React.memo` cho HUD, chuyển phần cập nhật vị trí mỗi khung hình sang DOM và chỉ lưu khoảng cách theo mét trong React. [Commit tối ưu HUD](https://github.com/teehihi/scam-maze/commit/980732a767c1f150d6508a693c06076018dd7d94) |
| Đóng góp cho workshop | Tốt | Tôi viết hướng dẫn chạy SCAMMAZE và kiểm tra luồng sao lưu, khôi phục checkpoint trên AWS. Trong game, tôi bổ sung trạng thái xe buýt để bài kiểm thử đọc được, sửa lỗi build TypeScript và kiểm tra trên trình duyệt từ lúc lên xe, trả 7.000 đồng đến lúc xuống ở Chợ Lớn. [Kiểm thử của Workshop](../5-workshop/5.12-testing/) · [Kiểm chứng hành trình xe buýt](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787) |
| Quản lý thời gian | Tốt | Tôi chia việc thành từng mốc có thể kiểm tra: thử API quản lý công việc ở tuần 4, triển khai Product Catalog ở tuần 6, rồi tự động hóa ở tuần 7. Nhật ký giúp tôi nhìn lại việc nào đã xong và việc nào còn cần kiểm tra tiếp. [Daily Worklog](../1-worklog/) |

</div>

## Điểm mạnh

Tôi có thói quen lần theo cả đường đi của một lỗi thay vì chỉ sửa chỗ nhìn thấy lỗi. Với AWS, tôi lần từ phản hồi API đến Lambda, dữ liệu và log. Với SCAMMAZE, tôi tìm phần nào đang cập nhật quá thường xuyên rồi mới quyết định sửa ở React hay ở lớp hiển thị. Tôi ghi lại cách kiểm tra để sau này còn đối chiếu được.

## Điểm cần cải thiện

Tôi cần đo kết quả đều hơn trước khi kết luận một thay đổi có hiệu quả. Với game, tôi muốn đo trước và sau trên cùng máy, đi cùng một tuyến. Với phần AWS, tôi sẽ đặt tiêu chí rõ cho việc tách bản lưu giữa các tài khoản, khả năng quay lại bản trước và thời gian phản hồi. Sau khi chạy thử, tôi sẽ so mức sử dụng thực tế với dự toán.
