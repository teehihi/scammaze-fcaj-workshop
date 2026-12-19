---
title: "Xây dựng Product Catalog API không máy chủ với AWS SAM"
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
menuTitle: "Bài viết 3"
---

**Trạng thái:** Đã có ảnh bài đăng Facebook do Thiên cung cấp. Đường dẫn bài đăng sẽ bổ sung khi có.

{{< figure src="images/blog-3/product-catalog-architecture.png" alt="Ứng dụng gửi request đến API Gateway, Lambda xử lý CRUD với DynamoDB và CloudFormation cấp phát tài nguyên từ AWS SAM" caption="Kiến trúc Product Catalog API trong bài viết." >}}

### Từ thiết kế hạ tầng đến triển khai hệ thống Backend CRUD trên AWS

Trong quá trình phát triển một ứng dụng, việc xây dựng Backend không chỉ đơn thuần là viết các API để xử lý dữ liệu. Chúng ta còn phải quan tâm đến hạ tầng triển khai, khả năng mở rộng, quản lý cơ sở dữ liệu, bảo mật và vận hành hệ thống.

Vậy sẽ thế nào nếu có thể xây dựng và triển khai một hệ thống Backend hoàn chỉnh mà không cần trực tiếp quản lý máy chủ?

Trong bài viết lần này, mình muốn chia sẻ trải nghiệm thực hành xây dựng **Product Catalog API trên nền tảng AWS Serverless**, sử dụng các dịch vụ Amazon API Gateway, AWS Lambda, Amazon DynamoDB và AWS Serverless Application Model (AWS SAM).

Thông qua dự án này, mình có cơ hội tìm hiểu cách kết hợp nhiều dịch vụ AWS để xây dựng một hệ thống Backend có khả năng xử lý các thao tác dữ liệu cơ bản, đồng thời tiếp cận phương pháp quản lý hạ tầng bằng mã nguồn (Infrastructure as Code).

## 1. Từ bài toán thực tế đến giải pháp

Hãy tưởng tượng chúng ta đang phát triển một ứng dụng thương mại điện tử và cần xây dựng một hệ thống Backend để quản lý danh mục sản phẩm.

Hệ thống cần hỗ trợ những chức năng cơ bản như:

- Lấy danh sách tất cả sản phẩm.
- Thêm một sản phẩm mới.
- Xem thông tin chi tiết của một sản phẩm.
- Cập nhật thông tin sản phẩm.
- Xóa sản phẩm khỏi hệ thống.

Theo cách triển khai truyền thống, chúng ta có thể sử dụng Amazon EC2 để chạy ứng dụng Backend. Tuy nhiên, điều này đồng nghĩa với việc phải quan tâm đến máy chủ, môi trường thực thi, cấu hình và các công việc vận hành liên quan.

Đối với một API có quy mô vừa và nhỏ, việc phải quản lý máy chủ có thể tạo thêm nhiều công việc không thực sự cần thiết.

Đây là lý do mình lựa chọn kiến trúc Serverless trên AWS.

Thay vì tự quản lý máy chủ, chúng ta có thể tận dụng các dịch vụ được AWS quản lý để tập trung nhiều hơn vào logic nghiệp vụ của ứng dụng.

## 2. Thiết kế kiến trúc hệ thống

Kiến trúc của dự án được xây dựng dựa trên sự kết hợp của bốn thành phần chính:

**Amazon API Gateway → AWS Lambda → Amazon DynamoDB**

Trong đó, AWS SAM được sử dụng để định nghĩa và triển khai các tài nguyên hạ tầng.

### Amazon API Gateway – Cổng tiếp nhận yêu cầu

API Gateway đóng vai trò là điểm tiếp nhận các HTTP Request từ phía Client.

Khi người dùng thực hiện một thao tác trên ứng dụng, yêu cầu sẽ được gửi đến API Gateway. Dịch vụ này chịu trách nhiệm định tuyến yêu cầu đến Lambda Function tương ứng.

### AWS Lambda – Xử lý logic nghiệp vụ

AWS Lambda là nơi thực thi các chức năng xử lý của hệ thống.

Trong dự án này, mình sử dụng Python 3.12 để xây dựng các chức năng quản lý sản phẩm.

Thay vì phải duy trì một Backend Server hoạt động liên tục, Lambda chỉ thực thi khi có yêu cầu được gửi đến và AWS sẽ quản lý môi trường chạy bên dưới.

### Amazon DynamoDB – Lưu trữ dữ liệu

