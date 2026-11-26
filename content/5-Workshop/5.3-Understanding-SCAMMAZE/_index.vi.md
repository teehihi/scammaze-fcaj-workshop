---
title: "Tìm hiểu SCAMMAZE"
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

## Sơ đồ kho mã

| Mã nguồn | Vai trò |
| --- | --- |
| [apps/landing/src/App.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/landing/src/App.tsx) | Trang giới thiệu và trình bày sản phẩm độc lập. |
| [apps/game/src/app/App.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/app/App.tsx) | Điểm vào, điều hướng, tải cảnh, cài đặt và chuyển phiên game. |
| [apps/game/src/game/core/GameCanvas.tsx](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/core/GameCanvas.tsx) | Dựng cảnh Three.js qua React Three Fiber. |
| [packages/shared-types/src/index.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/packages/shared-types/src/index.ts) | Hợp đồng kiểu TypeScript dùng chung. |
| [apps/game/src/game/narrative/reducer.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/reducer.ts) | Thay đổi trạng thái cốt truyện theo quy tắc xác định và hành động hợp lệ. |
| [apps/game/src/game/narrative/chapter1/scenario.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/chapter1/scenario.ts) | Định nghĩa tình huống chương 1. |
| [apps/game/src/game/saves/saveGame.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/saveGame.ts) | Lớp localStorage và phân tích bản lưu theo phiên bản. |
| [apps/game/src/game/saves/chapterProgress.ts](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/chapterProgress.ts) | Kiểm tra và phát lại hành động để khôi phục tiến độ. |

## Theo dõi một lượt chơi

Chọn **New Game** từ menu. Đoạn mở đầu ở khu phố dẫn vào căn hộ để chơi chương. Kiểm tra manh mối và nhật ký thiết bị, đối chiếu với lời người gọi. Quan sát chứng cứ, suy luận và quyết định ảnh hưởng thế nào đến phần tổng kết. Vào chương 1 qua luồng game. Đường dẫn `/roomv2` trực tiếp mở cảnh phòng riêng.

Bản lưu v3 có `formatVersion`, `contentVersion`, checkpoint và danh sách hành động hợp lệ có giới hạn. Nội dung phiên bản cũ được báo không tương thích. Khi trình duyệt chặn lưu trữ, game vẫn chạy nhưng khả năng tiếp tục sau đó bị hạn chế.

## Kiểm thử hiện có

Dự án dùng Vitest cho kiểm thử đơn vị, thành phần và thuộc tính. Bắt đầu với [các lượt chơi chương 1](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/narrative/chapter1/playthroughs.test.ts) và [phát lại checkpoint](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/apps/game/src/game/saves/chapterProgress.test.ts). Đối chiếu với các bước kiểm tra trình duyệt trong bài kiểm chứng.
