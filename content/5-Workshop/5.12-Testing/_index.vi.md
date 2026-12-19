---
title: "Kiểm thử chơi tiếp giữa hai máy"
weight: 12
chapter: false
pre: " <b> 5.12. </b> "
---

1. **Thiết bị/profile A1:** mở game HTTPS → **Đăng nhập để lưu đám mây** → đăng nhập user A ở trang Cognito rồi quay lại menu. Nếu chưa có tài khoản, làm bước [tự đăng ký ở Cognito](../5.9-dynamodb-cognito/) trước. Bấm **TRÒ CHƠI MỚI**, qua màn mở đầu. Chơi đến chỗ dễ nhận (ví dụ đứng cạnh bàn trong phòng Alex), nhớ vị trí và nhiệm vụ. Khi không có cuộc gọi đang reng/đang nói, bấm **Esc → Lưu và về menu chính**. Nút **TIẾP TỤC** sáng xác nhận có save local.
2. Ở góc dưới bên phải, mở **Lưu đám mây → Sao lưu** → đọc cảnh báo tiến trình có thể gồm chữ gõ trong luận văn → đồng ý **chỉ với dữ liệu demo**. Mong đợi thông báo đã sao lưu. Nếu mở DevTools → **Network**, lọc **/v1/save**, lần đầu có thể thấy **GET 404** (slot mới) trước **PUT 200**.
3. **Thiết bị/profile A2:** mở cùng hostname trong profile Chrome khác, cửa sổ riêng tư mới chưa có save, hoặc máy thứ hai. Trước đăng nhập, **TIẾP TỤC** local không nên khả dụng nếu profile thực sự sạch. Đăng nhập **cùng user A**, mở **Lưu đám mây → Chơi tiếp từ đám mây** → kiểm timestamp → xác nhận. Mong đợi **GET 200** và thấy đúng vị trí/nhiệm vụ như A1, không chỉ là màn tải xong. Nếu map đã thay đổi ảnh hưởng vị trí, ghi rõ phần nào khôi phục được, không tuyên bố vị trí chính xác nếu hình không khớp.
4. **Profile B:** đăng nhập B, bấm **Chơi tiếp từ đám mây** trước khi tạo backup dùng B. Mong đợi **GET 404 / Tài khoản này chưa có bản sao lưu**. Đừng dùng 404 để suy ra đã thử truy cập chéo bằng token thật; đây là bài minh họa backend tự chọn slot theo tài khoản. Test đơn vị riêng có ca người B cố dùng metadata A mà vẫn không thể đọc/ghi/xóa slot A.
5. **Kiểm tra xóa bản sao lưu (tùy chọn):** chỉ với dữ liệu demo tạo cho bài lab và có đồng ý của chủ slot. Trên A1, mở **Lưu đám mây → Xóa bản cloud → xác nhận** → **DELETE 204**. Bấm cloud continue lần nữa → chưa có bản sao lưu; nút local **TIẾP TỤC** vẫn giữ. Không xóa slot của thành viên thật để diễn.
6. Nếu cần kiểm lỗi xung đột: hợp đồng API trả **409** nếu hai thao tác ghi/xóa cùng revision. UI bảo kiểm tra lại, không tự ghi đè. Test mock đã có ca hai cập nhật cùng revision; chỉ ghi là kiểm thử live nếu nhóm thực sự thử trong sandbox. Giới hạn: một slot, tối đa **50 KiB**, Save V3 và nội dung game tương thích; không có PITR, multi-region hoặc khôi phục sau mất cả vùng trong demo.
