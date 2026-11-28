# Kiểm tra trước khi báo xong

## 1. Build + SEO
```bash
python3 build.py
python3 .claude/skills/tube-karaoke-web/scripts/check_seo.py
node -e "global.window={};" && node --check assets/js/main.js
```
`check_seo.py` kiểm tra cho mọi trang: `lang/dir`, đúng một `<h1>`, canonical, đủ hreflang, og:image, title ≤ 65, description ≤ 160, JSON-LD hợp lệ, thẻ HTML đóng mở đúng, sitemap đủ URL.

## 2. Chụp màn hình (Firefox headless — máy không có Chrome)
```bash
S=<thư mục scratchpad>
bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh "$S" 1300x2600 / ja/ ar/
bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh "$S" 390x1600 / de/ my/
bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh "$S" 360x120 /        # thanh menu
bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh "$S" 390x1500 "privacy.html?lang=vi&embed=1"
```
Rồi mở ảnh bằng Read. Nên xem: trang vừa sửa + 1 trang CJK (ja) + 1 trang RTL (ar) + 1 trang chữ dài (de) + mobile 320–390px.

Lưu ý: chụp toàn trang với chiều cao lớn sẽ kéo hero (100vh) dài theo; script đã ép `min-height:860px` và hiện sẵn các khối `.reveal`. Muốn chụp riêng chân trang: tạo file tạm chỉ chứa `<head>` + `<footer>`.

## 3. Cắt huy hiệu (không có PIL, dùng Swift + sips)
```bash
# đo vùng không trong suốt: in "x y w h"
cat > "$S/bbox.swift" <<'EOF'
import AppKit
for p in CommandLine.arguments.dropFirst() {
  let r = NSBitmapImageRep(data: try! Data(contentsOf: URL(fileURLWithPath: p)))!
  var a = r.pixelsWide, b = r.pixelsHigh, c = 0, d = 0
  for y in 0..<r.pixelsHigh { for x in 0..<r.pixelsWide {
    if let k = r.colorAt(x: x, y: y), k.alphaComponent > 0.05 { a = min(a,x); c = max(c,x); b = min(b,y); d = max(d,y) } } }
  print(p, a, b, c - a + 1, d - b + 1)
}
EOF
swift "$S/bbox.swift" assets/img/badges/google-play-xx.png
sips -c <h> <w> --cropOffset <y> <x> assets/img/badges/google-play-xx.png
```
Ảnh tải từ mạng: lưu vào thư mục trống riêng trong scratchpad trước, kiểm tra bằng `file`, rồi mới chép vào `assets/`.

## 4. Báo cáo
Nói rõ đã chụp/kiểm tra trang nào, chưa kiểm tra trang nào.
