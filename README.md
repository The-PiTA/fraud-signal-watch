# Fraud Signal Watch

> Cổng thông tin sớm về claim lừa đảo: tiếp nhận tín hiệu, bóc tách thủ đoạn, liên kết campaign và đưa hiểu biết phòng ngừa đến cộng đồng.

![Pipeline Fraud Signal Watch](docs/images/intelligence-pipeline.svg)

**PiTA Team** · Public Fraud Intelligence · NLP Analysis · Campaign Clustering · FastAPI · Telegram Alerting

## Insight sản phẩm

Một bài viết phản ánh lừa đảo thường không đủ dữ kiện để kết luận. Nhưng khi nhiều claim độc lập kể lại cùng lời mời, cách tạo áp lực, liên kết hoặc chuỗi hành động, chúng tạo thành một tín hiệu đáng theo dõi.

Fraud Signal Watch không biến claim thành kết luận pháp lý. Sản phẩm biến các claim thành một không gian có thể kiểm tra: mỗi campaign luôn dẫn về các nguồn liên quan, mỗi flow nêu rõ các bước thủ đoạn, và mỗi cảnh báo có ngưỡng phản ứng minh bạch.

## Luồng xử lý

| Bước | Xử lý | Kết quả |
| --- | --- | --- |
| Tiếp nhận | API chính thức, RSS, export hoặc webhook đã được cấp quyền | Claim có nguồn và thời điểm rõ ràng |
| Chuẩn hóa | Khử định danh cơ bản, làm sạch nội dung, chấm điểm rủi ro | Dữ liệu an toàn hơn để phân tích |
| Phân loại | Nhận diện nhóm thủ đoạn và chỉ dấu xuất hiện | Tín hiệu có mức độ ưu tiên |
| Bóc tách flow | Sắp xếp các bước từ dụ dỗ đến tác động | Cách thức dễ hiểu, dễ phòng ngừa |
| Gom campaign | Nhóm claim tương đồng theo thủ đoạn và thời gian | Bức tranh về cụm rủi ro mới |
| Phản ứng | Hiển thị trên cổng và gửi Telegram khi đạt ngưỡng cao | Đội theo dõi nhận được thông tin sớm |

## Cổng thông tin

Giao diện web gồm ba lớp liên kết trực tiếp với nhau:

- **Dòng tín hiệu**: các claim mới nhất, nguồn, thời điểm, mức độ và điểm rủi ro.
- **Flow fraud**: từng bước của thủ đoạn cùng các chỉ dấu được hệ thống trích ra.
- **Campaign graph**: các claim cùng mô thức được gom lại; người xem có thể mở lại claim liên quan để kiểm tra bối cảnh.

Người vận hành có thể gửi claim mới ở khu vực Controlled Intake. Claim được phân tích ngay, thêm vào dòng tín hiệu, cập nhật campaign và kích hoạt Telegram với các signal mức cao khi cấu hình bot được cung cấp.

## Engine phân tích

Phiên bản chạy ngay trong kho mã sử dụng engine phân tích tiếng Việt xác định năm nhóm thủ đoạn thường gặp:

1. Giả mạo giao nhận.
2. Lừa đảo nhiệm vụ trực tuyến.
3. Giả mạo tuyển dụng.
4. Giả mạo cơ quan.
5. Chiếm quyền tài khoản.

Engine tạo điểm rủi ro từ chỉ dấu ngôn ngữ, nhóm các claim theo thủ đoạn và tháng xuất hiện, đồng thời tạo fraud flow theo từng nhóm. Kiến trúc `connectors/` và `services/` tách biệt nguồn tiếp nhận, phân tích và cảnh báo để có thể tích hợp mô hình ngôn ngữ đã được đánh giá trong môi trường vận hành mà không thay đổi giao diện API.

## Telegram alert

Hệ thống gửi alert khi signal có mức **Cao** và hai biến môi trường dưới đây đã được cấu hình:

```env
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...
```

Payload chỉ gồm loại rủi ro, điểm, nguồn và liên kết claim; không đưa nguyên văn nội dung hoặc định danh cá nhân vào tin nhắn. Khi chưa có cấu hình, cổng thông tin và pipeline phân tích vẫn hoạt động bình thường.

## Nguồn dữ liệu và quyền riêng tư

Xem [chính sách tiếp nhận nguồn](docs/collection-policy.md) trước khi kết nối bất kỳ nguồn dữ liệu nào. Dự án chỉ dành cho nội dung công khai hoặc được cấp quyền; không có cơ chế vượt kiểm soát truy cập hoặc thu thập nội dung riêng tư.

Dữ liệu công khai kèm theo chỉ là bốn claim đã khử định danh, phục vụ kiểm thử luồng phân tích. Không phát hành dữ liệu thu thập thật hoặc kho nội dung đầy đủ.

## Chạy hệ thống

Yêu cầu: Python 3.10+.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload --port 8080
```

Mở `http://127.0.0.1:8080`.

Hoặc chạy từ thư mục gốc:

```powershell
.\scripts\run_demo.ps1
```

Các endpoint chính:

| Endpoint | Vai trò |
| --- | --- |
| `GET /health` | Trạng thái dịch vụ và cấu hình alert |
| `GET /api/feed` | Dòng signal đã phân tích |
| `GET /api/campaigns` | Campaign và các claim liên quan |
| `POST /api/ingest` | Tiếp nhận claim mới từ nguồn đã được phép |

## Cấu trúc

```text
fraud-signal-watch/
├── backend/
│   └── app/
│       ├── connectors/      # Adapter nguồn dữ liệu hợp pháp
│       └── services/        # Phân tích, nhóm campaign, Telegram
├── data/sample/             # Claim đã khử định danh
├── docs/
│   ├── images/              # Pipeline sản phẩm
│   ├── presentation/        # Slide giới thiệu chạy trên trình duyệt
│   └── collection-policy.md # Quy tắc tiếp nhận dữ liệu
├── frontend/                # Cổng thông tin Signal Watch
└── scripts/                 # Lệnh khởi chạy
```

## Slide giới thiệu

Mở [slide giới thiệu](docs/presentation/index.html) để trình chiếu ngắn về vấn đề, pipeline và nguyên tắc vận hành.

## Bản quyền

Mã nguồn được phát hành theo [MIT License](LICENSE). Việc vận hành với nguồn bên ngoài phải tuân thủ điều khoản nền tảng, pháp luật áp dụng và chính sách quyền riêng tư của đơn vị triển khai.
