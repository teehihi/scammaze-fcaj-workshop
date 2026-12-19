---
title: "SCAMMAZE lưu tiến trình ra sao?"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

SCAMMAZE là game 3D góc nhìn thứ nhất. Người chơi vào vai Alex. Lab dùng **Chapter 1 bản V2**, không sửa cốt truyện, thời điểm cảnh diễn ra hoặc gameplay. Hãy bắt đầu ở phòng của Alex và chọn một vị trí và nhiệm vụ dễ đối chiếu; ví dụ đứng cạnh bàn làm luận văn.

### Cái gì thực sự được lưu?

- Format **V3** gồm checkpoint, phiên bản nội dung, tối đa **1.000** hành động đã được game chấp nhận, và vị trí/góc nhìn tương ứng nếu hợp lệ. Dữ liệu có thể gồm **nội dung luận văn do người chơi gõ trong game**. Dữ liệu demo chỉ dùng câu giả, không nhập thông tin thật.
- Chế độ khách vẫn dùng localStorage. Game tự lưu checkpoint theo luật hiện có; khi cuộc gọi đang reng hoặc đang diễn ra, chưa lưu checkpoint mới.
- Bấm **Sao lưu** mới gửi bản V3 hiện tại, tối đa **50 KiB**, lên cloud. Sau khi đăng nhập cùng tài khoản ở máy thứ hai, **Chơi tiếp từ đám mây** chuyển bản V3 qua bộ tải và trình replay của game. Nếu phiên bản/nội dung không khớp, game từ chối chứ không lặng lẽ phá bản local.
- Chơi tiếp từ cloud không lập tức ghi đè bản local. Khi người chơi tiếp tục và autosave chạy theo luật cũ, checkpoint mới có thể thay bản local của thiết bị đó.

[Mã đọc và ghi save V3](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/apps/game/src/game/saves/saveGame.ts) · [Bộ replay](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/apps/game/src/game/saves/chapterProgress.ts).
