---
title: "Kiểm tra API Gateway và Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

## 1. Kiểm ba phương thức, authorizer và CORS trong Console

1. **CloudFormation → Stacks → [STACK_NAME] → Resources → ProgressApi**: bấm Physical ID. Hoặc mở **API Gateway → APIs → [HTTP API]** có endpoint khớp output **CloudSaveApi**.
2. **Routes**: chọn lần lượt **GET /v1/save**, **PUT /v1/save**, **DELETE /v1/save**. Cả ba dùng cùng integration Lambda. **Stages**: stage **$default**; không thêm /prod vào địa chỉ.
3. **Authorization → Attach authorizers to routes**: mỗi route có JWT authorizer **CognitoUser**, scope **scammaze-save/progress**. **Manage authorizers**: Identity source **$request.header.Authorization**, issuer **https://cognito-idp.ap-southeast-1.amazonaws.com/[CognitoPool]**, audience **CognitoClientId**. Đây là issuer, không dùng URL trang đăng nhập Cognito làm issuer.
4. **CORS**: Allowed origins **http://localhost:5174** và URL Production HTTPS đã đăng ký, không có dấu / cuối hoặc wildcard. Allowed methods **DELETE, GET, OPTIONS, PUT**; allowed headers **authorization, content-type**. CORS không thay JWT.

{{< figure src="images/workshop/07-api-routes.png" alt="Ba phương thức GET, PUT và DELETE trên /v1/save." caption="Ba phương thức GET, PUT và DELETE trên /v1/save." >}}

{{< figure src="images/workshop/08-api-jwt.png" alt="Ba route gắn JWT authorizer; màn hình chi tiết của GET hiển thị scope scammaze-save/progress." caption="Ba route gắn JWT authorizer; màn hình chi tiết của GET hiển thị scope scammaze-save/progress." >}}

{{< figure src="images/workshop/09-api-cors.png" alt="CORS cho localhost:5174 và đúng domain Production của game." caption="CORS cho localhost:5174 và đúng domain Production của game." >}}

## 2. Chạy kiểm tra HTTP mà không cần token thật

Dùng terminal đã có **AWS_REGION** và **STACK_NAME**. Lệnh tự lấy API Gateway URL và domain được phép từ stack; không cần sao chép token.

~~~bash
export API_URL="$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$AWS_REGION" \
  --query "Stacks[0].Outputs[?OutputKey=='CloudSaveApi'].OutputValue | [0]" --output text)"
export GAME_ORIGIN="$(aws cloudformation describe-stacks \
  --stack-name "$STACK_NAME" --region "$AWS_REGION" \
  --query "Stacks[0].Parameters[?ParameterKey=='AdditionalGameOrigin'].ParameterValue | [0]" --output text)"

printf 'GET without token: '
curl -sS -o /dev/null -w '%{http_code}\n' "$API_URL/v1/save"
printf 'GET with a deliberately invalid token: '
curl -sS -o /dev/null -w '%{http_code}\n' \
  -H 'Authorization: Bearer invalid-workshop-test-token' "$API_URL/v1/save"

for ORIGIN in http://localhost:5174 "$GAME_ORIGIN" https://blocked.example.invalid; do
  printf '\nOrigin: %s\n' "$ORIGIN"
  curl -sS -D - -o /dev/null -X OPTIONS "$API_URL/v1/save" \
    -H "Origin: $ORIGIN" \
    -H 'Access-Control-Request-Method: PUT' \
    -H 'Access-Control-Request-Headers: authorization,content-type' \
    | awk 'NR==1 || tolower($0) ~ /^access-control-allow-(origin|methods|headers):/'
done
~~~

Nếu gói AWS ở 5.6 không có AdditionalGameOrigin (chỉ khi bạn chủ động làm lab local), bỏ origin Production rỗng khỏi vòng lặp; hai trường hợp chính vẫn chạy. Nếu API_URL là None, không chạy curl; kiểm lại region, stack name và Outputs.

| Trường hợp | Kết quả |
| --- | --- |
| GET không có token hoặc token giả | **401 Unauthorized** trong cả hai. |
| OPTIONS từ localhost:5174 | **204**, có Access-Control-Allow-Origin: http://localhost:5174. |
| OPTIONS từ Production đã cấu hình | **204**, có Access-Control-Allow-Origin bằng đúng URL Production. |
| OPTIONS từ blocked.example.invalid | AWS có thể trả **204**, nhưng **không có** Access-Control-Allow-Origin, nên browser không cho ứng dụng từ origin đó đọc phản hồi. |

Hai lần 401 chỉ kiểm cổng từ chối token không hợp lệ. Để kiểm access token hợp lệ, dùng game ở [5.12](../5.12-testing/); không đưa token thật vào Terminal hoặc ghi vào tài liệu.

## 3. Kiểm cấu hình chạy Lambda

**CloudFormation → Resources → Handler → Physical ID** mở đúng Lambda theo tên **[STACK_NAME]-save**. **Code → Runtime settings**: Node.js 22.x và handler **index.handler**. **Configuration → General configuration**: **256 MB**, **10 giây**. **Configuration → Environment variables**: **TABLE_NAME = SaveTable**. **Configuration → Permissions → Execution role**: quyền GetItem/PutItem/DeleteItem giới hạn ở bảng lưu và quyền ghi log group của hàm. Không dùng Lambda console **Test** để thay cho authorizer của API.

~~~bash
aws lambda get-function-configuration \
  --function-name "$STACK_NAME-save" --region "$AWS_REGION" \
  --query '{Runtime:Runtime,Handler:Handler,MemoryMB:MemorySize,TimeoutSeconds:Timeout,Architecture:Architectures[0]}' \
  --output table
~~~

**Kết quả của stack lab:** nodejs22.x, index.handler, 256, 10, x86_64. Tiếp theo [kiểm Cognito và tạo tài khoản](../5.9-dynamodb-cognito/).

[AWS HTTP API JWT](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [AWS HTTP API CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html).

{{< figure src="images/workshop/10-lambda-runtime.png" alt="Runtime Node.js 22.x, handler index.handler và kiến trúc x86_64." caption="Runtime Node.js 22.x, handler index.handler và kiến trúc x86_64." >}}

{{< figure src="images/workshop/11-lambda-config.png" alt="Cấu hình Lambda: 256 MB bộ nhớ, thời gian chờ 10 giây." caption="Cấu hình Lambda: 256 MB bộ nhớ, thời gian chờ 10 giây." >}}
