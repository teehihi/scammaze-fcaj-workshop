---
title: "Nhật ký tuần 9"
weight: 9
chapter: false
pre: " <b> 1.9. </b> "
---

**Khoảng thời gian:** 23–27/11/2026

## Mục tiêu

- Tiếp tục phát triển Chương 1 của SCAMMAZE, nhất là các tình huống ngoài đường và tuyến xe buýt số 06.
- Tìm hiểu cách tách phần tải tài nguyên 3D khỏi phần lưu tiến trình để chọn mô hình AWS phù hợp cho Workshop.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="23/11/2026" topic="Xem lại kiến trúc của game" >}}

Rà cấu trúc SCAMMAZE và phân biệt hai nhu cầu: tải hình ảnh, âm thanh, mô hình 3D vào trình duyệt và lưu tiến trình để người chơi có thể tiếp tục sau. Xem S3 và CloudFront cho phần tài nguyên tĩnh, còn chức năng lưu tiến trình có thể dùng một API riêng. Đây là phương án nghiên cứu, chưa phải cấu hình đã triển khai.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="24/11/2026" topic="Nghỉ" >}}

Nghỉ.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="25/11/2026" topic="Bổ sung tương tác trong Chương 1" >}}

Bổ sung mục tiêu và lời thoại cho Chương 1, trong đó có tình huống thông báo giả mạo nhà trường. Ở khu Chợ Lớn, thêm các hoạt động ngoài đường và tương tác với nhân vật. Chỉnh phần hiển thị nhiệm vụ để người chơi biết cần đi đâu, đồng thời nối tuyến 06 với luồng chơi. Ở các giao lộ, rà lại cách đèn tín hiệu và phương tiện hoạt động dựa trên mạng lưới đường.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="26/11/2026" topic="Tìm phương án lưu tiến trình" >}}

Tìm hiểu cách phối hợp API Gateway, Lambda và DynamoDB để nhận, kiểm tra và lưu tiến trình. Phần cần làm rõ là quyền truy cập, cách xử lý yêu cầu bị gửi lặp và thông tin cần theo dõi qua CloudWatch. Với tuyến 06, tiếp tục chỉnh lộ trình, điểm dừng, lịch chạy và thao tác lên xuống xe.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="27/11/2026" topic="Rà quyền, chi phí và trải nghiệm di chuyển" >}}

Xem cách giới hạn quyền truy cập bằng IAM và so sánh chi phí theo lượng sử dụng dự kiến. Song song đó, chỉnh giao diện và thao tác khi đi bộ, đi xe buýt trong Chương 1. Ghi lại những điểm còn phải kiểm để đưa vào tài liệu Workshop.

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

Chương 1 có thêm hoạt động ngoài đường, NPC và phần chỉ dẫn nhiệm vụ rõ hơn. Tuyến 06 không chỉ để trang trí: người chơi có thể chọn đi xe buýt thay vì đi bộ, tùy thời gian và số tiền đang có. Về AWS, tách được bài toán phân phối tài nguyên khỏi API và ghi lại các yêu cầu về bảo mật, giám sát và chi phí cho bước thiết kế tiếp theo.

**Tài liệu tham khảo:** [SCAMMAZE](https://github.com/teehihi/scam-maze) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) · [AWS Pricing Calculator](https://calculator.aws/)
