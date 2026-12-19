---
title: "Nhật ký tuần 12"
weight: 12
chapter: false
pre: " <b> 1.12. </b> "
---

**Khoảng thời gian:** 14–18/12/2026 (thứ Hai đến thứ Sáu)

## Mục tiêu

Rà các tương tác trong Chương 1 và mở rộng không gian Saigon Centre sao cho có thể đi lại, quan sát và gặp nhân vật trong game. Chuẩn bị phần cấu hình, kiểm thử và tài liệu cho Workshop lưu tiến trình trên AWS.

## Nhật ký theo ngày

<div class="worklog-day">

### 14/12/2026 · Chốt luồng Chương 1 và quầy cơm

Tích hợp bản Chương 1 có checkpoint và phần kiểm thử từng cảnh. Chỉnh lối đi trước sạp ở Bình Tây và phần hiển thị khi Alex đến quầy cơm. Rà cách quầy chị Hạnh mở, đóng và phục vụ theo đồng hồ của chương. [Chương 1 và Chapter Lab](https://github.com/teehihi/scam-maze-v2/pull/21) · [Lịch quầy cơm](https://github.com/teehihi/scam-maze-v2/pull/25) · [Tương tác ăn cơm](https://github.com/teehihi/scam-maze-v2/pull/27).

</div>

<div class="worklog-day">

### 15/12/2026 · Đối chiếu mặt bằng Saigon Centre

Rà vị trí các gian theo từng tầng, dùng sơ đồ và hình tham khảo để nhóm thống nhất lối đi, tên gian và vị trí biển hiệu. Trao đổi phạm vi AWS cho Workshop: chọn phần có ích với game và có thể thử được, không đưa dịch vụ vào sơ đồ chỉ để tăng số lượng. Thay đổi trong khu mall được nhóm tổng hợp ở [PR #26](https://github.com/teehihi/scam-maze-v2/pull/26).

</div>

<div class="worklog-day">

### 16/12/2026 · Rà biển hiệu và vật liệu trong mall

Đối chiếu bản dựng các tầng với hình tham khảo, tập trung vào độ dễ nhận biết của từng gian, quầy trưng bày và vật liệu khi nhìn ở tầm mắt người chơi. Ghi các chỗ còn lệch để nhóm sửa theo từng khu, tránh dùng chung một mẫu cho nhiều cửa hàng. [Lịch sử PR #26](https://github.com/teehihi/scam-maze-v2/pull/26/commits) lưu các đợt cập nhật theo tầng.

</div>

<div class="worklog-day">

### 17/12/2026 · Kiểm tra lối đi từ Lê Lợi vào tầng 1

Đối chiếu lượt đi từ mặt đường Lê Lợi vào tầng 1. Rà sàn, cột và lan can ở các đoạn người chơi nhìn gần trước khi tích hợp bản dựng của nhóm vào V2. Danh sách gian giúp đối chiếu mặt bằng, không đồng nghĩa mọi gian đã hoàn thiện nội thất. [Kết quả lượt đi](https://github.com/teehihi/scam-maze-v2/commit/6bd3b248) · [Mốc tích hợp](https://github.com/teehihi/scam-maze-v2/commit/1f741c93).

</div>

<div class="worklog-day">

### 18/12/2026 · Chơi thử NPC trong mall

Thử cho NPC đi mua sắm và xuất hiện lệch thời điểm ở tầng 1 và B2. Chỉnh bước chân khi đổi hướng, giảm vung tay và giữ túi đúng vị trí khi nhân vật di chuyển. Rà riêng dáng chuyển động của nhân viên GoGi; đây là phần thử nghiệm, không ghi là toàn bộ nhân vật đã hoàn tất. [Mốc thử khách vào mall](https://github.com/teehihi/scam-maze-v2/commit/d697271) · [Mốc chỉnh dáng đi](https://github.com/teehihi/scam-maze-v2/commit/72288889).

</div>

## Phần AWS chuẩn bị trong tuần

Rà lại cách game tạo và đọc checkpoint cục bộ để xác định chỗ nối với lưu đám mây. Chuẩn bị các bước cấu hình cho môi trường thử: đăng nhập bằng Cognito, giới hạn quyền đọc/ghi từng tài khoản, cấu hình origin cho API và theo dõi lỗi qua CloudWatch. Xác định hai ca cần kiểm trước: lưu từ một trình duyệt và khôi phục bằng cùng tài khoản ở trình duyệt khác. Đây là phần chuẩn bị cấu hình và thử nghiệm trước khi đưa lên môi trường công khai; không dùng ngày commit để thay ngày triển khai. Mốc triển khai và số liệu thật được ghi riêng ở [Kết quả Workshop](../../5-workshop/5.15-results/).

## Kết quả cuối tuần

Bản V2 có luồng Chương 1 và tương tác ở quầy cơm rõ hơn, khu Saigon Centre đã nối với lối vào tầng 1, và có bản thử cho khách di chuyển trong mall. Phần AWS đã có phạm vi đủ cụ thể để chuyển sang bước cấu hình và kiểm thử trên sandbox.
