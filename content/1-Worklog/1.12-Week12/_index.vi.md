---
title: "Nhật ký tuần 12"
weight: 12
chapter: false
pre: " <b> 1.12. </b> "
---

**Khoảng thời gian:** 14–18/12/2026 (thứ Hai đến thứ Sáu)

## Mục tiêu

- Rà các tương tác trong Chương 1 và mở rộng không gian Saigon Centre sao cho có thể đi lại, quan sát và gặp nhân vật trong game.
- Triển khai dần phần cấu hình lưu tiến trình trên local, từ đăng nhập đến API và bảng lưu theo tài khoản.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="14/12/2026" topic="Chốt luồng Chương 1 và quầy cơm" >}}

Tích hợp luồng khôi phục checkpoint của Chương 1: giữ vị trí Alex khi tiếp tục và không âm thầm đưa về phòng nếu điểm đã lưu bị chắn. Bổ sung ca kiểm thử đọc lại lượng đồ ăn và bước phục vụ đang dang dở. Chỉnh lối đi trước sạp ở Bình Tây và phần hiển thị khi Alex đến quầy cơm. Rà cách quầy chị Hạnh mở, đóng và phục vụ theo đồng hồ của chương. [Chương 1 và Chapter Lab](https://github.com/teehihi/scam-maze-v2/pull/21) · [Lịch quầy cơm](https://github.com/teehihi/scam-maze-v2/pull/25) · [Tương tác ăn cơm](https://github.com/teehihi/scam-maze-v2/pull/27).

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="15/12/2026" topic="Đối chiếu mặt bằng Saigon Centre" >}}

Rà vị trí các gian theo từng tầng, dùng sơ đồ và hình tham khảo để nhóm thống nhất lối đi, tên gian và vị trí biển hiệu. Thu hẹp phạm vi AWS về luồng lưu và khôi phục checkpoint trên thiết bị khác, dùng trực tiếp trong game thay vì dựng một ứng dụng rời. Thay đổi trong trung tâm thương mại được nhóm tổng hợp ở [PR #26](https://github.com/teehihi/scam-maze-v2/pull/26).

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="16/12/2026" topic="Rà biển hiệu và vật liệu trong mall" >}}

Đối chiếu bản dựng các tầng với hình tham khảo, tập trung vào độ dễ nhận biết của từng gian, quầy trưng bày và vật liệu khi nhìn ở tầm mắt người chơi. Ghi các chỗ còn lệch để nhóm sửa theo từng khu, tránh dùng chung một mẫu cho nhiều cửa hàng. [Lịch sử PR #26](https://github.com/teehihi/scam-maze-v2/pull/26/commits) lưu các đợt cập nhật theo tầng.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="17/12/2026" topic="Kiểm tra lối đi từ Lê Lợi vào tầng 1" >}}

Đối chiếu lượt đi từ mặt đường Lê Lợi vào tầng 1. Rà sàn, cột và lan can ở các đoạn người chơi nhìn gần trước khi tích hợp bản dựng của nhóm vào V2. Danh sách gian giúp đối chiếu mặt bằng, không đồng nghĩa mọi gian đã hoàn thiện nội thất. [Kết quả lượt đi](https://github.com/teehihi/scam-maze-v2/commit/6bd3b248) · [Mốc tích hợp](https://github.com/teehihi/scam-maze-v2/commit/1f741c93).

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="18/12/2026" topic="Chơi thử NPC trong mall" >}}

Thử cho NPC đi mua sắm và xuất hiện vào các thời điểm khác nhau ở tầng 1 và B2. Chỉnh bước chân khi đổi hướng, giảm vung tay và giữ túi đúng vị trí khi nhân vật di chuyển. Rà riêng dáng chuyển động của nhân viên GoGi; đây là phần thử nghiệm, không ghi là toàn bộ nhân vật đã hoàn tất. [Mốc thử khách vào mall](https://github.com/teehihi/scam-maze-v2/commit/d697271) · [Mốc chỉnh dáng đi](https://github.com/teehihi/scam-maze-v2/commit/72288889).

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Triển khai từng phần trên local

1. **Đăng nhập:** Chuẩn bị cấu hình đăng nhập Cognito cho môi trường local và luồng trả về game sau đăng nhập. Tách địa chỉ callback đăng nhập khỏi origin dùng để gọi API; cấu hình cổng thử của game là `5174`.
2. **Đọc và ghi checkpoint:** Bổ sung từng phần cấu hình cho đường đọc/ghi: API Gateway nhận yêu cầu `/v1/save`, Lambda kiểm tra bản lưu, DynamoDB lưu một bản theo tài khoản. Dùng định danh đã xác thực để chọn bản lưu, không nhận mã tài khoản do trình duyệt tự truyền.
3. **Nối vào game và chuẩn bị kiểm thử:** Chuẩn bị cách gọi API từ game và các ca kiểm thử: khách vẫn dùng bản lưu local; cùng tài khoản có thể lấy lại checkpoint ở trình duyệt khác; yêu cầu không có token phải bị từ chối. Phần vận hành chuẩn bị nhật ký lỗi trên CloudWatch và giới hạn quyền truy cập bảng.

Các bước cấu hình trên máy được trình bày theo thứ tự triển khai, không theo từng ngày. Bản demo công khai được triển khai ngày **19/12**; xem [Kết quả Workshop](../../5-workshop/5.15-results/) để đối chiếu.

## Kết quả cuối tuần

Tích hợp các thay đổi checkpoint và tương tác quầy cơm trong Chương 1, nối được tuyến Lê Lợi vào tầng 1, và có bản thử NPC đi lại trong mall. Phần AWS chuyển từ thiết kế điểm nối checkpoint sang cấu hình từng thành phần trước khi đưa lên bản demo.
