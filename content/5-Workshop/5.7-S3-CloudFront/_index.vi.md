---
title: "Kết nối Vercel và bản chạy local"
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

## Bước 1. Lấy ba giá trị từ CloudFormation

Mở **CloudFormation → Stacks → [STACK_NAME] → Outputs** sau khi [stack hoàn tất](../5.6-aws-preparation/).

| Tên biến | Giá trị trong Outputs | Dạng giá trị |
| --- | --- | --- |
| VITE_CLOUD_SAVE_API | CloudSaveApi | Địa chỉ HTTPS của execute-api, không thêm /v1/save hoặc /prod. |
| VITE_COGNITO_DOMAIN | CognitoDomain | Địa chỉ HTTPS của trang đăng nhập trên auth.ap-southeast-1.amazoncognito.com, không phải issuer cognito-idp. |
| VITE_COGNITO_CLIENT_ID | CognitoClientId | App client ID, không phải CognitoPool. |

Hai địa chỉ chỉ gồm giao thức và tên miền, không thêm đường dẫn. Ba giá trị này xuất hiện trong bản game chạy trên trình duyệt. Không đặt mật khẩu, thông tin xác thực AWS, client secret hay token trong biến VITE_.

## Bước 2. Nhập ba biến vào Vercel

1. Trong [Vercel Dashboard](https://vercel.com/dashboard), mở **dự án game** đã tạo ở [mục 5.5](../5.5-local-development/).
2. Vào **Settings → Environment Variables → Add New**. Điền **Name** bằng tên biến ở cột đầu tiên và **Value** bằng giá trị tương ứng từ CloudFormation.
3. Chọn môi trường **Production** rồi lưu. Lặp lại cho đến khi danh sách có đủ ba biến.

{{< figure src="images/workshop/02-vercel-env.png" alt="Ba biến môi trường của bản Production; giá trị được ẩn." caption="Ba biến môi trường của bản Production; giá trị được ẩn." >}}

## Bước 3. Triển khai lại và kiểm tra nút đăng nhập

1. Mở **Deployments**, chọn bản **Production** của nhánh lab. Bấm **… → Redeploy** rồi xác nhận. Bản đã dựng trước đó không tự nhận các biến mới.
2. Đợi **Ready**, kiểm tra lại nhánh trong **Source**, rồi mở tên miền HTTPS Production.
3. Ở góc dưới bên phải menu, kiểm tra nút **Đăng nhập để lưu đám mây**. Nếu game mở được nhưng không có nút, quay lại Bước 2 để kiểm tra tên, giá trị và phạm vi **Production** của cả ba biến.

{{< figure src="images/workshop/01-vercel-ready.png" alt="Vercel: bản Production từ main đã ở trạng thái Ready." caption="Vercel: bản Production từ main đã ở trạng thái Ready." >}}

## Bước 4 (không bắt buộc). Chạy game trên máy cá nhân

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
