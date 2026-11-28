# Deploy lên GitHub Pages

Chỉ làm khi người dùng bảo. Máy này không có GitHub CLI (`gh`).

## Lần đầu
1. Người dùng tạo repo **public, trống** (không README) `tube-karaoke-web` trên tài khoản `kingpesvn`.
2. Kiểm tra `config.js` › `siteUrl` khớp địa chỉ sẽ dùng (`https://kingpesvn.github.io/tube-karaoke-web/`), chạy `python3 build.py` + `check_seo.py`, commit.
3. ```bash
   git remote add origin https://github.com/kingpesvn/tube-karaoke-web.git
   git push -u origin main
   ```
4. Người dùng bật Pages: repo › Settings › Pages › Source "Deploy from a branch" › `main` / `(root)` › Save. Vài phút sau trang chạy ở `siteUrl`.
5. Mở thử `/`, `/en/`, `/privacy.html?lang=en`, `/sitemap.xml`.

## Sau khi chạy
- Google Search Console: thêm `siteUrl`, gửi `sitemap.xml`.
- App iOS (`tube-karaoke-ios/TubeKaraoke/App/AppConfig.swift`): `privacyURL` → `<siteUrl>privacy.html?embed=1&lang=` + ngôn ngữ máy (`vi`/`en`), `supportEmail` → email thật. Bản Android tương tự.
- App Store Connect / Google Play Console: Privacy Policy URL = `<siteUrl>privacy.html` (không `embed`), Support URL = `<siteUrl>support.html`, Marketing URL = `<siteUrl>`.

## Đổi tên miền riêng sau này
Đổi `siteUrl`, chạy build, thêm file `CNAME` ở gốc với tên miền, cấu hình DNS theo hướng dẫn GitHub Pages.

## Lần sau
Sửa → `python3 build.py` → kiểm tra → commit → `git push` (khi được bảo). GitHub Pages tự cập nhật.
