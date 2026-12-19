---
title: "Chuẩn bị mã nguồn SCAMMAZE"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

## 1. Tạo nhánh từ đúng commit

Mở [teehihi/scam-maze-v2](https://github.com/teehihi/scam-maze-v2) → **Fork → Create fork**. Chọn tài khoản GitHub của bạn và kiểm tra tên repo là **scam-maze-v2**, không phải **scam-maze** của cuộc thi Kiroween. Điền tên người dùng GitHub vào **GITHUB_USER**. Nếu tên nhánh đã được dùng, chọn một tên khác và dùng tên đó ở các bước sau.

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

**Mong đợi:** HEAD là **8ec0b60d756dd59b5bccf836af62536d9d41bc98**, nhánh mới xuất hiện trong bản fork, không phải repo gốc. Giữ nhánh này để Vercel dùng đúng mã nguồn của bài lab. Nếu lệnh push yêu cầu đăng nhập, dùng phương thức xác thực GitHub đã thiết lập của bạn.

## 2. Chạy kiểm tra nhanh trước khi triển khai

~~~bash
pnpm install --frozen-lockfile
node --test infrastructure/fcaj-cloud-save/api.test.mjs
pnpm --filter @scammaze/game typecheck
~~~

**Mong đợi:** Cả sáu ca kiểm tra API và bước kiểm tra kiểu dữ liệu đều phải qua. Các ca API dùng kho dữ liệu mô phỏng, không kiểm tra đăng nhập hoặc khôi phục trên bản demo. Lệnh **pnpm dev** ở thư mục gốc chỉ mở trang giới thiệu. Nếu muốn mở game khách trên máy, dùng **pnpm --filter @scammaze/game dev**, sau đó mở **http://localhost:5174/**. Chưa có biến VITE_ thì không có nút đăng nhập cloud.

## 3. Dữ liệu dùng trong các bước sau

Bản lưu Chương 1 dùng định dạng V3, gồm phiên bản nội dung, tối đa 1.000 hành động đã được chấp nhận và vị trí, góc nhìn nếu hợp lệ. AWS chỉ nhận bản V3 tương thích, tối đa **50 KiB**, và giữ một bản cho mỗi tài khoản. Bản lưu có thể chứa chữ người chơi nhập trong mục luận văn. Khách lưu trên trình duyệt bằng `localStorage`. Tiến trình không tự gửi lên AWS nếu người chơi chưa bật tự lưu; bài lab chỉ thử cách lưu thủ công.

Tiếp theo: [phát hành chế độ khách trên Vercel](../5.5-local-development/).
