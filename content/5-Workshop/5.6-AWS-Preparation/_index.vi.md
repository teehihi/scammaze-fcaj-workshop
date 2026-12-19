---
title: "Triển khai AWS với SAM"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

Sau khi [triển khai SCAMMAZE lên Vercel](../5.5-local-development/), quay lại cửa sổ terminal ở thư mục gốc **scam-maze-v2**. Nếu chỉ xem bản demo của nhóm, mở stack **scammaze-fcaj-cloud-save** trên AWS Console và bỏ qua lệnh tạo stack.

## Bước 1. Điền thông tin cho stack

- **LOGIN_PREFIX:** chọn tiền tố chưa được dùng trong vùng AWS. Chỉ dùng chữ thường, số và dấu gạch nối; bắt đầu và kết thúc bằng chữ hoặc số.
- **PUBLIC_SIGNUP:** giữ `false` để quản trị viên tạo tài khoản. Chỉ đặt `true` nếu sandbox cho phép người chơi tự đăng ký và xác minh qua email.
- **GAME_ORIGIN:** dùng URL đã lấy ở mục 5.5, ví dụ https://ten-project.vercel.app, không thêm dấu `/` ở cuối.
- **STACK_NAME:** đặt tên cho stack của bạn. Không dùng tên stack demo của nhóm.
- **AWS_REGION:** giữ `ap-southeast-1` đã thiết lập ở mục 5.2.

Thay giá trị ví dụ bằng thông tin của sandbox rồi chạy:

~~~bash
export STACK_NAME=scammaze-cloud-save-lab
export LOGIN_PREFIX=YOUR_UNIQUE_LOWERCASE_PREFIX
export PUBLIC_SIGNUP=false
~~~

## Bước 2. Kiểm thử và đóng gói hàm Lambda

~~~bash
node --test infrastructure/fcaj-cloud-save/api.test.mjs
sh infrastructure/fcaj-cloud-save/build.sh
test -s infrastructure/fcaj-cloud-save/.build/index.js

sam validate --lint \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region "$AWS_REGION"
~~~

**Kiểm tra:** Tệp `index.js` không rỗng và lệnh xác thực template kết thúc thành công. Script dùng esbuild 0.25.12 để đóng gói mã cho Node.js 22, không đưa tài nguyên game vào Lambda.

## Bước 3. Tạo hoặc cập nhật stack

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

**--resolve-s3** giúp SAM dùng hoặc tạo bucket chứa gói triển khai. Bucket này không lưu tiến trình và không phục vụ game. **CAPABILITY_IAM** cho phép template tạo vai trò thực thi của Lambda. Không tạo trước tài nguyên trùng tên. Nếu Cognito báo trùng tiền tố, đổi **LOGIN_PREFIX** rồi chạy lại lệnh triển khai. Để template quản lý cả địa chỉ chuyển hướng của Cognito lẫn CORS.

## Bước 4. Kiểm tra stack và lấy giá trị đầu ra

1. **AWS Console → CloudFormation → Stacks → [STACK_NAME] → Stack info**. Đợi **CREATE_COMPLETE** (tạo mới) hoặc **UPDATE_COMPLETE** (cập nhật). Nếu CloudFormation quay lui, mở **Events** và tìm sự kiện **CREATE_FAILED** hoặc **UPDATE_FAILED** đầu tiên.
2. Trong **Resources**, bấm **Physical ID** để mở đúng Cognito, HTTP API, Lambda, DynamoDB và log group của stack. Không chọn tài nguyên trùng tên từ stack khác.
3. Trong **Outputs**, tìm **CloudSaveApi**, **CognitoDomain**, **CognitoClientId**, **CognitoPool** và **SaveTable**. Nếu dùng CLI, chạy:

~~~bash
aws cloudformation describe-stacks --stack-name "$STACK_NAME" \
  --region "$AWS_REGION" \
  --query 'Stacks[0].Outputs[*].[OutputKey,OutputValue]' \
  --output table
~~~

**Kiểm tra:** Stack đã triển khai xong và trả đủ năm giá trị trên. Tiếp theo [kết nối frontend](../5.7-s3-cloudfront/).

{{< figure src="images/workshop/03-stack-status.png" alt="Stack CloudFormation ở Singapore đã cập nhật xong (UPDATE_COMPLETE)." caption="Stack CloudFormation ở Singapore đã cập nhật xong (UPDATE_COMPLETE)." >}}

{{< figure src="images/workshop/04-stack-outputs.png" alt="Năm đầu ra của stack; dùng giá trị từ stack của bạn khi làm lab." caption="Năm đầu ra của stack; dùng giá trị từ stack của bạn khi làm lab." >}}

[AWS SAM: triển khai](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) · [AWS CloudFormation: xem tài nguyên và đầu ra](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).
