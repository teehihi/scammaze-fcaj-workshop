---
title: "API Gateway và Lambda"
weight: 8
chapter: false
pre: " <b> 5.8. </b> "
---

1. Console → **API Gateway** → **APIs** → mở HTTP API có endpoint khớp **CloudSaveApi** (hoặc từ CloudFormation **Resources → ProgressApi**). Bên trái mở **Routes**. Thấy **GET /v1/save**, **PUT /v1/save**, **DELETE /v1/save**. Chọn một route, phần integration phải trỏ Lambda của stack; API dùng stage **$default**, không thêm /prod vào URL.
2. Bên trái **Authorization** → xem tab **Attach authorizers to routes**. Lần lượt chọn từng method của /v1/save, đối chiếu authorizer **CognitoUser** hoặc tên vật lý tương ứng, và **Authorization scopes → scammaze-save/progress**. Tab **Manage authorizers** cho xem **Issuer** là URL Cognito user pool (cognito-idp...) và **Audience** đúng CognitoClientId. Không copy access token từ DevTools để làm minh chứng. Không đổi thành open/public chỉ để chạy thử.
3. Mở **CORS** → kiểm **Access-Control-Allow-Origin** chỉ chứa localhost:5175 và hostname Vercel đã cấu hình; không có "*". **Methods** GET, PUT, DELETE, OPTIONS; **Headers** authorization, content-type. CORS là quy tắc trình duyệt, không thay xác thực tài khoản.
4. Kiểm route thất bại an toàn (không token): Terminal trên máy làm lab, set API_URL bằng output **CloudSaveApi** rồi chạy dòng dưới. Mong đợi **401**; đừng gửi header Authorization thật trong ảnh. **403** có thể do cấu hình gateway/URL; nếu không thấy 401 hãy kiểm trước khi ghi nhận.

~~~bash
curl -s -o /dev/null -w '%{http_code}\n' "$API_URL/v1/save"
~~~

**Kết quả:** ba route nhất quán, JWT scope đúng, CORS chỉ các origin cho phép.

**Ảnh 06 · 06-api-gateway-routes.png:** đủ 3 phương thức. **Chờ ảnh.**

**Ảnh 07 · 07-api-gateway-jwt-scope.png:** route gắn authorizer và scope, không token. **Chờ ảnh.**

**Ảnh 08 · 08-api-gateway-cors.png:** hai origins, methods và headers. **Chờ ảnh.**

[AWS API Gateway: JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) · [CORS cho HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html).

## Xác minh Lambda

**Lambda → Functions → scammaze-fcaj-cloud-save-save**. Tab **Code → Runtime settings**: Node.js 22.x; handler **index.handler**. Tab **Configuration → General configuration**: memory 256 MB, timeout 10 s. Tab **Configuration → Environment variables**: **TABLE_NAME** đúng SaveTable; không có secret. Tab **Configuration → Permissions**: mở execution role để thấy GetItem/PutItem/DeleteItem giới hạn ở một bảng, và ghi CloudWatch Logs ở đúng log group. Không dùng **Test** để giả JWT rồi tuyên bố đã kiểm API Gateway; kiểm thật qua game ở bước 08.

**Ảnh 09 · 09-lambda-runtime.png:** runtime và handler; bấm từng tab để kiểm memory/timeout. **Chờ ảnh.**
