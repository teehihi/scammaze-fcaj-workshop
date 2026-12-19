---
title: "Nhật ký tuần 8"
weight: 8
chapter: false
pre: " <b> 1.8. </b> "
---

**Khoảng thời gian:** 16–22/11/2026. Daily Worklog ghi các hoạt động từ ngày 16 đến 20/11.

## Mục tiêu

- Xác định vấn đề lừa đảo trực tuyến ngày càng tinh vi và nhu cầu trải nghiệm tương tác.
- Khởi tạo SCAMMAZE và xác định ý tưởng game điều tra lừa đảo 3D chạy trên trình duyệt.
- Phân tích yêu cầu chức năng và phi chức năng, gồm cơ chế chơi, cốt truyện, tương tác và mục tiêu học tập.
- Nghiên cứu công nghệ phù hợp cho frontend, môi trường 3D và kiến trúc game.
- Thiết lập kho, môi trường phát triển và cấu trúc mã nguồn ban đầu.
- Thiết kế cốt truyện chương đầu, nhân vật, luồng điều tra và lựa chọn phân nhánh.
- Xây dựng nền tảng tương tác, mục tiêu, thu thập bằng chứng và tiến trình cốt truyện.
- Thiết kế logic xác định để đánh giá lựa chọn và nối kết quả điều tra với kết thúc.
- Tích hợp các phần chơi ban đầu và kiểm tra chức năng sơ bộ.

## Nhật ký theo ngày

{{< worklog-table >}}

{{< worklog-entry day="Ngày 1" date="16/11/2026" >}}

- Lên ý tưởng và phân tích yêu cầu.
- Xác định vấn đề lừa đảo trực tuyến, khái niệm SCAMMAZE, đối tượng, mục tiêu dự án và yêu cầu cốt lõi của trải nghiệm điều tra tương tác.

**Tài liệu tham khảo:** Project Proposal, Product Requirements

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 2" date="17/11/2026" >}}

- Thiết kế kiến trúc và chuẩn bị môi trường.
- Nghiên cứu, chọn công nghệ, thiết lập kho và môi trường phát triển, cấu hình monorepo và định nghĩa kiến trúc ban đầu cho trang giới thiệu và game.

**Tài liệu tham khảo:** [GitHub Documentation](https://docs.github.com/en/get-started) · [React Documentation](https://react.dev/) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 3" date="18/11/2026" >}}

- Thiết kế môi trường 3D và cơ chế chơi.
- Xác định góc nhìn thứ nhất, không gian ban đầu, vật thể tương tác và luồng khám phá, điều tra hành vi đáng ngờ.

**Tài liệu tham khảo:** [React Three Fiber Documentation](https://r3f.docs.pmnd.rs/getting-started/introduction) · [Three.js Documentation](https://threejs.org/docs/) · [Game Programming Patterns](https://gameprogrammingpatterns.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 4" date="19/11/2026" >}}

- Phát triển hệ thống cốt truyện và logic điều tra.
- Thiết kế cốt truyện chương đầu, cấu trúc hội thoại, mục tiêu, bằng chứng và quyết định phân nhánh.
- Xây dựng logic xác định để quản lý tiến trình và lựa chọn.

**Tài liệu tham khảo:** [Narrative Design](https://gamedesignskills.com/game-design/narrative-design/) · [Gameplay Architecture](https://gameprogrammingpatterns.com/architecture-performance-and-games.html) · [TypeScript Documentation](https://www.typescriptlang.org/docs/)

{{< /worklog-entry >}}

{{< worklog-entry day="Ngày 5" date="20/11/2026" >}}

- Tích hợp, kiểm thử và ghi tài liệu.
- Tích hợp các mô-đun ban đầu, rà soát cốt truyện và luồng quyết định, kiểm tra sơ bộ chức năng và kiểu dữ liệu, ghi vấn đề cùng việc cần làm tiếp.

**Tài liệu tham khảo:** [Project Repository](https://github.com/teehihi/scam-maze) · [Testing Documentation](https://www.geeksforgeeks.org/software-testing/testing-documentation-software-engineering/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Kết quả cuối tuần

- Khởi tạo SCAMMAZE với ý tưởng game 3D giúp nâng cao nhận thức lừa đảo qua điều tra và quyết định.
- Thiết lập kiến trúc và môi trường ban đầu bằng pnpm monorepo, React, TypeScript, Vite và Tailwind CSS.
- Chọn Three.js, React Three Fiber và Drei để dựng môi trường 3D trên trình duyệt.
- Định hướng góc nhìn thứ nhất, khám phá không gian, tương tác thiết bị, điều tra bằng chứng và tiến trình dựa trên cốt truyện.
- Thiết kế chương đầu The Urgent Call – The False Victory về cuộc gọi đáng ngờ và thông báo bảo mật có vẻ hợp lệ.
- Định hình mục tiêu điều tra, hội thoại, bằng chứng, dấu hiệu cảnh báo, suy luận và lựa chọn phân nhánh.
- Xác định nhiều kết cục theo bằng chứng và quyết định, tạo nền cho logic cốt truyện xác định.
- Tích hợp bước đầu, rà lại cấu trúc và xác định việc cần phát triển tiếp.

## Hình ảnh từ Nhật ký thực tập

{{< figure src="images/worklog/figure-2-37.webp" alt="Các công nghệ và thư viện được sử dụng trong dự án SCAMMAZE" caption="Hình 2.37. Các công nghệ và thư viện được sử dụng trong dự án SCAMMAZE" >}}

{{< figure src="images/worklog/figure-2-38.webp" alt="Repository dự án SCAMMAZE trên GitHub" caption="Hình 2.38. Repository dự án SCAMMAZE trên GitHub" >}}

{{< figure src="images/worklog/figure-2-39.webp" alt="Landing page của dự án" caption="Hình 2.39. Landing page của dự án" >}}

{{< figure src="images/worklog/figure-2-40.webp" alt="Menu chính của game" caption="Hình 2.40. Menu chính của game" >}}

{{< figure src="images/worklog/figure-2-41.webp" alt="Cài đặt trong game" caption="Hình 2.41. Cài đặt trong game" >}}

{{< figure src="images/worklog/figure-2-42.webp" alt="Bối cảnh chính trong khởi đầu game" caption="Hình 2.42. Bối cảnh chính trong khởi đầu game" >}}

{{< figure src="images/worklog/figure-2-43.webp" alt="Mã nguồn cấu hình kịch bản dự kiến chương 1" caption="Hình 2.43. Mã nguồn cấu hình kịch bản dự kiến chương 1" >}}

{{< figure src="images/worklog/figure-2-44.webp" alt="Kết quả kiểm tra mã nguồn và chạy thử dự án SCAMMAZE" caption="Hình 2.44. Kết quả kiểm tra mã nguồn và chạy thử dự án SCAMMAZE" >}}

[Kho mã SCAMMAZE](https://github.com/teehihi/scam-maze)

- [17/11 · Chỉ dẫn từ cầu thang đến căn phòng ở phần mở đầu](https://github.com/teehihi/scam-maze/commit/23c7c69dd8deace859baa073dd1517068dd69021)
- [20/11 · Kiểm thử đầu cuối chuyến xe buýt](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787)
