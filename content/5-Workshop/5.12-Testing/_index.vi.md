---
title: "Nghiệm thu luồng sao lưu và chơi tiếp"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

## 1. Chuẩn bị kiểm thử

- Dùng cùng **URL Production HTTPS** đã đăng ký trong SAM cho tất cả bước. Chuẩn bị hai tài khoản **A** và **B** theo [mục 5.9](../5.9-dynamodb-cognito/). Tạo ba hồ sơ trình duyệt: **A1** để chơi và sao lưu, **A2** chưa có bản lưu để thử chơi tiếp bằng cùng tài khoản, và **B** để thử tài khoản khác.
- Mở **DevTools → Network**, lọc **/v1/save** nếu muốn kiểm trạng thái. Nếu cần giữ danh sách qua các lần tải trang, bật **Preserve log**. Chỉ cần xem cột Method và Status.
- Không sao lưu bằng tài khoản B trước khi thử ca B. Trên A1, chọn vị trí dễ nhận ra khi tải lại. Nếu A đã có bản đám mây, đọc cảnh báo trước khi xác nhận thay bản đó.

Bản hiện tại có **Bật tự lưu** cho phiên đăng nhập và **Esc → Lưu ngay** khi tài khoản có quyền lưu. Trong các bước dưới đây, giữ tự lưu ở trạng thái tắt để dễ đối chiếu từng yêu cầu với thao tác trên màn hình.

## 2. Sao lưu và chơi tiếp từ hồ sơ khác

1. Trên A1, bấm **Đăng nhập để lưu đám mây**, đăng nhập A ở Cognito và trở lại game. Bấm **TRÒ CHƠI MỚI**, đọc thông báo mở đầu và đợi vào phòng của Alex. Chơi tới vị trí cố định, ví dụ cạnh bàn, ghi lại nhiệm vụ đang hiển thị. Khi không có cuộc gọi đang đổ chuông hoặc đang diễn ra, bấm **Esc → Về menu chính**. Game lưu tiến trình trên trình duyệt trước khi thoát về menu.
2. Ở menu, nút **TIẾP TỤC** phải khả dụng. Sau đó mở **Lưu đám mây → Sao lưu** (góc dưới bên phải), đọc cảnh báo dữ liệu và xác nhận. Game hiện **Đã sao lưu. Đăng nhập cùng tài khoản trên máy khác để chơi tiếp.** Trong **Network**, tìm yêu cầu GET đọc bản cũ (`404` nếu chưa có), sau đó là **PUT 200**.
3. Trên A2, mở cùng URL nhưng không bấm **Trò chơi mới**. Nếu hồ sơ chưa có bản lưu, **TIẾP TỤC** ban đầu chưa bấm được. Đăng nhập bằng tài khoản A và đợi quay lại menu. Game tự kiểm tra bản lưu (**GET 200** trong Network); nút **TIẾP TỤC** dùng được và hiện dòng **Tiếp tục từ bản lưu đám mây**. Bấm nút đó rồi đối chiếu vị trí, nhiệm vụ và tiến độ với A1. Nếu A2 đã có bản lưu cục bộ hợp lệ, **TIẾP TỤC** ưu tiên bản đó. Nếu muốn dùng bản đám mây thay cho bản trên trình duyệt, mở **Lưu đám mây → Chơi tiếp từ đám mây**, kiểm tra thời điểm lưu và xác nhận.
4. Trên B, đăng nhập B → **Lưu đám mây → Chơi tiếp từ đám mây**. **GET 404** và thông báo **Tài khoản này chưa có bản sao lưu**. Nếu trình duyệt B cũng không có bản local, **TIẾP TỤC** không bật. Ca này kiểm tra game đang đọc bản lưu của B. Việc B thử ghi hoặc xóa bản lưu của A bằng `revision` của A được kiểm tra riêng trên kho dữ liệu mô phỏng.

{{< figure src="images/workshop/15-a1-sao-luu.png" alt="A1: hộp xác nhận của nút Lưu ngay tại GoGi, trước khi gửi yêu cầu lưu." caption="A1: hộp xác nhận của nút Lưu ngay tại GoGi, trước khi gửi yêu cầu lưu." >}}

{{< figure src="images/workshop/16-a2-tiep-tuc.png" alt="A2: nút Continue khả dụng và bảng Cloud save đã mở." caption="A2: nút Continue khả dụng và bảng Cloud save đã mở." >}}

{{< figure src="images/workshop/17-a2-khoi-phuc.png" alt="A2 trở lại khu vực GoGi; HUD hiển thị mục tiêu và tiến độ." caption="A2 trở lại khu vực GoGi; HUD hiển thị mục tiêu và tiến độ." >}}

{{< figure src="images/workshop/18-b-khong-co-save.png" alt="B: game báo chưa có bản lưu đám mây và Continue chưa mở." caption="B: game báo chưa có bản lưu đám mây và Continue chưa mở." >}}

## 3. Các ca kiểm tra thêm

| Ca | Thực hiện | Kết quả |
| --- | --- | --- |
| Chơi khách | Mở bản chưa kết nối Cloud Save hoặc chơi trên máy mà không đăng nhập. Chơi đến một mốc, thoát rồi vào lại. | **TIẾP TỤC** dùng bản lưu trên trình duyệt, không cần Cognito. |
| Xóa bản lưu thử | Chỉ với bản lưu của mình: **Lưu đám mây → Xóa bản cloud → xác nhận**. | **DELETE 204**. Sau đó, **Chơi tiếp từ đám mây** trả **GET 404**; bản lưu trên trình duyệt vẫn còn. |
| Xung đột revision | Chạy **node --test infrastructure/fcaj-cloud-save/api.test.mjs** trong repo. | Ca mô phỏng hai cập nhật từ một revision: một **200**, một **409**. Không có ghi đè tự động. |

Đọc [kết quả đã kiểm](../5.15-results/) để phân biệt bằng chứng thực tế với các ca trong kịch bản nghiệm thu.

## Đăng nhập từ Cài đặt trong game

Nếu đang chơi ở chế độ khách, bấm **Esc → Cài đặt → Đăng nhập để lưu**. Game lưu tiến trình trên máy trước khi chuyển đến Cognito. Nếu đang ở đoạn thoại chưa thể lưu, hãy đợi đoạn đó kết thúc rồi thử lại. Sau khi quay lại menu, chọn **Tiếp tục** để trở lại chỗ chơi. Để lưu lên đám mây, mở lại **Cài đặt → Lưu ngay**.

{{< figure src="images/workshop/setting.png" alt="Khi chưa đăng nhập, mục Cloud Save trong Settings có nút Sign in to save." caption="Khi chưa đăng nhập, mục Cloud Save trong Settings có nút Sign in to save." >}}
