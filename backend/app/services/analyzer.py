from __future__ import annotations

import hashlib
import re
from datetime import datetime

from app.models import ClaimInput, Signal

PATTERNS = {
    "Giả mạo giao nhận": ["giao hàng", "đơn hàng", "phí hủy", "phí giao", "mã xác thực"],
    "Lừa đảo nhiệm vụ trực tuyến": ["nhiệm vụ", "hoa hồng", "nạp tiền", "hoàn tiền", "đơn ảo"],
    "Giả mạo tuyển dụng": ["tuyển dụng", "phí hồ sơ", "việc làm", "phỏng vấn online", "đặt cọc"],
    "Giả mạo cơ quan": ["cơ quan", "hồ sơ vi phạm", "lệnh phạt", "cài ứng dụng", "xác minh danh tính"],
    "Chiếm quyền tài khoản": ["mã xác thực", "mã đăng nhập", "liên kết lạ", "khóa tài khoản", "đổi mật khẩu"],
}
HIGH_RISK = ["cài ứng dụng", "mã xác thực", "nạp tiền", "đặt cọc", "liên kết lạ", "khẩn cấp"]
URL = re.compile(r"https?://[^\s]+", re.I)
PHONE = re.compile(r"(?<!\d)(?:\+?84|0)\d{8,10}(?!\d)")
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")


def redact(text: str) -> str:
    text = PHONE.sub("[đã ẩn số liên hệ]", text)
    return EMAIL.sub("[đã ẩn email]", text)


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def analyze(claim: ClaimInput) -> Signal:
    normalized = normalize(claim.text)
    scored = [(name, sum(token in normalized for token in words)) for name, words in PATTERNS.items()]
    category, matches = max(scored, key=lambda row: row[1])
    indicators = [token for token in PATTERNS[category] if token in normalized]
    risk_hits = [token for token in HIGH_RISK if token in normalized]
    score = min(95, 28 + matches * 16 + len(risk_hits) * 10 + (8 if URL.search(claim.text) else 0))
    severity = "Cao" if score >= 70 else "Trung bình" if score >= 45 else "Thấp"

    flow_by_category = {
        "Giả mạo giao nhận": ["Mạo danh đơn vị giao nhận", "Tạo áp lực bằng lý do phí hoặc đơn bị giữ", "Dẫn nạn nhân đến liên kết hoặc yêu cầu mã xác thực", "Chiếm quyền tài khoản hoặc chiếm đoạt"],
        "Lừa đảo nhiệm vụ trực tuyến": ["Mời làm nhiệm vụ có hoa hồng", "Cho một kết quả nhỏ để tạo tin tưởng", "Yêu cầu nạp thêm để mở nhiệm vụ", "Cắt liên lạc khi nạn nhân dừng nạp"],
        "Giả mạo tuyển dụng": ["Đăng cơ hội việc làm hấp dẫn", "Chuyển sang trao đổi riêng", "Yêu cầu phí hoặc dữ liệu không cần thiết", "Biến mất sau khi nhận được lợi ích"],
        "Giả mạo cơ quan": ["Mạo danh đơn vị có thẩm quyền", "Dựng tình huống vi phạm hoặc hồ sơ khẩn", "Ép cài ứng dụng hay thao tác ngoài kênh chính thức", "Khai thác dữ liệu hoặc kiểm soát thiết bị"],
        "Chiếm quyền tài khoản": ["Gửi liên kết hoặc thông báo giả", "Dẫn người dùng tới trang giống thật", "Thu mã xác thực hoặc mật khẩu", "Thay đổi quyền truy cập và lạm dụng tài khoản"],
    }
    digest = hashlib.sha256(f"{claim.source}|{claim.source_url}|{claim.published_at.isoformat()}".encode()).hexdigest()[:12]
    campaign_key = f"{category.lower().replace(' ', '-')}-{datetime.fromisoformat(claim.published_at.isoformat()).strftime('%Y-%m')}"
    return Signal(id=f"sig-{digest}", source=claim.source, published_at=claim.published_at, source_url=str(claim.source_url), redacted_text=redact(claim.text), category=category, severity=severity, score=score, indicators=indicators + risk_hits, flow=flow_by_category[category], campaign_key=campaign_key)
