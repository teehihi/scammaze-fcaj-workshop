---
title: "Điều kiện tiên quyết"
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

## Frontend cục bộ

| Công cụ | Yêu cầu |
| --- | --- |
| Git | Clone và checkout phiên bản mã nguồn trong hướng dẫn. Git LFS lưu mô hình nguồn trong `apps/game/assets-src`. Dùng checkout LFS thông thường khi cần các tệp đó. |
| Node.js | Manifest gốc yêu cầu `>=22.12.0`. |
| pnpm | Manifest gốc khóa phiên bản `10.26.0`. |
| Trình duyệt | Dùng trình duyệt máy tính có WebGL, JavaScript, lưu trữ cục bộ, bàn phím và chuột để chơi game. |

Chạy `git --version`, `node --version` và `pnpm --version` trước khi cài. Giữ nguyên lockfile và dùng thư mục có quyền ghi, đủ chỗ cho tài nguyên 3D và kho pnpm. Xem [manifest workspace](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/package.json) và [quy tắc Git LFS](https://github.com/teehihi/scam-maze/blob/307619b0b9ccf1fd00b0c01b6400494835d899c5/.gitattributes).

## Lab AWS tương lai

**PLANNED.** Chuẩn bị tài khoản AWS sandbox đã được duyệt, role triển khai, AWS CLI v2 và AWS SAM CLI. Ghi phiên bản CLI bằng `aws --version` và `sam --version` khi thực hành. Kiểm tra profile và tài khoản bằng `aws sts get-caller-identity --profile <lab-profile>` trước khi thay đổi. Xác nhận Region, hạn mức và quyền cho stack SAM, phân phối tĩnh, danh tính, dữ liệu, giám sát và cảnh báo ngân sách. Dự toán dùng Singapore. Xem [cài AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) và [cài SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).
