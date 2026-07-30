# Chính sách tiếp nhận nguồn

Fraud Signal Watch chỉ xử lý nội dung mà đơn vị vận hành có quyền tiếp nhận và sử dụng. Các adapter trong dự án được thiết kế cho bốn hình thức:

1. API chính thức của nền tảng hoặc đối tác.
2. RSS, webhook và nguồn công khai cho phép truy cập tự động.
3. Dữ liệu export được đối tác cấp quyền.
4. Nguồn hạn chế chỉ khi có căn cứ pháp lý, quyền truy cập và quy trình bảo vệ dữ liệu phù hợp.

Không dùng adapter để vượt cơ chế truy cập, thu thập nội dung riêng tư, né giới hạn kỹ thuật hoặc xâm phạm điều khoản của nền tảng. Mọi triển khai cần đặt thời hạn lưu giữ, phân quyền xem dữ liệu, cơ chế gỡ bỏ nội dung và quy trình phản hồi khi nhận được yêu cầu hợp lệ.

Nội dung hiển thị trên cổng được khử định danh cơ bản đối với số liên hệ và email. URL nguồn vẫn được giữ để người kiểm duyệt có thể truy về ngữ cảnh công khai.
