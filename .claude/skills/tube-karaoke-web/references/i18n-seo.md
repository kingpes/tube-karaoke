# Đa ngôn ngữ và SEO

## Ngôn ngữ (thứ tự trong `LANGS` của `build.py`)
| Mã | Thư mục | hreflang | og:locale | Tên bản địa | Ghi chú |
|---|---|---|---|---|---|
| vi | `/` | vi | vi_VN | Tiếng Việt | trang gốc |
| en | `en/` | en | en_US | English | x-default |
| ja | `ja/` | ja | ja_JP | 日本語 | CJK |
| ko | `ko/` | ko | ko_KR | 한국어 | `word-break: keep-all` |
| zh-cn | `zh-cn/` | zh-CN | zh_CN | 简体中文 | CJK |
| zh-tw | `zh-tw/` | zh-TW | zh_TW | 繁體中文 | CJK |
| th | `th/` | th | th_TH | ไทย | |
| id | `id/` | id | id_ID | Bahasa Indonesia | |
| ms | `ms/` | ms | ms_MY | Bahasa Melayu | |
| fil | `fil/` | fil | tl_PH | Filipino | |
| km | `km/` | km | km_KH | ខ្មែរ | cần duyệt |
| lo | `lo/` | lo | lo_LA | ລາວ | cần duyệt |
| my | `my/` | my | my_MM | မြန်မာ | cần duyệt |
| mn | `mn/` | mn | mn_MN | Монгол | cần duyệt |
| kk | `kk/` | kk | kk_KZ | Қазақша | cần duyệt |
| hi | `hi/` | hi | hi_IN | हिन्दी | |
| es | `es/` | es | es_LA | Español | |
| pt-br | `pt-br/` | pt-BR | pt_BR | Português (Brasil) | |
| de, nl, fi, sv, nb, da, pl, ru, uk, tr | `<mã>/` | như mã | xx_XX | | uk dùng huy hiệu Google tiếng Anh |
| ar | `ar/` | ar | ar_AR | العربية | RTL |
| he | `he/` | he | he_IL | עברית | RTL |

Chọn theo các nước có văn hoá karaoke mạnh (Đông Á, Đông Nam Á, Mỹ, Mỹ Latinh, Bắc Âu, Đông Âu, Trung Đông).

## Key bản dịch (mỗi ngôn ngữ phải có đủ)
`meta.title`, `meta.desc`, `nav.features|how|privacy|faq|cta|ctaShort|lang`, `hero.t1|t2|lead|m1|m2|m3`, `mq.1`…`mq.6`, `f.kicker|title|sub`, `f1.t|d`…`f6.t|d`, `h.kicker|title`, `s1.t|d`…`s4.t|d`, `mock.title|l1|l2|alt`, `st.1`…`st.4`, `q.kicker|title`, `q1.q|a`…`q5.q|a`, `c.t|d`, `ft.home|privacy|terms|support`, `play.alt`.

- Giá trị là HTML (được phép `<b>`, `&amp;`). Key nằm trong thuộc tính (`meta.*`, `mock.alt`, `nav.lang`, `play.alt`) được build tự bỏ thẻ và escape.
- `hero.m1` có `<b>0</b>` — vị trí số 0 tùy ngữ pháp.
- `ft.privacy|terms|support` của ngôn ngữ ≠ vi/en kèm "(tiếng Anh)" bằng tiếng đó.
- Thống kê: 100% miễn phí, 0 tài khoản, **2 nền tảng (Android & iOS)**, 200+ quốc gia/vùng (app cho chọn mọi mã vùng ISO). Không ghi "2 ngôn ngữ".

## Thêm một ngôn ngữ
1. Thêm khối `"<mã>": {…}` (đủ key) vào file JSON hợp vùng trong `src/i18n/`.
2. Thêm dòng vào `LANGS` trong `build.py` (thư mục, hreflang, og:locale, tên bản địa, `ltr`/`rtl`).
3. Huy hiệu Google Play: tải `https://play.google.com/intl/en_us/badges/static/images/badges/<mã-google>_badge_web_generic.png` vào thư mục trống riêng, cắt viền trong suốt (xem `checks.md` › "Cắt huy hiệu"), lưu `assets/img/badges/google-play-<mã>.png`. Không có → build tự dùng bản `en`.
4. Nếu bộ chữ mới: thêm font dự phòng vào `font-family` của `body` trong `style.css`.
5. `python3 build.py`, chạy kiểm tra SEO, chụp màn hình trang mới.

## Quy tắc SEO
- Title ≤ ~60 ký tự (có "Tube Karaoke" + từ khoá địa phương: カラオケ, 노래방, KTV, videoke…), description ≤ 160.
- Một `<h1>` mỗi trang (tiêu đề hero).
- Không tự chuyển hướng theo ngôn ngữ trình duyệt (Google khuyên không). Chỉ có menu 🌐 với link `<a hreflang>` để bot đọc được.
- Không thêm `aggregateRating`/lượt tải giả vào JSON-LD.
- Đổi `siteUrl` → chạy lại build (canonical, hreflang, og:url, sitemap dùng URL tuyệt đối).
- Sau deploy: gửi `sitemap.xml` lên Google Search Console.

## CSS theo ngôn ngữ
- CJK: tiêu đề hero nhỏ hơn (`clamp(34px, 5vw, 62px)`), `line-break: strict`, không `overflow-wrap: anywhere`.
- Hàn: `word-break: keep-all`.
- RTL (`dir="rtl"`): dải chữ chạy và khung máy minh hoạ giữ `direction: ltr`; hiệu ứng trượt vào đảo chiều.
- Từ dài (Đức, Phần Lan): `hyphens: auto` + `overflow-wrap: anywhere` cho h1–h3.
