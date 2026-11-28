# Sự thật về app (nguồn: code iOS `tube-karaoke-ios`, 28/11/2026)

Web chỉ được nói những điều có ở đây. App đổi → cập nhật file này, rồi trang chủ / chính sách / hỗ trợ.

## Định danh
- Tên hiển thị: Tube Karaoke. Bundle id iOS: `mobile.tube.karaoke`. Package Android: chưa biết.
- Màu: BrandRed `#E7383A`, LaunchBackground `#080505`. Icon: micro trắng trên nền đỏ (`AppIcon.png`, từ Android ic_launcher).

## Tính năng
- Không đăng nhập, không máy chủ riêng. Dữ liệu từ API nội bộ YouTube (InnerTube), phát bằng **trình phát IFrame chính thức của YouTube**. Không tải video, không chặn quảng cáo, không phát nền.
- Tìm bằng bàn phím hoặc **giọng nói** (micro + nhận dạng giọng nói của hệ điều hành; iOS: SFSpeechRecognizer, không bật chế độ chỉ trên máy → âm thanh có thể gửi tới Apple).
- "Gợi ý cho bạn" theo bài đang hát; chưa phát bài nào → bài thịnh hành theo quốc gia (YouTube Music charts).
- Danh sách phát: chạm để thêm (✓), chạm lần nữa để hát tiếp theo (↑), lần nữa để xoá; nhấn giữ = hát ngay / hát tiếp. ↺ hát lại, ⏭ bài sau. Danh sách chỉ nằm trong bộ nhớ tạm.
- Bộ lọc "Chỉ karaoke" / "Tất cả".
- Nút tròn trắng nổi, kéo đi đâu cũng được, ẩn/hiện danh sách.
- Chọn quốc gia (mọi mã vùng ISO, 200+); mặc định theo máy.
- Video bị chủ tắt nhúng (lỗi 101/150) → tự chuyển bài, không gợi ý lại.
- iPhone + iPad, màn hình ngang. Giao diện app: **tiếng Việt + tiếng Anh**.

## Lưu trên máy (UserDefaults)
Quốc gia đã chọn, bộ lọc karaoke, danh sách video không phát được, bộ nhớ đệm thịnh hành (≤ 6 giờ), vị trí nút nổi.

## Quảng cáo
AdMob **App Open**: sau màn chờ và khi quay lại app (cách nhau ≥ 5 phút), không bao giờ khi đang hát. Hiện dùng id test. Trước khi phát hành: id thật, UMP (GDPR), ATT nếu quảng cáo cá nhân hoá.

## Hỗ trợ trong app
`AppConfig.privacyURL` và `AppConfig.supportEmail` đang là `example.com` → đổi sang link/email thật của website.
