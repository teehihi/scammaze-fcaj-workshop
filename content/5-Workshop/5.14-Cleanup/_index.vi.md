---
title: "Dọn tài nguyên và quay lui"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

Chỉ thực hiện với **sandbox riêng đã dùng xong**. Bản demo SCAMMAZE của nhóm vẫn cần hoạt động để chấm bài. Xóa stack sẽ ngừng Cloud Save trên mọi bản game còn trỏ vào backend đó; xóa bảng DynamoDB sẽ mất dữ liệu nếu chưa sao lưu.

## 1. Ghi lại tài nguyên cần dọn

1. Đăng nhập đúng tài khoản AWS và chọn **Asia Pacific (Singapore) — ap-southeast-1**.
2. Mở **CloudFormation → Stacks → [STACK_NAME]**. Trong **Outputs**, ghi tên vật lý **SaveTable**. Trong **Resources**, ghi Physical ID của **ProgressApi**, **Users**, **Handler** và **HandlerLog** để đối chiếu sau khi xóa.
3. Lưu minh chứng đã kiểm thử. Nếu còn cần checkpoint hoặc log để đối chiếu, giữ lại hoặc sao lưu trước khi tiếp tục.

## 2. Ngắt Cloud Save trên bản lab

1. Nếu vẫn muốn giữ web game, mở **Vercel → project lab → Settings → Environment Variables**. Xóa **VITE_CLOUD_SAVE_API**, **VITE_COGNITO_DOMAIN** và **VITE_COGNITO_CLIENT_ID** khỏi môi trường đang phục vụ bản lab.
2. Vào **Deployments → ⋯ → Redeploy** trên bản triển khai tương ứng với môi trường vừa chỉnh. Đợi **Ready**, mở URL của bản mới bằng cửa sổ riêng tư và bắt đầu chơi ở chế độ khách. Thay đổi biến môi trường không áp dụng lại cho những bản đã deploy trước đó.
3. Nếu vẫn chạy local, bỏ ba biến trên khỏi tệp cấu hình môi trường của lab rồi khởi động lại Vite.

## 3. Xóa stack backend

1. Vào **CloudFormation → Stacks → [STACK_NAME] → Delete**. Đọc lại tên stack trong hộp thoại, sau đó chọn **Delete stack**.
2. Trong **Events**, đợi sự kiện cấp stack **DELETE_COMPLETE**. Nếu stack biến mất khỏi danh sách mặc định, đổi bộ lọc trạng thái sang **Deleted** để mở lại.
3. Nếu gặp **DELETE_FAILED**, đọc lý do ở **Events**, xử lý đúng tài nguyên được nêu rồi thử lại. Không chọn xóa cưỡng bức khi chưa biết tài nguyên nào sẽ bị giữ lại.
4. Đối chiếu các Physical ID đã ghi trong API Gateway, Cognito và Lambda. HTTP API, user pool và hàm của lab không còn trong danh sách. Sự kiện **DELETE_SKIPPED** cho tài nguyên **Saves** là kết quả dự kiến: template đặt **DeletionPolicy: Retain** cho bảng này.

## 4. Xóa bảng giữ lại và kiểm tra tài nguyên ngoài stack

1. Vào **DynamoDB → Tables → [SaveTable]**. Kiểm tra lại tên và dữ liệu cần giữ. Nếu bảng chỉ chứa dữ liệu thử không cần lưu, chọn **Delete**, nhập chuỗi xác nhận hiển thị trong hộp thoại và xác nhận xóa. Đợi đến khi tên bảng không còn trong danh sách.
2. Vào **CloudWatch → Logs → Log groups**, tìm Physical ID của **HandlerLog**. Log group được template quản lý, nên thường đã bị xóa cùng stack. Nếu vẫn còn, xác minh đó là log của sandbox rồi mới chọn **Actions → Delete log group**. Trong **Alarms**, chỉ xóa cảnh báo riêng do bạn tạo cho lab, nếu có.
3. Do lệnh deploy dùng **--resolve-s3**, bucket staging do SAM quản lý có thể còn lại. Chỉ xem và dọn artifact xác định thuộc riêng lab nếu không còn được sử dụng. Không làm rỗng hoặc xóa bucket dùng chung của SAM. Giữ các budget cấp tài khoản đang theo dõi chi phí chung.
4. Kiểm tra **Billing and Cost Management → Cost Explorer** sau khi dữ liệu chi phí cập nhật. Đối chiếu khoảng ngày, region và dịch vụ; phần phí đã phát sinh trước khi dọn vẫn có thể xuất hiện.

**Kết quả:** bản web lab còn giữ vẫn chơi được ở chế độ khách; sandbox không còn backend đang chạy. Nếu giữ bảng để lưu dữ liệu, ghi riêng tên bảng đó vì nó tồn tại độc lập với stack và vẫn có thể phát sinh phí.

Tài liệu tham khảo: [Xóa stack CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-delete-stack.html) · [Chính sách Retain](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html) · [Biến môi trường Vercel](https://vercel.com/docs/environment-variables/managing-environment-variables).
