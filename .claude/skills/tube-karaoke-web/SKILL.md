---
name: tube-karaoke-web
description: Everything about the Tube Karaoke website (landing page in 30 languages, Privacy Policy, Terms of Use, Support) — structure, the build script, config, translations, SEO, design and animation rules, copyright/trademark decisions, checks and GitHub Pages deploy. Use for any change to this site: editing text, translating, adding a language, changing store links/email, restyling, legal pages, SEO or deploying.
---

# tube-karaoke-web

Website giới thiệu app **Tube Karaoke** (Android + iOS). HTML/CSS/JS thuần, không framework, không bước build nào ngoài `build.py` (Python 3, chỉ thư viện chuẩn). Hosting: **GitHub Pages**, nhánh `main`, thư mục `/`.

App gốc (iOS) ở `/Users/kingpes/Documents/code/tube-karaoke-ios` — đọc `CLAUDE.md` của nó khi cần biết app làm gì. Bản Android chưa có trên máy này.

Người dùng: nói tiếng Việt, câu ngắn. Trả lời tiếng Việt.

## Quy tắc vàng
1. **Trang chủ và 29 thư mục ngôn ngữ là file sinh ra.** Không sửa tay `index.html`, `<lang>/index.html`, `sitemap.xml`, `robots.txt`. Sửa `src/template.html` hoặc `src/i18n/*.json` rồi chạy `python3 build.py`.
2. **Một nơi cấu hình duy nhất: `config.js`** (gốc dự án) — `siteUrl`, `supportEmail`, `googlePlayUrl`, `appStoreUrl`. Sau khi sửa phải chạy `python3 build.py` (build đọc config để ghi link/SEO vào HTML tĩnh; `config.js` còn gán lại lúc chạy qua `data-config-href`, `data-config-text`, `data-config-email`).
3. **Chính sách + Điều khoản chỉ có tiếng Việt và tiếng Anh**, mỗi trang một file độc lập (`privacy.html`, `terms.html`): CSS/JS viết inline, font hệ thống, **không tải gì của bên thứ ba**, tự theo sáng/tối. Vì app mở chúng trong WebView. Không gắn `style.css`/`main.js` vào hai trang này.
4. **Nội dung phải đúng với app.** Mọi tính năng, dữ liệu lưu, quyền, quảng cáo nói trên web lấy từ code app (xem `references/app-facts.md`). Không bịa số liệu (lượt tải, đánh giá sao, `aggregateRating`). App đổi gì (SDK, quyền, dữ liệu) → sửa Chính sách cùng lúc.
5. **Không commit/push/deploy khi chưa được bảo.** Commit message kết thúc bằng dòng Co-Authored-By theo hướng dẫn hệ thống.
6. Sau mỗi thay đổi giao diện: chụp màn hình kiểm tra (desktop 1300px + mobile 390px, thêm 320–360px nếu đụng thanh menu) — xem `references/checks.md`.

## Cấu trúc
| Đường dẫn | Nội dung |
|---|---|
| `config.js` | Cấu hình (rule 2) |
| `build.py` | Sinh trang chủ 30 ngôn ngữ + `sitemap.xml` + `robots.txt`. Danh sách ngôn ngữ: `LANGS` |
| `src/template.html` | Khuôn trang chủ. `{{key}}` = chữ đã dịch, `{{@name}}` = build tự điền |
| `src/i18n/*.json` | Bản dịch `{ "<lang>": { "<key>": "<text>" } }`, nhóm theo vùng |
| `index.html` | Trang chủ tiếng Việt (sinh ra). `en/`, `ja/`… = các ngôn ngữ khác (sinh ra) |
| `privacy.html`, `terms.html` | Pháp lý độc lập, vi/en (rule 3) |
| `support.html` | Hỗ trợ vi/en, dùng chung `style.css` + `main.js` (nút VI/EN `.lang-btn`) |
| `assets/css/style.css` | Style chung trang chủ + hỗ trợ |
| `assets/js/main.js` | Animation, menu, đếm số, menu ngôn ngữ. Nút VI/EN cũ chỉ chạy khi trang có `.lang-btn` |
| `assets/img/` | `icon-512.png` (icon app), `background.jpg`, `favicon.png`, `apple-touch-icon.png`, `badges/` |
| `.nojekyll` | Để GitHub Pages không chạy Jekyll |
| `app-ads.txt` | Xác minh app AdMob (dùng chung Android + iOS). Viết tay, `build.py` không đụng tới |

## Trang pháp lý
- Tham số: `?lang=vi|en` (không có → theo lựa chọn trước `localStorage tk-lang`, rồi theo ngôn ngữ máy); `?embed=1` khi mở trong app (logo không bấm được, ẩn link về website).
- Link cho app: `privacy.html?embed=1&lang=vi`. Link khai báo trên App Store Connect / Google Play: **không** có `embed`.
- Trang chủ không phải vi/en → link chân trang trỏ `?lang=en` và nhãn có "(tiếng Anh)" theo từng thứ tiếng (key `ft.privacy`, `ft.terms`, `ft.support`).
- Ngày hiệu lực hiện tại: 28/11/2026. Sửa nội dung quan trọng → cập nhật ngày ở cả vi và en.
- Nội dung chính sách phải có: không máy chủ riêng; bảng dữ liệu lưu trên máy; micro + nhận dạng giọng nói (Google trên Android, Apple trên iOS); YouTube API Services + link YouTube ToS, Google Privacy Policy, trang thu hồi quyền Google; AdMob (IDFA chỉ khi cho phép ATT / Advertising ID trên Android, UMP cho EEA/UK/CH); trẻ em <13; quyền (NĐ 13/2023, GDPR, CCPA); liên hệ.
- Điều khoản phải có: ràng buộc YouTube ToS, điều khoản Google Play + Apple EULA, mục 5 "Tên gọi và nhãn hiệu" (**giữ lại** — đây là chỗ duy nhất còn ghi nhãn hiệu Google Play/App Store/YouTube sau khi người dùng bỏ dòng tuyên bố ở chân trang).

