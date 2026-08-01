# Fraud Signal Watch

> Cổng thông tin phòng ngừa lừa đảo: tiếp nhận tín hiệu từ không gian mạng, phân tích mô thức và cập nhật cảnh báo để cộng đồng nhận biết sớm trước khi thiệt hại xảy ra.

<p align="center">
  <img src="docs/images/fraud-intelligence-pipeline.png" alt="Pipeline Fraud Signal Watch từ tín hiệu công khai đến cảnh báo sớm" width="100%" />
</p>

## Vì sao cần một cổng thông tin cảnh báo sớm?

Thông tin về lừa đảo thường xuất hiện rải rác trong các bài đăng công khai, diễn đàn, nguồn tin được cấp quyền hoặc phản ánh từ cộng đồng. Khi mỗi tín hiệu được đọc riêng lẻ, người dùng rất khó nhận ra một thủ đoạn mới đang lặp lại, lan rộng hoặc chuyển thành chiến dịch.

Fraud Signal Watch được xây dựng như một cổng thông tin chuyên về **nhận biết cách lừa đảo để phòng tránh**. Hệ thống tiếp nhận tín hiệu liên tục từ các nguồn hợp pháp, chuẩn hóa và khử định danh cơ bản, sau đó phân tích chỉ dấu, phân loại rủi ro, bóc tách flow và gom các tín hiệu tương đồng thành campaign. Khi một mô thức đạt ngưỡng cần chú ý, thông tin được đưa lên cổng và gửi cảnh báo đến nhóm theo dõi.

Mục tiêu không phải kết luận pháp lý từ một bài viết đơn lẻ. Mục tiêu là biến các dấu hiệu phân tán thành thông tin có bối cảnh, có thể kiểm tra và có ích cho phòng ngừa.

## Cổng thông tin được tổ chức như thế nào?

| Lớp thông tin | Người dùng nhận được |
| --- | --- |
| Dòng tín hiệu | Các phản ánh mới, nguồn, thời điểm, nhóm thủ đoạn, mức rủi ro và chỉ dấu đã khử định danh |
| Fraud flow | Chuỗi hành vi ở mức nhận biết để người dân hiểu dấu hiệu cần dừng lại hoặc kiểm tra thêm |
| Campaign | Cụm tín hiệu có mô thức liên quan, giúp theo dõi một chiến dịch thay vì đọc từng phản ánh rời rạc |
| Cảnh báo sớm | Nội dung phòng ngừa được xuất bản trên cổng và chuyển đến nhóm theo dõi khi đạt ngưỡng cấu hình |

## Nhìn campaign như một cụm tín hiệu liên quan

<p align="center">
  <img src="docs/images/campaign-view.png" alt="Không gian trực quan hóa campaign với các cụm tín hiệu liên quan" width="100%" />
</p>

Campaign không chỉ là danh sách các bài đăng có cùng từ khóa. Fraud Signal Watch liên kết các tín hiệu dựa trên nhóm thủ đoạn, thời điểm xuất hiện và các chỉ dấu đã được trích xuất. Người theo dõi có thể mở từng tín hiệu liên quan để kiểm tra bối cảnh, từ đó biết vì sao một cụm rủi ro đang được đưa vào danh sách cần chú ý.

## Ví dụ: từ phản ánh công khai đến cảnh báo phòng ngừa

<p align="center">
  <img src="docs/images/campaign-example.png" alt="Ví dụ campaign giả mạo tuyển dụng từ phản ánh công khai đến cảnh báo" width="100%" />
</p>

Ví dụ trên minh họa cách nhiều phản ánh công khai về một mô thức giả mạo tuyển dụng được chuẩn hóa, đối chiếu chỉ dấu chung và gom thành campaign. Thay vì chờ từng người gặp sự cố rồi tự tìm kiếm thông tin, cổng có thể xuất bản nội dung cảnh báo và dấu hiệu nhận biết ngay khi mô thức cho thấy khả năng lặp lại.

## Fraud flow: làm rõ dấu hiệu để phòng tránh

<p align="center">
  <img src="docs/images/fraud-flow.png" alt="Luồng nhận biết lừa đảo ở mức phòng ngừa" width="100%" />
</p>

Flow được trình bày ở mức nhận biết và phòng ngừa, không phải hướng dẫn thực hiện hành vi gian lận. Khi xem một flow, người dùng nhận ra các chuyển đoạn thường gặp như tín hiệu thu hút bất thường, thao tác tạo lòng tin và yêu cầu hành động cần kiểm tra. Đây là cơ sở để người dùng dừng lại, xác minh qua kênh chính thức hoặc báo cáo cho đơn vị phù hợp.

<p align="center">
  <img src="docs/images/flow-tham-khao.jpg" alt="Minh họa giao diện hiển thị fraud flow theo từng bước nhận biết" width="100%" />
