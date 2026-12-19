---
title: "Triển khai SCAMMAZE lên Vercel"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

Ở mục này, bạn sẽ triển khai game lên Vercel để lấy địa chỉ HTTPS dùng khi cấu hình Cognito và API Gateway. Game sẽ chạy ở chế độ khách; phần lưu lên AWS được thêm sau.

## Bước 1. Nhập kho mã từ GitHub

1. Mở [Vercel Dashboard](https://vercel.com/dashboard) và đăng nhập.
2. Chọn **Add New… → Project**.
3. Trong **Import Git Repository**, tìm bản fork **YOUR_GITHUB_USERNAME/scam-maze-v2**, rồi bấm **Import**. Nếu kho mã không xuất hiện, mở **Adjust GitHub App Permissions** và cấp quyền cho Vercel đọc bản fork của bạn.

## Bước 2. Cấu hình bản dựng của game

Trên màn hình **Configure Project**, điền các mục sau:

| Trường trên Vercel | Giá trị |
| --- | --- |
| Project Name | Tên riêng, ví dụ `scammaze-cloud-save-lab-yourname` |
| Framework Preset | **Vite** |
| Root Directory | Bấm **Edit**, chọn **apps/game**, rồi bấm **Continue** |
| Build Command | `pnpm run build` |
| Output Directory | `dist` |
| Install Command | Giữ mặc định để Vercel cài theo `pnpm-lock.yaml` |
| Environment Variables | Chưa thêm biến Cloud Save ở bước này |

Bấm **Deploy** để tạo dự án. Bản dựng đầu tiên có thể lấy nhánh mặc định của fork. Chọn lại nhánh ở bước sau trước khi kiểm tra kết quả.

## Bước 3. Chọn nhánh Production và triển khai

1. Vào **Settings → Build and Deployment**. Kiểm tra lại **Root Directory** là **apps/game** và bật **Include source files outside of the Root Directory in the Build Step** để bản dựng đọc được các gói dùng chung. Nếu mục **Node.js Version** có **24.x**, chọn phiên bản này.
2. Vào **Settings → Environments → Production → Branch Tracking** và chọn nhánh đã đẩy ở mục 5.3 (`LAB_BRANCH`, mặc định **fcaj-cloud-save-lab**). Bản demo của nhóm vẫn theo nhánh **main**.
3. Mở **Deployments**, bấm **…** trên đầu trang rồi chọn **Create Deployment**. Nhập tên nhánh `LAB_BRANCH` đã chọn ở bước trước vào **Git Reference**, rồi xác nhận.

Nếu không thấy **Create Deployment**, mở terminal ở đúng nhánh lab và chạy các lệnh sau. Commit rỗng không đổi mã; lệnh cuối kiểm tra mã nguồn vẫn giống mốc đã chốt. Nếu Vercel bỏ qua bản dựng không đổi tệp, dùng **Create Deployment** để chọn nhánh hoặc commit trực tiếp.

~~~bash
git commit --allow-empty -m "Build the workshop guest baseline on Vercel"
git push
git diff --exit-code "$LAB_REV" HEAD
~~~

## Bước 4. Mở game và ghi lại địa chỉ HTTPS

1. Trong **Deployments**, chọn bản có nhãn **Production** và trạng thái **Ready**. Mở **Source** để xác nhận Vercel lấy đúng fork và nhánh `LAB_BRANCH` bạn đã chọn.
2. Vào **Settings → Domains** và mở tên miền ổn định của dự án, ví dụ **tên-project.vercel.app**. Không lấy URL riêng của một bản Preview.
3. Tại menu SCAMMAZE, bấm **TRÒ CHƠI MỚI** và kiểm tra vào được Chương 1. Chưa có nút lưu đám mây là đúng ở bước này. Nếu thấy trang giới thiệu thay vì menu game, kiểm tra lại **Root Directory = apps/game**.
4. Trong cùng cửa sổ terminal, đặt `GAME_ORIGIN` bằng địa chỉ Production của bạn, không thêm dấu `/` cuối.

~~~bash
export GAME_ORIGIN=https://YOUR_PROJECT.vercel.app
~~~

**Kết quả cần đạt:** Game chạy ở chế độ khách trên tên miền Production. Giữ cửa sổ terminal để dùng `GAME_ORIGIN` ở bước [triển khai AWS bằng SAM](../5.6-aws-preparation/).

[Vercel: triển khai từ Git và chọn nhánh Production](https://vercel.com/docs/git) · [Vercel: cấu hình monorepo](https://vercel.com/docs/monorepos/monorepo-faq).
