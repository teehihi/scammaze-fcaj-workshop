---
title: "Building an Intelligent Document Processing System on AWS"
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
menuTitle: "Bài viết 2"
---

Trong bài viết đăng ở AWS Study Group VN, em trình bày một kiến trúc kết hợp Amazon Textract và Amazon Bedrock để xử lý tài liệu trên AWS. [Bài đăng gốc trên Facebook](https://www.facebook.com/photo/?fbid=2602380583561070&set=gm.2351540925610866&idorvanity=660548818043427).

{{< figure src="images/blog-2/document-processing-architecture.webp" alt="Sơ đồ bài viết về xử lý tài liệu bằng Amazon Textract và Amazon Bedrock" caption="Luồng xử lý từ tài liệu gốc đến kết quả lưu trong DynamoDB." >}}

## **BUILDING AN INTELLIGENT DOCUMENT PROCESSING SYSTEM ON AWS – Khi AI không chỉ đọc mà còn hiểu tài liệu**

Trong bài viết hôm nay, mình muốn chia sẻ về một ứng dụng khá thú vị của Generative AI kết hợp với kiến trúc Serverless trên AWS: Intelligent Document Processing – Xử lý tài liệu thông minh.

## **1. Từ bài toán thực tế đến giải pháp**

Hằng ngày, các doanh nghiệp, đặc biệt trong lĩnh vực tài chính và ngân hàng, phải xử lý rất nhiều tài liệu như hóa đơn, hợp đồng, bảng lương, sao kê ngân hàng và hồ sơ vay vốn.

Việc đọc, trích xuất và nhập liệu thủ công không chỉ tốn thời gian mà còn dễ xảy ra sai sót, đặc biệt khi khối lượng tài liệu ngày càng tăng.

Các công nghệ OCR truyền thống có thể giúp nhận diện văn bản. Tuy nhiên, liệu chúng ta có thể xây dựng một hệ thống không chỉ đọc được tài liệu mà còn hiểu ngữ cảnh, phân tích nội dung và chuyển đổi chúng thành dữ liệu có cấu trúc?

Đó chính là ý tưởng của kiến trúc mà mình muốn chia sẻ hôm nay, thông qua sự kết hợp giữa Amazon Textract và Amazon Bedrock.

## **2. Solution Architecture**

Kiến trúc được thiết kế theo mô hình Serverless, sử dụng các dịch vụ được quản lý trên AWS:

- Amazon API Gateway: Tiếp nhận yêu cầu từ ứng dụng Web/Mobile và định tuyến đến backend.
- AWS Lambda: Xử lý logic nghiệp vụ, điều phối các dịch vụ và chuẩn hóa dữ liệu mà không cần quản lý máy chủ.
- Amazon S3: Lưu trữ các tài liệu gốc như PDF, hình ảnh và tài liệu được scan.
- Amazon Textract: Tự động trích xuất văn bản, bảng biểu và các cặp key-value từ tài liệu.
- Amazon Bedrock: Sử dụng Foundation Models để hiểu ngữ cảnh, phân tích, tóm tắt và chuẩn hóa thông tin.
- Amazon DynamoDB: Lưu trữ kết quả xử lý dưới dạng dữ liệu có cấu trúc, phục vụ các nghiệp vụ tiếp theo.

## **3. End-to-End Workflow**

Dựa trên sơ đồ kiến trúc đính kèm, hệ thống hoạt động theo các bước sau:

**Step 1 – Receive Upload Request**

Người dùng gửi tài liệu từ ứng dụng Web hoặc Mobile thông qua Amazon API Gateway.

**Step 2 – Document Storage**

AWS Lambda tiếp nhận yêu cầu, kiểm tra dữ liệu và lưu tài liệu vào Amazon S3.

**Step 3 – Document Extraction**

Lambda gọi Amazon Textract để trích xuất văn bản, bảng biểu và các thông tin có cấu trúc từ tài liệu.

**Step 4 – Data Processing**

Lambda tiếp nhận kết quả trích xuất, chuẩn hóa dữ liệu và xây dựng ngữ cảnh phù hợp để cung cấp cho mô hình AI.

**Step 5 – AI-Powered Analysis**

Amazon Bedrock phân tích nội dung, xác định các thông tin quan trọng, tạo bản tóm tắt và chuyển đổi dữ liệu sang định dạng JSON.

**Step 6 – Store Processing Results**

Lambda kiểm tra kết quả được trả về từ Bedrock và lưu dữ liệu vào Amazon DynamoDB để phục vụ việc truy vấn và tích hợp với các hệ thống khác.

## **4. Amazon Textract + Amazon Bedrock: Tại sao cần cả hai?**

Điểm thú vị của kiến trúc này nằm ở cách kết hợp hai dịch vụ AI với những vai trò khác nhau.

Amazon Textract giúp trả lời câu hỏi: “Trong tài liệu có những thông tin gì?”

Trong khi đó, Amazon Bedrock giúp trả lời câu hỏi: “Những thông tin này có ý nghĩa gì trong ngữ cảnh nghiệp vụ?”

Ví dụ, khi xử lý một bảng lương, Textract có thể nhận diện các trường như lương cơ bản, phụ cấp, khoản khấu trừ và thu nhập thực nhận.

Bedrock có thể sử dụng những dữ liệu này để tạo bản tóm tắt tài chính, chuẩn hóa thông tin, xác định các trường còn thiếu và hỗ trợ người dùng hiểu rõ hơn về tài liệu.

Sự kết hợp này giúp hệ thống vượt ra ngoài khả năng nhận dạng văn bản của OCR truyền thống. Tuy nhiên, kết quả AI vẫn cần được kiểm tra trước khi sử dụng trong các nghiệp vụ tài chính quan trọng.

## **5. Security & Scalability**

Để hướng đến một hệ thống có thể triển khai trong thực tế, chúng ta cần quan tâm đến một số yếu tố:

- Áp dụng nguyên tắc Least Privilege với AWS IAM.
- Mã hóa dữ liệu khi lưu trữ và truyền tải.
- Sử dụng S3 Block Public Access để bảo vệ tài liệu.
- Giám sát hệ thống thông qua Amazon CloudWatch.
- Kiểm tra và xác thực kết quả do Generative AI tạo ra.
- Sử dụng cơ chế xử lý bất đồng bộ đối với tài liệu nhiều trang.
- Tối ưu số lượng token khi sử dụng Amazon Bedrock để kiểm soát chi phí.

## **6. Future Improvements**

Từ kiến trúc cơ bản này, chúng ta hoàn toàn có thể mở rộng hệ thống bằng cách tích hợp:

- AWS Step Functions – Điều phối quy trình xử lý phức tạp.
- Amazon SQS – Quản lý hàng đợi và xử lý bất đồng bộ.
- Amazon SNS – Gửi thông báo khi quá trình xử lý hoàn thành.
- Amazon Cognito – Xác thực và quản lý người dùng.
- Amazon Bedrock Guardrails – Hỗ trợ kiểm soát nội dung AI.
- Retrieval-Augmented Generation (RAG) – Cho phép người dùng đặt câu hỏi trực tiếp trên tập hợp tài liệu đã được xử lý.

## **7. Conclusion**

Qua việc tìm hiểu và thiết kế kiến trúc này, mình nhận thấy giá trị của Cloud Computing không chỉ nằm ở từng dịch vụ riêng lẻ, mà còn nằm ở cách chúng ta kết hợp các dịch vụ để giải quyết một bài toán thực tế.

> Amazon Textract giúp máy tính đọc tài liệu, Amazon Bedrock giúp máy tính hiểu nội dung, còn kiến trúc Serverless tạo nền tảng để triển khai giải pháp với khả năng mở rộng linh hoạt.

Đây cũng là một hướng ứng dụng tiềm năng của Generative AI trong các lĩnh vực như FinTech, Banking, Insurance và Enterprise Automation.

Hy vọng bài viết sẽ mang đến cho mọi người một góc nhìn thú vị về việc kết hợp Generative AI và Serverless Architecture trên AWS.

Rất mong nhận được những góp ý và chia sẻ từ mọi người để mình có thể tiếp tục học hỏi và hoàn thiện kiến trúc này! [❤️](https://static.xx.fbcdn.net/images/emoji.php/v9/ted/2/16/2764.png)

[📚](https://static.xx.fbcdn.net/images/emoji.php/v9/te8/2/16/1f4da.png) **References:**

Amazon Textract: [**https://aws.amazon.com/textract/**](https://aws.amazon.com/textract/)

Amazon Bedrock: [**https://aws.amazon.com/bedrock/**](https://aws.amazon.com/bedrock/)

AWS Lambda: [**https://aws.amazon.com/lambda/**](https://aws.amazon.com/lambda/)

AWS Well-Architected Framework: [**https://aws.amazon.com/architecture/well-architected/**](https://aws.amazon.com/architecture/well-architected/)

[**#AWS**](https://www.facebook.com/hashtag/aws?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#AWSVietnam**](https://www.facebook.com/hashtag/awsvietnam?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#FirstCloudJourney**](https://www.facebook.com/hashtag/firstcloudjourney?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#FCAJ**](https://www.facebook.com/hashtag/fcaj?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#AmazonBedrock**](https://www.facebook.com/hashtag/amazonbedrock?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#AmazonTextract**](https://www.facebook.com/hashtag/amazontextract?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#GenerativeAI**](https://www.facebook.com/hashtag/generativeai?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#Serverless**](https://www.facebook.com/hashtag/serverless?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#CloudComputing**](https://www.facebook.com/hashtag/cloudcomputing?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#SolutionArchitecture**](https://www.facebook.com/hashtag/solutionarchitecture?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F) [**#IntelligentDocumentProcessing**](https://www.facebook.com/hashtag/intelligentdocumentprocessing?__cft__\[0]=AZiIFne9pJDiZ0FwwhQ7umN_tkZclVByF95clSzwwChrWq3h0TnmZkQnABYhzOWbsFEksUf4DhKmaBVLYg25SICviMuMO8U6_QUDcVZ5PAOHs_RT9yJ7psTmWXkw3qT_fpfffEIOxaxKud5DXLXE&__tn__=*NK*F)