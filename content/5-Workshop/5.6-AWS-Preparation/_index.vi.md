---
title: "Triển khai AWS với SAM"
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

**Nhóm xem demo có sẵn:** không bấm tạo stack lại. Đi thẳng tới bước kiểm tra Console dưới đây.

**Người tái hiện trong sandbox riêng:** trước khi deploy, cần biết một hostname HTTPS ổn định của Vercel. Có thể import project theo bước 07 trước và deploy chế độ khách để lấy hostname; quay lại bước 07 thêm ba biến sau. Tên preview ngẫu nhiên của từng commit không phù hợp làm callback. Không bắt đầu nếu chưa có quyền và giới hạn chi phí phù hợp.

1. Checkout đúng **scam-maze-v2**, không phải repository bản Kiroween. Chuẩn bị gói Lambda và kiểm định SAM:

~~~bash
git clone https://github.com/teehihi/scam-maze-v2.git
cd scam-maze-v2
git checkout 22aa9c4704e0f10342625c026e5370388b1cf7f0
node --test infrastructure/fcaj-cloud-save/api.test.mjs
sh infrastructure/fcaj-cloud-save/build.sh
sam validate --lint --template-file infrastructure/fcaj-cloud-save/template.json --region ap-southeast-1
~~~

2. Thay hai chỗ viết hoa bằng giá trị riêng trước khi chạy. LOGIN_PREFIX gồm chữ thường, số và dấu gạch nối; phải chưa được dùng ở khu vực Cognito. GAME_ORIGIN là scheme + hostname, **không có dấu / cuối**. Trên shell ví dụ chỉ chọn một sandbox AWS. Không bỏ qua lỗi lint hay lỗi quyền.

~~~bash
sam deploy \
  --template-file infrastructure/fcaj-cloud-save/template.json \
  --region ap-southeast-1 \
  --stack-name scammaze-fcaj-cloud-save \
  --resolve-s3 --capabilities CAPABILITY_IAM \
  --parameter-overrides \
    LoginPrefix=YOUR_UNIQUE_LOGIN_PREFIX \
    GameOrigin=http://localhost:5174 \
    AdditionalGameOrigin=https://YOUR_STABLE_VERCEL_HOST
~~~

Nếu sandbox của bạn được phép mở tự đăng ký, thêm **AllowPublicSignUp=true** vào danh sách giá trị sau **--parameter-overrides**. Nếu không thêm, mặc định là **false**: quản trị viên tạo tài khoản kiểm thử cho lab.

3. Nếu phiên lab cần profile riêng, chọn profile đúng cho AWS CLI/SAM (ví dụ đặt AWS_PROFILE), không copy secret vào repo. SAM tạo hoặc dùng bucket chứa gói build; bucket đó không phải nơi lưu checkpoint người chơi. Không tạo từng dịch vụ thủ công rồi chạy lại SAM trên cùng sandbox.
4. Console → ô **Search** → **CloudFormation** → **Stacks** → chọn **scammaze-fcaj-cloud-save**. Tab **Stack info**: đợi **CREATE_COMPLETE** nếu mới tạo hoặc **UPDATE_COMPLETE** nếu cập nhật. Nếu **ROLLBACK_***, mở **Events**, đọc dòng **CREATE_FAILED** hoặc **UPDATE_FAILED** đầu tiên theo thời gian, sửa nguyên nhân rồi chạy lại. Tab **Resources**: có thể bấm **Physical ID** để đi thẳng vào đúng dịch vụ, không nhầm giữa các stack.
5. Tab **Outputs**: ghi lại **CloudSaveApi**, **CognitoDomain**, **CognitoClientId** để dùng ở bước 07; **CognitoPool** để tìm user pool; **SaveTable** để tìm bảng. Ba giá trị thứ nhất là cấu hình công khai của frontend, không phải quyền truy cập. Không đưa giá trị cá nhân/secret vào ảnh.

**Kết quả:** stack hoàn thành, không thấy resource failed; có đủ 5 outputs.

[Tài liệu AWS SAM deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) · [AWS CloudFormation: xem thông tin stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-view-stack-data-resources.html).
