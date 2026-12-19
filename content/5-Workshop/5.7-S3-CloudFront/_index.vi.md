---
title: "Kết nối Vercel và bản chạy local"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

## 1. Lấy đúng ba giá trị cấu hình

Mở **CloudFormation → Stacks → [STACK_NAME] → Outputs** sau khi [stack hoàn tất](../5.6-aws-preparation/).

| Tên biến | Lấy từ output | Dạng giá trị |
| --- | --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi | Origin HTTPS của execute-api, không nối /v1/save hoặc /prod. |
| VITE_COGNITO_DOMAIN | CognitoDomain | Origin HTTPS trên auth.ap-southeast-1.amazoncognito.com, không phải issuer cognito-idp. |
| VITE_COGNITO_CLIENT_ID | CognitoClientId | App client ID, không phải CognitoPool. |

Hai URL là **origin** và không cần dấu / cuối. Đây là cấu hình frontend công khai; client code không cần secret. Không đưa password, AWS credential hay token vào biến VITE_.

## 2. Cấu hình Vercel Production

1. [Vercel Dashboard](https://vercel.com/dashboard) → chọn **project game** đã tạo ở [5.5](../5.5-local-development/) → **Settings → Environment Variables → Add New**. Thêm lần lượt cả ba biến từ bảng vào phạm vi **Production**.
2. **Deployments** → chọn bản guest có **Production** của branch lab → menu **… → Redeploy** → xác nhận. Đổi env không thay bản đã build. Chờ **Ready**, đối chiếu Source/branch và mở lại đúng HTTPS Production stable origin.
3. Ở góc dưới bên phải menu, khách nhìn thấy **Đăng nhập để lưu đám mây**. Nếu không thấy, kiểm phạm vi Production, giá trị bảng và bản Redeploy mới; game vẫn chạy khách khi thiếu cấu hình.

{{< figure src="images/workshop/02-vercel-env.png" alt="Ba biến môi trường của bản Production; giá trị được ẩn." caption="Ba biến môi trường của bản Production; giá trị được ẩn." >}}

{{< figure src="images/workshop/01-vercel-ready.png" alt="Vercel: bản Production từ main đã ở trạng thái Ready." caption="Vercel: bản Production từ main đã ở trạng thái Ready." >}}

## 3. Cấu hình máy local nếu cần

Tại thư mục gốc repo, với cùng biến **STACK_NAME** và **AWS_REGION** từ 5.6, sao chép khối lệnh này. Nó đọc output thật; không ghi đè file đang có.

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

Nếu file đã có, sửa riêng ba dòng tương ứng theo bảng. Không commit file local và khởi động lại Vite sau khi sửa.

~~~bash
pnpm --filter @scammaze/game dev
~~~

**Kết quả:** web local mở ở **http://localhost:5174/**, nút đăng nhập xuất hiện khi đủ ba biến hợp lệ. Nếu cổng bận, dừng dev server cũ thay vì đổi cổng; **http://127.0.0.1:5174** không khớp callback **http://localhost:5174/**. Khi thử điện thoại/máy khác, dùng URL HTTPS Production.

Tiếp theo [kiểm tra API và Lambda](../5.8-api-gateway-lambda/). [Vercel: biến môi trường](https://vercel.com/docs/environment-variables).
