---
title: "Tổng quan Workshop"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

**Mức độ:** Người mới đã có AWS sandbox. **Thời lượng dự kiến:** 45–60 phút, chưa gồm cấp quyền. **Khu vực:** Asia Pacific (Singapore), ap-southeast-1.

- [Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn ở mốc triển khai](https://github.com/teehihi/scam-maze-v2/tree/b7c10c68d09c52e6d7050543567eb15ce32e6cf9) · [SAM template](https://github.com/teehihi/scam-maze-v2/blob/3bd4879712bc7d0f86395974395b825cced296ee/infrastructure/fcaj-cloud-save/template.json).
- Mục tiêu: người chơi A lưu checkpoint của Alex trên thiết bị 1, đăng nhập **cùng tài khoản** trên thiết bị 2 rồi tiếp tục. Người chơi B không đọc được slot A. Chế độ khách vẫn lưu cục bộ. Bản này **không tự đồng bộ**.
- AWS stack demo: **scammaze-fcaj-cloud-save**. Bản chạy đã đặt **GameOrigin = http://localhost:5175** và **AdditionalGameOrigin = https://scammaze-fcaj-demo.vercel.app**; mặc định trong mã nguồn là localhost:5174. Chỉ nhóm sở hữu dùng các giá trị demo đó. Nếu tự làm bài lab, dùng hostname Vercel và tiền tố Cognito của **riêng** bạn.
- **Quy tắc minh chứng:** tên ảnh cố định ở từng bước. Chỉ chèn ảnh thật đã kiểm tra vào thư mục images/. Mục “Chờ ảnh” không có nghĩa bước đã được kiểm thử. Che email, account ID, mã phiên, password, header Authorization và dữ liệu bản lưu; không chụp URL trong lúc OAuth callback. Không đăng nhập bằng tài khoản cá nhân hay nhập thông tin thật trong phần luận văn của game.
