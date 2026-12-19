---
title: "Chuẩn bị mã nguồn SCAMMAZE"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

## 1. Tạo branch chạy lab từ bản V2 đã biết

Mở [teehihi/scam-maze-v2](https://github.com/teehihi/scam-maze-v2) → **Fork → Create fork**. Chọn GitHub account của bạn. Không fork nhầm repo Kiroween **scam-maze**. Đặt **GITHUB_USER** bên dưới thành tên GitHub của bạn; thay nhánh nếu bạn đã dùng tên **fcaj-cloud-save-lab** cho bài khác.

~~~bash
export GITHUB_USER=YOUR_GITHUB_USERNAME
export LAB_BRANCH=fcaj-cloud-save-lab
export LAB_REV=8ec0b60d756dd59b5bccf836af62536d9d41bc98

git clone "https://github.com/$GITHUB_USER/scam-maze-v2.git"
cd scam-maze-v2
git remote add upstream https://github.com/teehihi/scam-maze-v2.git
git fetch upstream main
git switch -c "$LAB_BRANCH" "$LAB_REV"
git push -u origin "$LAB_BRANCH"
git rev-parse HEAD
~~~

**Mong đợi:** HEAD là **8ec0b60d756dd59b5bccf836af62536d9d41bc98**, branch đã xuất hiện trên fork; không đẩy lên upstream. Giữ branch này để Vercel dựng từ cùng mã nguồn. Nếu lệnh push yêu cầu đăng nhập, dùng phương thức xác thực GitHub đã thiết lập của bạn.

## 2. Chạy kiểm tra nhanh trước khi triển khai

~~~bash
pnpm install --frozen-lockfile
node --test infrastructure/fcaj-cloud-save/api.test.mjs
pnpm --filter @scammaze/game typecheck
~~~

**Mong đợi:** 6 ca test hợp đồng API đạt và typecheck kết thúc thành công. Đây là test với kho dữ liệu mô phỏng, không phải bằng chứng đăng nhập hay khôi phục live. Lệnh **pnpm dev** ở thư mục gốc mở landing, không phải game. Nếu muốn mở game khách trên máy, dùng **pnpm --filter @scammaze/game dev**, sau đó mở **http://localhost:5174/**. Chưa có biến VITE_ thì không có nút đăng nhập cloud.

## 3. Dữ liệu dùng trong các bước sau

Game lưu tiến trình Chương 1 bằng checkpoint V3, giữ phiên bản nội dung, các hành động đã chấp nhận (tối đa 1.000) và vị trí/góc nhìn khi hợp lệ. Cloud chỉ nhận Save V3 tương thích, giới hạn **50 KiB** và một slot cho mỗi tài khoản. Nội dung chữ nhập trong mục luận văn có thể nằm trong hành động đã lưu. Chơi khách vẫn dùng localStorage; bản lab thực hiện sao lưu cloud **theo thao tác của người chơi**, không tự tải lên nền.

Tiếp theo: [phát hành chế độ khách trên Vercel](../5.5-local-development/).