## Thiết kế (đã chốt với người dùng)
Chi tiết: `references/design.md`. Tóm tắt:
- Nền tối `#080505`, đỏ thương hiệu `#e7383a` / `#ff2a2d`, font **Be Vietnam Pro** (Google Fonts) + font hệ thống dự phòng cho CJK/Thái/Khmer/Lào/Myanmar/Devanagari/Ả Rập/Hebrew.
- Nhiều animation, luôn tôn trọng `prefers-reduced-motion`.
- Thanh trên cùng: logo, menu, **nút đỏ "Miễn phí trên Android & iOS"** (có bản ngắn `nav.ctaShort` dưới 360px), menu ngôn ngữ 🌐.
- **Không** có nhãn nhỏ phía trên tiêu đề hero; **không** có khối "Quyền riêng tư là mặc định"; **không** có dòng tuyên bố nhãn hiệu ở chân trang (người dùng yêu cầu bỏ).
- Chân trang = giống trang pháp lý: một hàng link gạch chân (Trang chủ · Chính sách · Điều khoản · Hỗ trợ), đường kẻ mảnh, `© 2023 Tube Karaoke` căn giữa. Năm cố định **2023**, không tự đổi.
- Huy hiệu cửa hàng: hình **chính thức**, cùng chiều cao (52px), đã cắt viền trong suốt. Google Play theo ngôn ngữ (`badges/google-play-<lang>.png`, thiếu → `en`), App Store chỉ có bản tiếng Anh.

## Bản quyền và nhãn hiệu
- Chỉ dùng **icon app** (micro trắng trên nền đỏ). **Không** dùng `Logo.imageset` của app iOS — khung chữ nhật đỏ bo góc giống nút play của YouTube.
- Không dùng logo YouTube, ảnh thumbnail video, logo Apple/Android ngoài huy hiệu chính thức. Khung máy minh hoạ vẽ bằng CSS.
- `background.jpg` lấy từ `tube-karaoke-ios/Design/bg_image.jpg`, **chưa rõ giấy phép** — đã báo người dùng; nếu thay, dùng ảnh có giấy phép rõ (Unsplash/Pexels).
- Tên "Tube Karaoke": chữ "Tube" có rủi ro nhãn hiệu với YouTube — đã báo, người dùng giữ tên.

## Đa ngôn ngữ + SEO
Chi tiết, danh sách ngôn ngữ và cách thêm ngôn ngữ: `references/i18n-seo.md`.
- 30 ngôn ngữ, mỗi ngôn ngữ một URL tĩnh; tiếng Việt ở `/`, `x-default` → `/en/`.
- Mỗi trang: `<html lang dir>`, canonical, 30 `hreflang` + `x-default`, title ≤ ~60 ký tự, description ≤ 160, Open Graph + Twitter, JSON-LD `MobileApplication` + `FAQPage`, một `<h1>`.
- Mọi ngôn ngữ phải có đủ mọi key của `en` (build dừng nếu thiếu).
- Bản dịch do AI viết — Khmer, Lào, Myanmar, Mông Cổ, Kazakh nên nhờ người bản xứ duyệt.
- App hiện chỉ có giao diện vi/en; web quảng bá 30 thứ tiếng (đã báo người dùng).

## Deploy (GitHub Pages)
Xem `references/deploy.md`. **Đang chạy** ở `https://tube-karaoke.kingpes.net/` (tên miền riêng, file `CNAME`). Repo `github.com/kingpes/tube-karaoke`, remote tên **`tube-karaoke-web`** (không phải `origin`), nhánh `main`, thư mục gốc. Máy này không có `gh`. Người dùng có thể sửa trực tiếp trên GitHub (vd. CNAME) → luôn `git fetch tube-karaoke-web` + `git merge --ff-only` trước khi commit/push.

## Việc còn tồn (cập nhật khi xong)
- [x] `supportEmail` = `support@kingpes.net` (20/12/2026, giống app iOS).
- [x] `siteUrl` = `https://tube-karaoke.kingpes.net/` (20/12/2026).
- [x] Deploy GitHub Pages + tên miền riêng (người dùng tự làm, 19/12/2026).
- [x] App iOS: `AppConfig.privacyURL` = `https://tube-karaoke.kingpes.net/privacy.html` (chưa dùng `?embed=1&lang=` — có thể gợi ý).
- [ ] `googlePlayUrl` thật (đang đoán package `mobile.tube.karaoke`), `appStoreUrl` thật (đang `id0000000000`) — app chưa lên store.
- [ ] `app-ads.txt`: thay `pub-XXXXXXXXXXXXXXXX` bằng Publisher ID AdMob thật (tạo 30/12/2026).
- [ ] Gửi `sitemap.xml` lên Google Search Console.
- [ ] App: UMP consent (GDPR) trước khi bật quảng cáo — chính sách đã mô tả việc này.
- [ ] Người bản xứ duyệt bản dịch km, lo, my, mn, kk.
