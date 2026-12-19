---
title: "Nhật ký tuần 11"
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

**Khoảng thời gian:** 07–11/12/2026 (thứ Hai đến thứ Sáu)

## Mục tiêu

Hoàn thiện các thao tác di chuyển trong Chương 1, từ bắt xe buýt đến đi bộ qua các khu phố. Rà những đoạn bản đồ dễ bị vướng và chuẩn bị nội dung cho nhiệm vụ thuê trọ. Tiếp tục xem xét cách lưu tiến trình lên AWS mà không làm gián đoạn chế độ chơi khách.

## Nhật ký theo ngày

<div class="worklog-day">

### 07/12/2026 · Lịch xe buýt và thu tiền trên xe

Chuyển tuyến 06 sang lịch chạy theo đồng hồ trong game. Bổ sung thao tác phụ xe thu tiền khi Alex đã ngồi, thay vì xử lý toàn bộ giao dịch lúc bước lên xe. Đối chiếu cách chạy tuyến và cách trao đổi tiền trong [PR #6](https://github.com/teehihi/scam-maze-v2/pull/6) và [PR #7](https://github.com/teehihi/scam-maze-v2/pull/7).

</div>

<div class="worklog-day">

### 08/12/2026 · Bổ sung mặt tiền khu Thị Nghè

Thêm mẫu nhà phố và cửa hàng, thử gắn lên các lô có sẵn thay vì thay cả bố cục khu phố. Chỉnh mặt hẻm và ánh sáng để dễ nhìn khi đi ngang. [PR #8](https://github.com/teehihi/scam-maze-v2/pull/8) ghi lại bản thử của khu vực.

</div>

<div class="worklog-day">

### 09/12/2026 · Rà tương tác khi đi qua khu phố

Chỉnh động tác chuyền vé giấy trên xe buýt, dùng lại rig hiện có. Đưa chi tiết đường Thị Nghè vào chế độ chơi, chỉnh phản chiếu mặt đường khi nhân vật di chuyển và cho phép gọi món lần nữa ở Phin Nhỏ. Đối chiếu theo [PR #18 về vé xe](https://github.com/teehihi/scam-maze-v2/pull/18), [PR #14 về Thị Nghè](https://github.com/teehihi/scam-maze-v2/pull/14) và [PR #12 về Phin Nhỏ](https://github.com/teehihi/scam-maze-v2/pull/12).

</div>

<div class="worklog-day">

### 10/12/2026 · Đưa bố cục từ trình chỉnh sửa vào game

Nạp bố cục Sài Gòn đã rà soát làm mặc định. Dọn các lớp vỉa hè và vạch đường cũ bị chồng lên bố cục mới, mở phần lối đi cạnh nhà trọ và chỉnh hướng đèn đường. Dùng [mốc cập nhật bản đồ](https://github.com/teehihi/scam-maze-v2/commit/0a649d6) và [mốc chỉnh lối vào nhà trọ](https://github.com/teehihi/scam-maze-v2/commit/fbf210a) để đối chiếu.

</div>

<div class="worklog-day">

### 11/12/2026 · Rà mạch nhiệm vụ thuê trọ

Rà nội dung nhiệm vụ cọc phòng: thông tin phòng, hẹn xem, yêu cầu đặt cọc và các lựa chọn khi nhận ra dấu hiệu bất thường. Tách phần kiểm thoại, hành động NPC và kết quả sau lựa chọn để thuận tiện khi ghép với môi trường Chương 1. Đây là phần chuẩn bị kịch bản và tích hợp, không phải mốc merge [PR #21](https://github.com/teehihi/scam-maze-v2/pull/21).

</div>

## Kết quả cuối tuần

Tuyến 06 có lịch theo thời gian trong game và luồng thu tiền, trao vé. Bố cục bản đồ đi vào bản chơi, đồng thời xử lý được một số chỗ bị chồng vỉa hè hoặc cản lối vào nhà trọ. Với AWS, tiếp tục rà phạm vi API lưu tiến trình và những phần cấu hình phải chuẩn bị như quyền truy cập, xác thực và theo dõi lỗi. Tuần này chưa ghi nhận triển khai AWS lên bản công khai.
