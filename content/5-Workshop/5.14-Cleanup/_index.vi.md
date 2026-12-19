---
title: "Dọn tài nguyên và quay lui"
weight: 14
chapter: false
pre: " <b> 5.14. </b> "
---

1. Quay lui an toàn: gỡ ba VITE_ variables khỏi **đúng project V2 lab** rồi redeploy; game vẫn chạy chế độ khách. Kiểm một lượt game trước khi quyết định dọn backend. Chỉ xóa tài nguyên **sandbox cá nhân** và **sau khi đã lưu minh chứng/chấm xong**. Không xóa stack demo nhóm đang dùng, bảng production, bucket SAM dùng chung hay tài nguyên khác.
2. Sau khi được đồng ý dọn: **CloudFormation → Stacks → chọn đúng stack ở Singapore → Delete → Delete stack**. Theo dõi **Events** đến **DELETE_COMPLETE**. Chính sách **Retain** giữ bảng DynamoDB. Nếu cần xóa hẳn dữ liệu riêng lab, vào **DynamoDB → Tables → [SaveTable đã ghi lại] → Delete**, kiểm tên và nội dung cần giữ, nhập chuỗi xác nhận hiện trên Console rồi xóa **chỉ bảng của mình**. Kiểm **CloudWatch → Log groups** nếu còn log ngoài stack; kiểm S3 build artifacts/chi phí riêng nhưng đừng xóa bucket managed dùng chung. Đóng các phiên demo, thu hồi tài khoản demo theo quy định của nhóm.
3. Đọc [AWS DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/on-demand/), [AWS Cognito pricing](https://aws.amazon.com/cognito/pricing/), [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/), [AWS API Gateway pricing](https://aws.amazon.com/api-gateway/pricing/) và [AWS CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/).

**Ảnh 19 · 19-sandbox-cleanup.png:** tùy chọn, stack sandbox riêng đã DELETE_COMPLETE; không xóa stack đang chấm chỉ để có ảnh. **Chờ ảnh hoặc ghi “không thực hiện, giữ bản demo”.**
