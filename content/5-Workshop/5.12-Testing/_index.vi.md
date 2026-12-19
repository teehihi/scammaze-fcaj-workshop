---
title: "Nghiệm thu luồng sao lưu và chơi tiếp"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

## 1. Điều kiện trước khi thử

- Dùng cùng **URL Production HTTPS** đã đăng ký trong SAM cho tất cả bước. Có hai tài khoản kiểm thử **A** và **B** theo [5.9](../5.9-dynamodb-cognito/). Dùng một profile trình duyệt A1, một profile A2 sạch và một profile B.
- Mở **DevTools → Network**, lọc **/v1/save** nếu muốn kiểm trạng thái. Nếu cần giữ danh sách qua các lần tải trang, bật **Preserve log**. Chỉ cần xem cột Method và Status.
- Trước khi kiểm B, không sao lưu bản nào bằng B. Nếu A đã có slot cũ, chọn một checkpoint mới có vị trí dễ nhận; khi upload, đọc cảnh báo trước khi thay slot demo.

Bản hiện tại có **Bật tự lưu** cho phiên đăng nhập và **Esc → Lưu ngay** khi tài khoản có quyền lưu. Giữ tự lưu chưa bật trong bài nghiệm thu thủ công bên dưới để mỗi request Cloud Save gắn với thao tác đang kiểm.

## 2. Từ bản lưu cục bộ đến bản lưu AWS

1. Trên A1, bấm **Đăng nhập để lưu đám mây**, đăng nhập A ở Cognito và trở lại game. Bấm **TRÒ CHƠI MỚI**, đọc thông báo mở đầu và đợi vào phòng của Alex. Chơi tới vị trí cố định, ví dụ cạnh bàn, ghi lại nhiệm vụ đang hiển thị. Khi không có cuộc gọi đang reng/đang diễn ra, bấm **Esc → Về menu chính**. Bản này dùng dòng **Về menu chính**; thao tác đó gọi save checkpoint cục bộ trước khi thoát.
2. Ở menu, nút **TIẾP TỤC** phải khả dụng. Sau đó mở **Lưu đám mây → Sao lưu** (góc dưới bên phải), đọc cảnh báo dữ liệu và xác nhận. Game hiện **Đã sao lưu. Đăng nhập cùng tài khoản trên máy khác để chơi tiếp.** Kiểm Network: một GET đọc slot/revision (404 nếu chưa có), sau đó **PUT 200**.
3. Trên A2, mở cùng URL nhưng không tạo trận mới. Nếu hồ sơ trình duyệt thực sự chưa có bản lưu, **TIẾP TỤC** sẽ chưa khả dụng. Đăng nhập bằng tài khoản A và đợi quay lại menu. Game tự kiểm tra bản lưu (**GET 200** trong Network); nút **TIẾP TỤC** bật và hiện dòng **Tiếp tục từ bản lưu đám mây**. Bấm nút đó rồi đối chiếu vị trí, nhiệm vụ và tiến độ với A1. Nếu A2 đã có bản lưu cục bộ hợp lệ, **TIẾP TỤC** ưu tiên bản đó. Để chủ động chọn bản cloud, mở **Lưu đám mây → Chơi tiếp từ đám mây**, kiểm tra thời điểm lưu và xác nhận.
4. Trên B, đăng nhập B → **Lưu đám mây → Chơi tiếp từ đám mây**. **GET 404** và thông báo **Tài khoản này chưa có bản sao lưu**. Nếu trình duyệt B cũng không có bản local, **TIẾP TỤC** không bật. Đây là thao tác với slot của B; kiểm thử mô phỏng có ca riêng cố cập nhật/xóa slot A bằng dữ liệu revision của A.

{{< figure src="images/workshop/15-a1-sao-luu.png" alt="A1: hộp xác nhận của nút Lưu ngay tại GoGi, trước khi gửi yêu cầu lưu." caption="A1: hộp xác nhận của nút Lưu ngay tại GoGi, trước khi gửi yêu cầu lưu." >}}

{{< figure src="images/workshop/16-a2-tiep-tuc.png" alt="A2: nút Continue khả dụng và bảng Cloud save đã mở." caption="A2: nút Continue khả dụng và bảng Cloud save đã mở." >}}

{{< figure src="images/workshop/17-a2-khoi-phuc.png" alt="A2 trở lại khu vực GoGi; HUD hiển thị mục tiêu và tiến độ." caption="A2 trở lại khu vực GoGi; HUD hiển thị mục tiêu và tiến độ." >}}

{{< figure src="images/workshop/18-b-khong-co-save.png" alt="B: game báo chưa có bản lưu đám mây và Continue chưa mở." caption="B: game báo chưa có bản lưu đám mây và Continue chưa mở." >}}

## 3. Trường hợp bổ sung

| Ca | Thực hiện | Kết quả |
| --- | --- | --- |
| Chơi khách | Dùng bản guest chưa cấu hình hoặc thử local không đăng nhập, tạo rồi quay lại từ một checkpoint. | TIẾP TỤC dùng bản local, không cần Cognito. |
| Xóa slot thử | Chỉ với bản lưu của mình: **Lưu đám mây → Xóa bản cloud → xác nhận**. | DELETE **204**; Cloud Continue sau đó trả **404**, bản local vẫn còn. |
| Xung đột revision | Chạy **node --test infrastructure/fcaj-cloud-save/api.test.mjs** trong repo. | Ca mô phỏng hai cập nhật từ một revision: một **200**, một **409**. Không có ghi đè tự động. |

Đọc [kết quả đã kiểm](../5.15-results/) để phân biệt bằng chứng thực tế với các ca trong kịch bản nghiệm thu.

## Đăng nhập từ Cài đặt trong game

Nếu đang chơi ở chế độ khách, bấm **Esc → Cài đặt → Đăng nhập để lưu**. Game lưu tiến trình trên máy trước khi chuyển đến Cognito. Nếu đang ở đoạn thoại chưa thể lưu, hãy đợi đoạn đó kết thúc rồi thử lại. Sau khi quay lại menu, chọn **Tiếp tục** để trở lại chỗ chơi. Để lưu lên đám mây, mở lại **Cài đặt → Lưu ngay**.

{{< figure src="images/workshop/setting.png" alt="Khi chưa đăng nhập, mục Cloud Save trong Settings có nút Sign in to save." caption="Khi chưa đăng nhập, mục Cloud Save trong Settings có nút Sign in to save." >}}
