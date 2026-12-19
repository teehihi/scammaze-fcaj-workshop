---
title: "Đưa game lên Vercel"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

1. [Vercel Dashboard](https://vercel.com/dashboard) → **Add New… → Project** → **Import Git Repository**. Chọn **teehihi/scam-maze-v2** hoặc fork V2 của bạn. Bấm **Import** đúng repo. Không sửa project landing **scammaze** của bản Kiroween.
2. Trang **Configure Project**: nhập tên riêng, **Framework Preset: Vite**, **Root Directory → Edit → apps/game → Continue**. Kiểm output **dist** và build command **pnpm run build** của package game (giữ mặc định nếu hiển thị đúng). Với monorepo, ở **Settings → Build and Deployment** (một số giao diện đặt Root Directory dưới **General**) kiểm **Include source files outside of the Root Directory in the Build Step** để đọc pnpm workspace và shared-types. **Production Branch: main** trong **Settings → Environments → Production** hoặc **Settings → Git**, tùy giao diện. Nếu chưa có AWS outputs, bấm **Deploy** để lấy hostname ổn định rồi làm bước 02.
3. Chọn project V2 game → **Settings → Environment Variables → Add New**. Mỗi dòng lưu vào **Production**. **Không** đặt password, AWS key, Cognito token hay client secret ở nhóm VITE_. Value không có dấu / cuối đối với hai URL; API base không thêm /v1/save.

| Name | Giá trị từ CloudFormation Outputs |
| --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi, URL HTTPS execute-api |
| VITE_COGNITO_DOMAIN | CognitoDomain, URL HTTPS auth.<region>.amazoncognito.com |
| VITE_COGNITO_CLIENT_ID | CognitoClientId, không phải User Pool ID |

4. **Deployments** → chọn bản **Production** của main → menu **… → Redeploy** → xác nhận Production. Thay biến không sửa build cũ; phải đợi bản mới **Ready**. Đối chiếu repo, branch, SHA đang chạy trước khi ghi minh chứng. Dùng hostname Production ổn định, không chọn URL riêng của commit cho callback. Nếu deployed nhưng thấy landing thay vì game, kiểm Root Directory; thiếu nút đăng nhập thì kiểm Production variables, build mới và HTTPS origin.
5. Mở [bản demo](https://scammaze-fcaj-demo.vercel.app/). Nếu tự redeploy lên hostname khác, cập nhật **AdditionalGameOrigin** trong SAM để sửa cả callback Cognito lẫn API CORS, rồi kiểm lại. Không nới CORS thành wildcard.

**Kết quả:** V2 game được deploy từ main; trang chủ có nút cloud sign-in, không nhầm trang giới thiệu.

**Ảnh 12 · 12-vercel-repo-root.png:** repo V2 và apps/game. **Chờ ảnh.**

**Ảnh 13 · 13-vercel-env-names.png:** chỉ ba tên và nhãn Production; che Values. **Chờ ảnh.**

**Ảnh 14 · 14-vercel-production-deploy.png:** Ready, Production, Git SHA và tên V2 game; không lấy screenshot deployment landing. **Chờ ảnh.**

[Vercel: Git deployments](https://vercel.com/docs/git) · [Monorepo FAQ](https://vercel.com/docs/monorepos/monorepo-faq) · [Environment Variables](https://vercel.com/docs/environment-variables).
