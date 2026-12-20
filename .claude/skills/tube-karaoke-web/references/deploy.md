# Deploy lên GitHub Pages

Chỉ commit/push khi người dùng bảo. Máy này không có GitHub CLI (`gh`).

## Hiện trạng (20/12/2026)
- Đang chạy ở **https://tube-karaoke.kingpes.net/** (tên miền riêng, file `CNAME` ở gốc — đừng xoá).
- Repo: `https://github.com/kingpes/tube-karaoke.git`, remote tên **`tube-karaoke-web`**, nhánh `main`, Pages "Deploy from a branch" › `main` / `(root)`.
- Người dùng có lúc sửa thẳng trên GitHub (vd. tạo CNAME) → trước khi commit/push:
  ```bash
  git fetch tube-karaoke-web && git merge --ff-only tube-karaoke-web/main
  ```

## Mỗi lần cập nhật
Sửa → `python3 build.py` → `check_seo.py` + chụp màn hình → commit → `git push tube-karaoke-web main` (khi được bảo). GitHub Pages tự cập nhật sau 1–2 phút. Kiểm tra: `curl -sI https://tube-karaoke.kingpes.net/` và `curl -s https://tube-karaoke.kingpes.net/config.js | grep supportEmail`.

## Việc sau deploy
- Google Search Console: thêm `https://tube-karaoke.kingpes.net/`, gửi `sitemap.xml`.
- App iOS (`tube-karaoke-ios/TubeKaraoke/App/AppConfig.swift`): `privacyURL` đã trỏ `…/privacy.html`; có thể dùng `?embed=1&lang=vi|en` để ẩn khung web trong app. Bản Android tương tự.
- App Store Connect / Google Play Console: Privacy Policy URL = `…/privacy.html`, Support URL = `…/support.html`, Marketing URL = `/`.

## Đổi tên miền
Đổi `siteUrl` trong `config.js`, sửa `CNAME`, chạy build, cấu hình DNS theo hướng dẫn GitHub Pages, báo người dùng đổi URL trong app và store.
