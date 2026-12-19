---
title: "Nhật ký tuần 11"
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

**Khoảng thời gian:** 07–11/12/2026 (thứ Hai đến thứ Sáu)

## Mục tiêu

- Hoàn thiện các thao tác di chuyển trong Chương 1, từ bắt xe buýt đến đi bộ qua các khu phố.
- Rà những đoạn bản đồ dễ bị vướng và chuẩn bị nội dung cho nhiệm vụ thuê trọ.
- Chuẩn bị phần code nối checkpoint của game với dịch vụ lưu đám mây, đồng thời giữ nguyên cách chơi của khách.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="07/12/2026" topic="Lịch xe buýt và thu tiền trên xe" >}}

Chuyển tuyến 06 sang lịch chạy theo đồng hồ trong game. Đồng bộ giờ xe đến với bảng ở trạm, bỏ cơ chế gọi xe khi người chơi đến gần. Bổ sung thao tác thu 7.000 đồng sau khi xe lăn bánh và không thu lần nữa nếu người chơi đã có vé nhiệm vụ. Đối chiếu cách chạy tuyến và cách trao đổi tiền trong [PR #6](https://github.com/teehihi/scam-maze-v2/pull/6) và [PR #7](https://github.com/teehihi/scam-maze-v2/pull/7).

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="08/12/2026" topic="Bổ sung mặt tiền khu Thị Nghè" >}}

Thêm mẫu nhà phố và cửa hàng, thử gắn lên các lô có sẵn thay vì thay cả bố cục khu phố. Chỉnh mặt hẻm và ánh sáng để dễ nhìn khi đi ngang. [PR #8](https://github.com/teehihi/scam-maze-v2/pull/8) ghi lại bản thử của khu vực.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="09/12/2026" topic="Rà tương tác khi đi qua khu phố" >}}

Chỉnh động tác chuyền vé giấy trên xe buýt, dùng lại rig hiện có. Đưa chi tiết đường Thị Nghè vào bản chơi và giữ hình học cũ trong lúc chờ tải vật liệu mới. Sửa trạng thái quầy Phin Nhỏ để nhận đơn mới khi Alex quay lại; mỗi đơn được xác nhận riêng và giao dịch đang chờ vẫn đọc lại được khi tiếp tục chơi. Đối chiếu theo [PR #18 về vé xe](https://github.com/teehihi/scam-maze-v2/pull/18), [PR #14 về Thị Nghè](https://github.com/teehihi/scam-maze-v2/pull/14) và [PR #12 về Phin Nhỏ](https://github.com/teehihi/scam-maze-v2/pull/12).

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="10/12/2026" topic="Đưa bố cục từ trình chỉnh sửa vào game" >}}

Nạp bố cục Sài Gòn đã rà soát làm mặc định. Dọn các lớp vỉa hè và vạch đường cũ bị chồng lên bố cục mới, mở phần lối đi cạnh nhà trọ và chỉnh hướng đèn đường. Dùng [mốc cập nhật bản đồ](https://github.com/teehihi/scam-maze-v2/commit/0a649d6) và [mốc chỉnh lối vào nhà trọ](https://github.com/teehihi/scam-maze-v2/commit/fbf210a) để đối chiếu.

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="11/12/2026" topic="Rà mạch nhiệm vụ thuê trọ" >}}

Rà nội dung nhiệm vụ cọc phòng: thông tin phòng, hẹn xem, yêu cầu đặt cọc và các lựa chọn khi nhận ra dấu hiệu bất thường. Tách phần kiểm tra hội thoại, hành động của NPC và kết quả sau lựa chọn để thuận tiện khi ghép với môi trường Chương 1. Đây là phần chuẩn bị kịch bản và tích hợp, không phải mốc merge [PR #21](https://github.com/teehihi/scam-maze-v2/pull/21).

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Phần tích hợp AWS trên local

Rà đường đi của dữ liệu từ lúc tạo checkpoint đến lúc bấm **Continue**. Tách phần dữ liệu cần đồng bộ, như vị trí, trạng thái nhiệm vụ và tiến độ, khỏi phần hiển thị của từng cảnh. Giữ đường đọc bản lưu trên máy cho chế độ khách; không buộc người chơi phải đăng nhập.

Chuẩn bị giao diện đọc/ghi bản lưu từ game sang API. Chốt cách kiểm tra phiên bản checkpoint trước khi nạp, và cách giữ bản lưu trên máy khi mạng lỗi hoặc chưa có bản lưu trên đám mây. Các bước tích hợp được trình bày theo thứ tự thực hiện, không theo từng ngày.

## Kết quả cuối tuần

Tuyến 06 có lịch theo thời gian trong game và luồng thu tiền, trao vé. Bố cục bản đồ đi vào bản chơi, đồng thời xử lý được một số chỗ bị chồng vỉa hè hoặc cản lối vào nhà trọ. Phần lưu đám mây đã xác định được điểm nối với checkpoint và cách giữ chế độ chơi khách. Chưa đưa lên môi trường công khai trong tuần này.
