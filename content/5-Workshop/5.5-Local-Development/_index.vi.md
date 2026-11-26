---
title: "Phát triển cục bộ"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

## Cài đặt

Dùng phiên bản mã nguồn đã chốt và chạy lệnh từ thư mục gốc của workspace. Nếu chỉ cần tài nguyên lúc chạy và đã cài Git LFS, có thể thêm `GIT_LFS_SKIP_SMUDGE=1` trước từng lệnh clone và checkout để bỏ tải mô hình nguồn. Tệp chạy thực tế trong `apps/game/public` được quản lý riêng.


```bash
git clone https://github.com/teehihi/scam-maze.git
cd scam-maze
git checkout 307619b0b9ccf1fd00b0c01b6400494835d899c5
pnpm install --frozen-lockfile
```

## Chạy hai ứng dụng

- Game: `pnpm dev:game`. Mở địa chỉ loopback Vite in cho cổng **5174**. Chọn **New Game**, hoàn thành đoạn mở đầu để vào chương 1.
- Trang giới thiệu: mở terminal thứ hai, chạy `pnpm dev:landing`. Vite thường dùng cổng **5173**. Nếu cổng thay đổi, dùng địa chỉ Vite in ra.
- Chạy riêng bộ kiểm thử game bằng `pnpm --filter @scammaze/game test`.

## Kiểm thử và dựng


```bash
pnpm test
pnpm typecheck
pnpm build:landing
pnpm build:game
```

`pnpm build` cũng dựng toàn bộ workspace. Kết quả Vite nằm ở `apps/landing/dist` và `apps/game/dist`. Kiểm tra nhanh bản dựng tại máy bằng `pnpm --filter @scammaze/game preview` hoặc `pnpm --filter @scammaze/landing preview`. Dùng URL in trong terminal.

Tham khảo [script workspace](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/package.json), [script game](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/package.json) và [script trang giới thiệu](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/landing/package.json).
