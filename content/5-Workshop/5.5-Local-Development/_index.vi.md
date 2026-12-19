---
title: "Đưa bản khách lên Vercel"
weight: 5
chapter: false
pre: " <b> 5.5. </b> "
---

## 1. Import đúng ứng dụng game

1. [Vercel Dashboard](https://vercel.com/dashboard) → **Add New… → Project** → **Import Git Repository**. Nếu chưa thấy fork, dùng **Adjust GitHub App Permissions** hoặc phần cài đặt Git của Vercel để cho phép truy cập fork đó. Chọn **YOUR_GITHUB_USERNAME/scam-maze-v2 → Import**.
2. Ở **Configure Project**, đặt tên project riêng, ví dụ **scammaze-cloud-save-lab-yourname**. Chọn **Framework Preset: Vite**, **Root Directory → Edit → apps/game → Continue**. **Build Command:** pnpm run build. **Output Directory:** dist. Dùng cài đặt gói mặc định dựa trên pnpm-lock.yaml; không thêm 3 biến VITE_ của Cloud Save ở bước này.
3. Bấm **Deploy** để tạo project. Lần đầu Vercel có thể lấy main mặc định của fork. Chưa lấy kết quả bản dựng đó làm kiểm thử đúng commit.
4. Trong project → **Settings → Build and Deployment**, kiểm **Include source files outside of the Root Directory in the Build Step** trong cấu hình Root Directory để build đọc workspace. Chọn **Node.js Version: 24.x** nếu hiện lựa chọn này. **Settings → Environments → Production → Branch Tracking**: chọn **fcaj-cloud-save-lab** (với bản demo nhóm, production branch là **main**).
5. Tạo một deployment từ nhánh đã cấu hình: project → **Deployments → Create Deployment**, nhập **fcaj-cloud-save-lab** làm Git Reference. Nếu dashboard không có nút này, tại nhánh lab chạy:

~~~bash
git commit --allow-empty -m "Build the workshop guest baseline on Vercel"
git push
git diff --exit-code "$LAB_REV" HEAD
~~~

Commit rỗng kích hoạt build; lệnh cuối không in diff vì mã vẫn cùng nội dung với mốc lab. Nếu không dùng commit rỗng, deployment có thể trực tiếp chỉ vào commit **8ec0b60**.

## 2. Lấy origin ổn định trước khi tạo Cognito

1. Trong **Deployments**, đợi **Ready** và nhãn **Production**, đối chiếu **Source** trỏ đúng fork/branch vừa thiết lập. Trong **Settings → Domains**, mở tên miền **tên-project.vercel.app** ổn định, không dùng URL preview ngẫu nhiên có hash.
2. Trên website, phải thấy menu SCAMMAZE có **TRÒ CHƠI MỚI**. Bấm để xác nhận vào được cảnh Chapter 1; chưa có nút Cloud Save là đúng. Nếu thấy trang giới thiệu, kiểm lại **Root Directory = apps/game**.
3. Ghi URL Production **không có dấu / cuối**. Trong cùng terminal, thay ví dụ bằng URL của bạn trước khi tiếp tục:

~~~bash
export GAME_ORIGIN=https://YOUR_PROJECT.vercel.app
~~~

**Kết quả:** có bản khách chạy trên đúng URL sẽ dùng đăng nhập. Tiếp theo [triển khai AWS](../5.6-aws-preparation/); không quay lại import Vercel lần thứ hai.

[Vercel: chọn nhánh Production và tạo deployment từ Git](https://vercel.com/docs/git) · [Vercel: cấu hình monorepo](https://vercel.com/docs/monorepos/monorepo-faq).
