---
title: "Tổng quan Workshop"
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

**Mức độ:** Người mới đã có AWS sandbox. **Thời lượng dự kiến:** 45–60 phút, chưa gồm cấp quyền. **Khu vực:** Asia Pacific (Singapore), ap-southeast-1.

- [Game demo](https://scammaze-fcaj-demo.vercel.app/) · [Mã nguồn ở mốc triển khai](https://github.com/teehihi/scam-maze-v2/tree/8ec0b60d756dd59b5bccf836af62536d9d41bc98) · [SAM template](https://github.com/teehihi/scam-maze-v2/blob/8ec0b60d756dd59b5bccf836af62536d9d41bc98/infrastructure/fcaj-cloud-save/template.json).
- AWS stack demo: **scammaze-fcaj-cloud-save**. Bản chạy đã đặt **GameOrigin = http://localhost:5174** và **AdditionalGameOrigin = https://scammaze-fcaj-demo.vercel.app**. Chỉ nhóm sở hữu dùng các giá trị demo đó. Nếu tự làm bài lab, dùng hostname Vercel và tiền tố Cognito của **riêng** bạn.

## Mục tiêu

- **Tài khoản A:** Sao lưu checkpoint của Alex ở hồ sơ trình duyệt A1. Đăng nhập cùng tài khoản ở hồ sơ A2 chưa có bản lưu và tiếp tục từ checkpoint đó.
- **Tài khoản B:** Không đọc được bản sao lưu của tài khoản A.
- **Chế độ khách:** Tiếp tục dùng bản lưu trên trình duyệt, không cần đăng nhập.

Bài lab sử dụng **sao lưu thủ công**; không cần bật tự lưu.

## Bắt đầu lại từ đầu

Bắt đầu ở [5.2. Chuẩn bị tài khoản và công cụ](../5.2-prerequiste/). Sau khi chuẩn bị mã nguồn, mở [5.5. Bản khách Vercel](../5.5-local-development/) trước khi chạy SAM.
