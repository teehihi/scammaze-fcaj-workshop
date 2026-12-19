---
title: "Triển khai AWS với SAM"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

Mở terminal đang đứng ở gốc **scam-maze-v2** sau [bản Vercel khách](../5.5-local-development/). Nếu chỉ kiểm bản nhóm đã triển khai, mở stack **scammaze-fcaj-cloud-save** và bỏ qua lệnh tạo stack.

## 1. Đóng gói hàm và xác thực template

~~~bash
export STACK_NAME=scammaze-cloud-save-lab
export LOGIN_PREFIX=YOUR_UNIQUE_LOWERCASE_PREFIX
export PUBLIC_SIGNUP=false

node --test infrastructure/fcaj-cloud-save/api.test.mjs
sh infrastructure/fcaj-cloud-save/build.sh
test -s infrastructure/fcaj-cloud-save/.build/index.js

sam validate --lint \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region "$AWS_REGION"
~~~

**LOGIN_PREFIX**: dùng chữ thường, số và dấu gạch nối; đầu/cuối là chữ hoặc số. Chọn prefix riêng chưa được dùng trong region. **PUBLIC_SIGNUP**: giữ false để admin quản lý tài khoản; chỉ chuyển true khi sandbox của bạn được phép tự đăng ký, với xác minh email. **GAME_ORIGIN** đã lấy ở 5.5, ví dụ https://ten-project.vercel.app, không có dấu / cuối. **STACK_NAME** là tên riêng trong sandbox của bạn; không nhập tên stack demo nếu không phải người quản trị nó.

**Kết quả:** tệp bundle index.js có dữ liệu; SAM xác thực template thành công. Script dùng esbuild 0.25.12 và đóng gói mã cho Node.js 22; không đẩy tài nguyên game vào Lambda.

## 2. Tạo hoặc cập nhật stack

~~~bash
sam deploy \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region "$AWS_REGION" \
  --stack-name "$STACK_NAME" \
  --resolve-s3 \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides \
    "LoginPrefix=$LOGIN_PREFIX" \
    "GameOrigin=http://localhost:5174" \
    "AdditionalGameOrigin=$GAME_ORIGIN" \
    "AllowPublicSignUp=$PUBLIC_SIGNUP"
~~~

**--resolve-s3** dùng/tạo bucket staging riêng do SAM quản lý; bucket không chứa save người chơi và không phục vụ web game. **CAPABILITY_IAM** cho phép template tạo role chạy Lambda. Không tự tạo các tài nguyên dưới cùng một tên trước khi deploy. Nếu Cognito báo prefix trùng, chọn LOGIN_PREFIX mới rồi chạy lại lệnh thích hợp; không sửa callback ở riêng một dịch vụ khi template quản lý cả Cognito và CORS.

## 3. Kiểm tra trên Console

1. **AWS Console → CloudFormation → Stacks → [STACK_NAME] → Stack info**. Đợi **CREATE_COMPLETE** (tạo mới) hoặc **UPDATE_COMPLETE** (cập nhật). Nếu rollback, mở **Events** và đọc lỗi **CREATE_FAILED/UPDATE_FAILED** của tài nguyên đầu tiên.
2. **Resources**: bấm Physical ID để mở đúng Cognito, HTTP API, Lambda, DynamoDB và log group của stack. Không chọn tài nguyên trùng tên từ stack khác.
3. **Outputs**: có **CloudSaveApi**, **CognitoDomain**, **CognitoClientId**, **CognitoPool**, **SaveTable**. Kiểm qua CLI:

~~~bash
aws cloudformation describe-stacks --stack-name "$STACK_NAME" \
  --region "$AWS_REGION" \
  --query 'Stacks[0].Outputs[*].[OutputKey,OutputValue]' \
  --output table
~~~

**Kết quả:** đủ 5 output và stack hoàn tất. Tiếp theo [kết nối frontend](../5.7-s3-cloudfront/).

{{< figure src="images/workshop/03-stack-status.png" alt="Stack CloudFormation ở Singapore đã cập nhật xong (UPDATE_COMPLETE)." caption="Stack CloudFormation ở Singapore đã cập nhật xong (UPDATE_COMPLETE)." >}}

{{< figure src="images/workshop/04-stack-outputs.png" alt="Năm đầu ra của stack; dùng giá trị từ stack của bạn khi làm lab." caption="Năm đầu ra của stack; dùng giá trị từ stack của bạn khi làm lab." >}}

[AWS SAM: triển khai](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) · [AWS CloudFormation: xem tài nguyên và đầu ra](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).
