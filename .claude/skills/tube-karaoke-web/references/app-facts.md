# Sự thật về app (nguồn: code iOS `tube-karaoke-ios`, cập nhật 20/12/2026)

Web chỉ được nói những điều có ở đây. App đổi → cập nhật file này, rồi trang chủ / chính sách / hỗ trợ.

## Định danh
- Tên hiển thị: Tube Karaoke. Bundle id iOS: `mobile.tube.karaoke`. Package Android: chưa biết.
- Màu: BrandRed `#E7383A`, LaunchBackground `#080505`. Icon: micro trắng trên nền đỏ (`AppIcon.png`, từ Android ic_launcher).

## Tính năng
- Không đăng nhập, không máy chủ riêng. Dữ liệu từ API nội bộ YouTube (InnerTube), phát bằng **trình phát IFrame chính thức của YouTube**. Không tải video, không chặn quảng cáo, không phát nền.
- Tìm bằng **bàn phím lớn trong app** (chữ cái + số, nhấn giữ ⌫ để xoá hết) có **gợi ý từ khoá khi gõ** (chữ đang gõ gửi tới `suggestqueries.google.com`), hoặc **giọng nói** (micro + nhận dạng giọng nói của hệ điều hành; iOS: SFSpeechRecognizer, không bật chế độ chỉ trên máy → âm thanh có thể gửi tới Apple).
- "Gợi ý cho bạn" theo bài đang hát; chưa phát bài nào → bài thịnh hành theo quốc gia (YouTube Music charts).
- Danh sách phát: chạm để thêm (✓), chạm lần nữa để hát tiếp theo (↑), lần nữa để xoá; nhấn giữ = hát ngay / hát tiếp. ↺ hát lại, ⏭ bài sau. Danh sách chỉ nằm trong bộ nhớ tạm.
- Chạm bài thịnh hành → app tự tìm bản karaoke của bài đó (có ✓ khi đã tìm thấy).
- Ảnh bìa video tải từ `i.ytimg.com`.
- Cài đặt có 3 ô: **Hướng dẫn**, **Bộ lọc** (Quốc gia + "Chỉ karaoke"/"Tất cả"), **Giới thiệu** (phiên bản, nút "Liên hệ hỗ trợ" mở email). Đường dẫn trên web phải theo đúng: vd. Cài đặt › Bộ lọc › Quốc gia.
- Nút tròn trắng nổi, kéo đi đâu cũng được, ẩn/hiện danh sách.
- Chọn quốc gia (mọi mã vùng ISO, 200+); mặc định theo máy.
- Video bị chủ tắt nhúng (lỗi 101/150) → tự chuyển bài, không gợi ý lại.
- iPhone + iPad, màn hình ngang. Giao diện app: **tiếng Việt + tiếng Anh**.

## Lưu trên máy (UserDefaults)
Quốc gia đã chọn, bộ lọc karaoke, danh sách video không phát được, bộ nhớ đệm thịnh hành (≤ 6 giờ), vị trí nút nổi.

## Quảng cáo
AdMob **App Open**: sau màn chờ và khi quay lại app (cách nhau ≥ 5 phút), không bao giờ khi đang hát.
- **Bản iOS 1.0 tạm tắt quảng cáo** (`AppConfig.adsEnabled = false`), nhưng App Privacy và chính sách web **cố ý giữ nguyên mục AdMob** để bật lại không phải sửa (xem `tube-karaoke-ios/publish/privacy-declarations.md`). Không xoá mục AdMob khỏi privacy/terms; FAQ "có quảng cáo" cũng giữ.
- App không xin ATT → không đọc IDFA. Trước khi bật: id thật, SKAdNetwork, UMP (GDPR).

## Hỗ trợ trong app
`AppConfig.privacyURL` = `https://tube-karaoke.kingpes.net/privacy.html`, `AppConfig.supportEmail` = `support@kingpes.net`.

## Hồ sơ phát hành (tube-karaoke-ios/publish/)
- Tên App Store: "Tube Karaoke: Sing Along" (en), "Tube Karaoke: Hát Online" (vi). Danh mục Music / Entertainment. Bản quyền store: "2026 Kingpes" (web vẫn giữ "© 2023 Tube Karaoke" theo yêu cầu người dùng).
- Support URL `…/support.html`, Marketing URL `/`, Privacy URL `…/privacy.html` — **không đổi tên các file này**.
- Ảnh chụp app thật: `publish/ios/iphone-6.5in/tubekaraoke_*.PNG`, `ipad-13in/IMG_*.PNG`. Ảnh màn chính/đang hát có ảnh bìa video YouTube của người khác → **không dùng trên web** (quy tắc bản quyền). Ảnh bàn phím và Cài đặt thì sạch.
- Khi app đổi: đọc `git log` của repo iOS từ ngày ở đầu file này, cập nhật file này rồi web.
