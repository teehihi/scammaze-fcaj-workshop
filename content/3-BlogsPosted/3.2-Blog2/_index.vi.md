---
title: "Lưu trữ ứng dụng web 3D bằng Amazon S3 và CloudFront"
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
menuTitle: "Bài viết 2"
---

{{% notice warning %}}
Trạng thái: DRAFT — Chưa xuất bản
{{% /notice %}}

- Đường dẫn bài viết — [EVIDENCE REQUIRED: URL bài đã đăng]
- Ngày xuất bản — [EVIDENCE REQUIRED: Ngày đăng thực tế]
- Liên kết AWS Study Group — [EVIDENCE REQUIRED: URL bài trong nhóm]
- Ảnh minh chứng — [EVIDENCE REQUIRED: Ảnh công bố được phép chia sẻ]


## Giới thiệu và vấn đề

Game SCAMMAZE phân phối JavaScript, texture, mô hình 3D và âm thanh. Lần tải đầu nặng và HTML cũ trong cache có thể làm ứng dụng chậm hoặc trộn tệp giữa các phiên bản. Game nhận diện tuyến như `/khupho`, nên mở trực tiếp và tải lại cần quy tắc lưu trữ rõ ràng.

## Khái niệm kỹ thuật và kiến trúc đề xuất

**PLANNED.** Dựng game bằng Vite và chuẩn bị bản dựng ở gốc distribution CloudFront riêng. Dùng endpoint REST của bucket S3 riêng tư với Origin Access Control có chữ ký. CloudFront nén nội dung đủ điều kiện và cache bundle có hash. Đặt hạn cache ngắn cho HTML chính và chọn hạn cho mô hình hoặc âm thanh theo chính sách phiên bản.

## Triển khai, bảo mật và chi phí

Thử quy tắc chuyển các tuyến trang đã biết tới `index.html`. Phân biệt yêu cầu cho mô hình, âm thanh hoặc mã bị thiếu với phản hồi HTML hợp lệ. Tải tệp mới trước khi đổi điểm vào. Giữ tệp cũ để quay lui và kiểm tra MIME cùng header cache. Chặn truy cập S3 công khai và bắt buộc HTTPS phía người dùng.

Ước tính byte truyền mỗi phiên, tỷ lệ cache hit, request S3 và phí request distribution. Các lần tải lại nên dùng tài nguyên trong cache. Kiểm tra tác động chi phí và cache khi invalidation hoặc quay lui trước khi chọn chính sách.

## Kết quả học tập

Người đọc có thể phân biệt tuyến trang với đối tượng tĩnh, giải thích lý do OAC dùng endpoint REST của S3 và kiểm tra cache trên bản phát hành thực tế.

## Tài liệu tham khảo

- [Game Vite configuration](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/vite.config.ts)
- [CloudFront OAC](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [CloudFront pricing](https://aws.amazon.com/cloudfront/pricing/)