</p>

Ảnh trên minh họa cách một flow có thể được trình bày ngay trên cổng thông tin để người xem theo dõi từng dấu hiệu trong cùng một ngữ cảnh. Nội dung chỉ phục vụ nâng cao nhận thức và không chứa thông tin định danh, số tài khoản hoặc chỉ dẫn thực hiện hành vi lừa đảo.

## Luồng phân tích và phản ứng

```text
Nguồn công khai hoặc được cấp quyền
            ↓
Chuẩn hóa dữ liệu, khử định danh cơ bản và loại tín hiệu nhiễu
            ↓
Phân tích nội dung tiếng Việt, nhận diện nhóm thủ đoạn và chỉ dấu rủi ro
            ↓
Tạo fraud flow theo nhóm thủ đoạn
            ↓
Gom tín hiệu tương đồng theo mô thức và thời gian thành campaign
            ↓
Hiển thị trên cổng thông tin và gửi Telegram Alert khi đạt ngưỡng
```

## Engine phân tích trong bản demo

Phiên bản có thể chạy ngay trong repository sử dụng engine phân tích tiếng Việt để nhận diện năm nhóm thủ đoạn phổ biến:

1. Giả mạo giao nhận
2. Lừa đảo nhiệm vụ trực tuyến
3. Giả mạo tuyển dụng
4. Giả mạo cơ quan
5. Chiếm quyền tài khoản

Engine tạo điểm rủi ro từ chỉ dấu ngôn ngữ, nhóm tín hiệu theo thủ đoạn và thời gian xuất hiện, sau đó sinh flow ở mức phòng ngừa. Kiến trúc `connectors/` và `services/` tách biệt khâu tiếp nhận, phân tích, nhóm campaign và cảnh báo để có thể tích hợp mô hình Machine Learning hoặc LLM đã được đánh giá trong môi trường triển khai mà không thay đổi giao diện API.

## Nguồn dữ liệu và nguyên tắc vận hành

Dự án chỉ xử lý nội dung công khai hoặc nội dung mà đơn vị triển khai có quyền tiếp nhận và sử dụng. Connector được thiết kế cho API chính thức, RSS, webhook, nguồn công khai cho phép truy cập tự động và dữ liệu export được cấp quyền. Các nguồn hạn chế chỉ được tiếp nhận khi có căn cứ pháp lý, quyền truy cập và quy trình bảo vệ dữ liệu phù hợp.

Không sử dụng hệ thống để vượt kiểm soát truy cập, thu thập nội dung riêng tư hoặc né giới hạn kỹ thuật của nền tảng. Nội dung hiển thị cần có chính sách lưu giữ, cơ chế khử định danh, phân quyền và quy trình phản hồi khi có yêu cầu hợp lệ. Xem thêm [chính sách tiếp nhận nguồn](docs/collection-policy.md).

Repository chỉ chứa bốn tín hiệu mẫu đã khử định danh để kiểm thử pipeline. Không phát hành dữ liệu thu thập thật hoặc kho nội dung đầy đủ.

## Chạy hệ thống

Yêu cầu: Python 3.10 hoặc mới hơn.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload --port 8080
```

Mở [http://127.0.0.1:8080](http://127.0.0.1:8080).

Hoặc chạy từ thư mục gốc:

```powershell
.\scripts\run_demo.ps1
```

| Endpoint | Vai trò |
| --- | --- |
| `GET /health` | Kiểm tra trạng thái dịch vụ và cấu hình cảnh báo |
| `GET /api/feed` | Lấy dòng tín hiệu đã phân tích |
| `GET /api/campaigns` | Lấy campaign và tín hiệu liên quan |
| `POST /api/ingest` | Tiếp nhận tín hiệu mới từ nguồn được phép |

## Cấu trúc repository

```text
fraud-signal-watch/
├── backend/
│   └── app/
│       ├── connectors/      # Adapter nguồn dữ liệu hợp pháp
│       └── services/        # Phân tích, nhóm campaign, Telegram Alert
├── data/sample/             # Tín hiệu đã khử định danh
├── docs/
│   ├── images/              # Pipeline, campaign và flow
│   ├── presentation/        # Slide giới thiệu chạy trên trình duyệt
│   └── collection-policy.md # Quy tắc tiếp nhận dữ liệu
├── frontend/                # Cổng thông tin Fraud Signal Watch
└── scripts/                 # Lệnh khởi chạy
```

## Tài liệu

- [Chính sách tiếp nhận nguồn](docs/collection-policy.md)
- [Slide giới thiệu dự án](docs/presentation/index.html)

---

Phát triển bởi **PiTA Team** - Practical Intelligence for Tangible AI.
