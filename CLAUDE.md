# Tube Karaoke — website

Trước mọi việc: đọc skill **`.claude/skills/tube-karaoke-web/SKILL.md`** (cấu trúc, quy tắc, quyết định đã chốt, việc còn tồn) và các file `references/` liên quan.

- Trả lời tiếng Việt, câu ngắn.
- Trang chủ 30 ngôn ngữ là file sinh ra: sửa `src/` hoặc `config.js` rồi chạy `python3 build.py`, không sửa tay `index.html` / `<lang>/index.html`.
- Không commit/push/deploy khi chưa được bảo.
- Xong việc: chạy `python3 .claude/skills/tube-karaoke-web/scripts/check_seo.py` và chụp màn hình kiểm tra (xem `references/checks.md`). Khi một quyết định mới được chốt hoặc việc tồn đọng xong, cập nhật lại skill.
