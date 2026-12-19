---
title: "Kết nối Vercel và bản chạy local"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

## 1. Lấy ba giá trị từ CloudFormation

Mở **CloudFormation → Stacks → [STACK_NAME] → Outputs** sau khi [stack hoàn tất](../5.6-aws-preparation/).

| Tên biến | Giá trị trong Outputs | Dạng giá trị |
| --- | --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi | Địa chỉ HTTPS của execute-api, không thêm /v1/save hoặc /prod. |
| VITE_COGNITO_DOMAIN | CognitoDomain | Địa chỉ HTTPS của trang đăng nhập trên auth.ap-southeast-1.amazoncognito.com, không phải issuer cognito-idp. |
| VITE_COGNITO_CLIENT_ID | CognitoClientId | App client ID, không phải CognitoPool. |

Hai địa chỉ chỉ gồm giao thức và tên miền, không thêm đường dẫn. Ba giá trị này xuất hiện trong bản game chạy trên trình duyệt. Không đặt mật khẩu, thông tin xác thực AWS, client secret hay token trong biến VITE_.

## 2. Cấu hình Vercel Production

1. [Vercel Dashboard](https://vercel.com/dashboard) → chọn **project game** đã tạo ở [5.5](../5.5-local-development/) → **Settings → Environment Variables → Add New**. Thêm lần lượt cả ba biến từ bảng vào phạm vi **Production**.
2. Trong **Deployments**, chọn bản **Production** chạy chế độ khách của nhánh lab. Mở **… → Redeploy** và xác nhận. Đợi trạng thái **Ready**, kiểm tra đúng nhánh trong **Source**, rồi mở lại URL HTTPS của bản Production. Chỉ đổi biến môi trường không cập nhật bản game đã dựng.
3. Ở góc dưới bên phải menu, người chơi chưa đăng nhập sẽ thấy **Đăng nhập để lưu đám mây**. Nếu không thấy, kiểm tra cả ba biến có đúng giá trị, được đặt cho **Production** và bản mới đã dựng xong. Game vẫn mở ở chế độ khách nếu thiếu cấu hình.

{{< figure src="images/workshop/02-vercel-env.png" alt="Ba biến môi trường của bản Production; giá trị được ẩn." caption="Ba biến môi trường của bản Production; giá trị được ẩn." >}}

{{< figure src="images/workshop/01-vercel-ready.png" alt="Vercel: bản Production từ main đã ở trạng thái Ready." caption="Vercel: bản Production từ main đã ở trạng thái Ready." >}}

## 3. Cấu hình máy local nếu cần

Từ thư mục gốc của dự án, chạy các lệnh sau trong cửa sổ terminal đã đặt **STACK_NAME** và **AWS_REGION** ở mục 5.6. Các lệnh lấy giá trị từ stack và không ghi đè tệp đang có.

~~~bash
cf_output() {
  aws cloudformation describe-stacks --stack-name "$STACK_NAME" \
    --region "$AWS_REGION" \
    --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue | [0]" \
    --output text
}
export API_URL="$(cf_output CloudSaveApi)"
export COGNITO_ORIGIN="$(cf_output CognitoDomain)"
export COGNITO_CLIENT_ID="$(cf_output CognitoClientId)"

for value in "$API_URL" "$COGNITO_ORIGIN" "$COGNITO_CLIENT_ID"; do
  if [ -z "$value" ] || [ "$value" = "None" ]; then
    echo "Missing CloudFormation output: check AWS sandbox, region and stack." >&2
    break
  fi
done

if [ ! -e apps/game/.env.local ] \
   && [ -n "$API_URL" ] && [ "$API_URL" != None ] \
   && [ -n "$COGNITO_ORIGIN" ] && [ "$COGNITO_ORIGIN" != None ] \
   && [ -n "$COGNITO_CLIENT_ID" ] && [ "$COGNITO_CLIENT_ID" != None ]; then
  printf 'VITE_CLOUD_SAVE_API=%s\nVITE_COGNITO_DOMAIN=%s\nVITE_COGNITO_CLIENT_ID=%s\n' \
    "$API_URL" "$COGNITO_ORIGIN" "$COGNITO_CLIENT_ID" > apps/game/.env.local
fi
~~~

Nếu đã có `apps/game/.env.local`, chỉ sửa ba dòng tương ứng theo bảng. Không đưa tệp này vào Git. Khởi động lại Vite sau khi sửa.

~~~bash
pnpm --filter @scammaze/game dev
~~~

**Kiểm tra:** Bản game trên máy mở ở **http://localhost:5174/**, nút đăng nhập xuất hiện khi đủ ba biến hợp lệ. Nếu cổng bận, dừng dev server cũ thay vì đổi cổng; **http://127.0.0.1:5174** không khớp callback **http://localhost:5174/**. Khi thử điện thoại/máy khác, dùng URL HTTPS Production.

Tiếp theo [kiểm tra API và Lambda](../5.8-api-gateway-lambda/). [Vercel: biến môi trường](https://vercel.com/docs/environment-variables).