DynamoDB là dịch vụ cơ sở dữ liệu NoSQL được sử dụng để lưu trữ thông tin sản phẩm.

Mình thiết kế bảng `ProductCatalog` với `productId` làm khóa phân vùng (Partition Key), giúp định danh và truy xuất từng sản phẩm.

Ngoài ra, bảng được cấu hình theo chế độ `PAY_PER_REQUEST`, cho phép chi phí đọc và ghi được tính dựa trên mức sử dụng thực tế thay vì phải chủ động cấp phát dung lượng đọc và ghi.

### AWS SAM – Quản lý hạ tầng bằng mã nguồn

Một thành phần quan trọng khác của dự án là AWS Serverless Application Model (AWS SAM).

Thay vì phải tạo từng tài nguyên trực tiếp trên AWS Management Console, mình sử dụng file `template.yaml` để khai báo cấu hình của hệ thống.

Thông qua AWS SAM, chúng ta có thể định nghĩa Lambda Function, DynamoDB Table, API Gateway và các quyền truy cập cần thiết trong cùng một cấu hình.

AWS SAM kết hợp với AWS CloudFormation để tự động tạo và quản lý các tài nguyên được khai báo.

## 3. Triển khai các chức năng CRUD

Sau khi hoàn thành thiết kế kiến trúc, bước tiếp theo là xây dựng các API để quản lý dữ liệu sản phẩm.

Hệ thống hỗ trợ đầy đủ bốn nhóm thao tác CRUD (Create, Read, Update, Delete).

| Phương thức | Endpoint | Chức năng |
|---|---|---|
| GET | `/products` | Lấy danh sách sản phẩm |
| POST | `/products` | Tạo sản phẩm mới |
| GET | `/products/{productId}` | Lấy thông tin sản phẩm |
| PUT | `/products/{productId}` | Cập nhật sản phẩm |
| DELETE | `/products/{productId}` | Xóa sản phẩm |

Với cách thiết kế này, các ứng dụng Frontend có thể giao tiếp với Backend thông qua những HTTP Endpoint rõ ràng.

Điểm quan trọng là API Gateway chịu trách nhiệm tiếp nhận và định tuyến yêu cầu, trong khi Lambda đảm nhận xử lý logic nghiệp vụ và tương tác với DynamoDB.

Việc phân chia trách nhiệm giữa các dịch vụ giúp kiến trúc dễ hiểu và thuận tiện hơn khi cần mở rộng.

## 4. Triển khai hạ tầng với AWS SAM và Infrastructure as Code

Đây là một trong những phần mình thấy thú vị nhất khi thực hiện dự án.

Thông thường, khi triển khai một hệ thống trên Cloud, chúng ta có thể phải tạo và cấu hình từng dịch vụ riêng biệt. Tuy nhiên, với Infrastructure as Code (IaC), toàn bộ cấu hình hạ tầng có thể được định nghĩa thông qua mã nguồn.

Trong dự án này, mình sử dụng file `template.yaml` để khai báo các tài nguyên cần thiết, bao gồm:

- Cấu hình bảng DynamoDB.
- Lambda Function sử dụng Python 3.12.
- API Gateway và các API Endpoint.
- IAM Role và quyền truy cập tài nguyên.
- Các thông tin đầu ra sau khi triển khai.

Quá trình triển khai được thực hiện thông qua AWS SAM trên AWS CloudShell.

Sau khi hoàn tất cấu hình, AWS SAM sử dụng CloudFormation để tạo các tài nguyên tương ứng trên AWS.

Điều này giúp quá trình triển khai trở nên nhất quán hơn. Khi cần thay đổi cấu hình hoặc cập nhật hệ thống, chúng ta có thể chỉnh sửa template thay vì phải thực hiện lại toàn bộ thao tác thủ công trên Console.

Đây cũng là một bước quan trọng giúp mình hiểu rõ hơn về mối liên hệ giữa mã nguồn ứng dụng và hạ tầng Cloud.

## 5. Bảo mật với IAM và nguyên tắc Least Privilege

Bên cạnh việc xây dựng các chức năng, bảo mật cũng là một yếu tố không thể bỏ qua khi triển khai hệ thống trên AWS.

Một Lambda Function không nên mặc định có toàn quyền truy cập vào tất cả tài nguyên trong tài khoản AWS.

Trong dự án này, mình sử dụng `DynamoDBCrudPolicy` để cấp cho Lambda những quyền cần thiết nhằm thực hiện các thao tác CRUD trên bảng Product Catalog.

Cách tiếp cận này tuân theo nguyên tắc **Least Privilege – Đặc quyền tối thiểu**.

Theo nguyên tắc này, mỗi thành phần chỉ nên được cấp những quyền thực sự cần thiết để hoàn thành nhiệm vụ của mình.

Việc giới hạn quyền truy cập không chỉ giúp giảm thiểu rủi ro bảo mật mà còn giúp kiến trúc hệ thống trở nên rõ ràng và dễ kiểm soát hơn.

## 6. Kiểm thử và triển khai hệ thống

Sau khi hoàn thiện mã nguồn và cấu hình hạ tầng, mình tiến hành triển khai dự án bằng AWS SAM thông qua AWS CloudShell.

Quy trình triển khai bao gồm:

1. Chuẩn bị mã nguồn ứng dụng và file `template.yaml`.
2. Thực hiện quá trình Build dự án.
3. Triển khai CloudFormation Stack.
4. Kiểm tra các tài nguyên được tạo, bao gồm Lambda Function, DynamoDB Table và API Gateway.
5. Lấy API Endpoint và tiến hành kiểm thử các chức năng.

Trong quá trình này, mình có cơ hội quan sát cách AWS phối hợp giữa nhiều dịch vụ để tạo thành một hệ thống Backend hoàn chỉnh.

Thay vì chỉ tìm hiểu từng dịch vụ riêng lẻ, mình có thể nhìn thấy toàn bộ quy trình từ lúc tiếp nhận yêu cầu, xử lý dữ liệu cho đến lưu trữ kết quả.

## 7. Những kiến thức và kinh nghiệm rút ra

Sau khi hoàn thành dự án, mình nhận thấy có một số kiến thức quan trọng mà bản thân đã hiểu rõ hơn.

**Thứ nhất, Serverless không có nghĩa là không cần quan tâm đến hạ tầng.**

Mặc dù AWS quản lý phần lớn hạ tầng bên dưới, chúng ta vẫn cần hiểu cách cấu hình tài nguyên, phân quyền, kết nối dịch vụ và quản lý quá trình triển khai.

**Thứ hai, Infrastructure as Code giúp việc quản lý hệ thống nhất quán hơn.**

Việc định nghĩa tài nguyên trong file SAM Template giúp giảm phụ thuộc vào thao tác thủ công và hỗ trợ tái sử dụng cấu hình khi triển khai.

**Thứ ba, bảo mật cần được xem xét ngay từ bước thiết kế.**

Việc sử dụng IAM và áp dụng nguyên tắc Least Privilege giúp kiểm soát quyền truy cập giữa các thành phần trong hệ thống.

Cuối cùng, mình hiểu rõ hơn cách kết hợp API Gateway, Lambda và DynamoDB để xây dựng một Backend có khả năng mở rộng mà không cần trực tiếp quản lý máy chủ truyền thống.

## Kết luận

Dự án Product Catalog API là một trải nghiệm thực hành hữu ích giúp mình kết nối những kiến thức AWS đã học thành một hệ thống thực tế.

Từ việc thiết kế kiến trúc, xây dựng các chức năng CRUD, quản lý dữ liệu với DynamoDB cho đến triển khai hạ tầng bằng AWS SAM, mỗi bước đều giúp mình hiểu sâu hơn về cách xây dựng và vận hành ứng dụng trên nền tảng Cloud.

Trong tương lai, hệ thống vẫn có thể được mở rộng thêm nhiều tính năng như xác thực người dùng, giám sát hoạt động, kiểm thử tự động và tích hợp CI/CD.

Tuy nhiên, với những gì đã thực hiện, mình đã có được nền tảng tốt hơn để tiếp tục khám phá kiến trúc Serverless và các dịch vụ AWS.

**Bởi vì học Cloud không chỉ là biết từng dịch vụ hoạt động như thế nào, mà quan trọng hơn là biết cách kết hợp chúng để giải quyết một bài toán thực tế.**

---

#AWS #AmazonWebServices #AWSLambda #AmazonDynamoDB #APIGateway #AWSSAM #Serverless #InfrastructureAsCode #FCAJ

## Minh chứng bài đăng

{{< figure src="images/blog-3/publication.png" alt="Ảnh bài đăng Facebook của Nguyễn Nhật Thiên về Product Catalog API" caption="Ảnh chụp bài đã đăng; không phải sơ đồ nộp chung của SCAMMAZE." >}}
