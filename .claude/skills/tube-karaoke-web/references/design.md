# Thiết kế và animation

## Màu và chữ (`:root` trong `assets/css/style.css`)
- `--red #e7383a` (BrandRed của app), `--red-hot #ff2a2d`, `--red-deep #8f0f14`, nền `--bg #080505` (LaunchBackground của app), chữ `#f6eeee`, chữ phụ `#b8a9a9`.
- Font: Be Vietnam Pro 400–900. Trang pháp lý: font hệ thống, có chế độ sáng + tối riêng.

## Các khối trang chủ (theo thứ tự)
1. **Thanh trên cùng** (cố định, mờ nền khi cuộn): logo + "Tube Karaoke" (ẩn chữ dưới 480px), menu (Tính năng, Cách dùng, Quyền riêng tư → `privacy.html`, Hỏi đáp), nút đỏ `.nav-cta` → `#download`, menu ngôn ngữ `.lang-menu` (`<details>`), nút ☰ trên mobile.
2. **Hero**: ảnh nền Ken Burns + parallax, đốm sáng bay, tiêu đề 2 dòng trượt lên (dòng 2 chữ gradient chạy), đoạn giới thiệu, 2 huy hiệu cửa hàng, 3 ý nhỏ (0 tài khoản, 🎤, 📱 Android & iOS); bên phải icon app nổi bồng bềnh + vòng sóng lan + nốt nhạc bay + cột equalizer.
3. **Dải chữ chạy ngang** (dừng khi rê chuột).
4. **Tính năng**: 6 thẻ, hiện dần khi cuộn, nghiêng theo chuột + đốm sáng theo chuột.
5. **Cách dùng**: 4 bước tự đổi bước sáng mỗi 2,6s + khung máy tính bảng CSS: lời bài hát tô vàng như karaoke, danh sách gợi ý trượt vào/ra, nút tròn trắng nhấp.
6. **Số liệu**: 4 ô đếm số khi cuộn tới.
7. **Hỏi đáp**: 5 câu `<details>`.
8. **Tải app** `#download`: khối đỏ có vệt sáng xoay, icon, 2 huy hiệu.
9. **Chân trang**: hàng link + đường kẻ + `© 2023 Tube Karaoke` căn giữa.

## Đã bỏ theo yêu cầu (đừng thêm lại)
- Nhãn "Miễn phí trên Android & iOS" phía trên tiêu đề hero (đã chuyển thành nút trên thanh menu).
- Khối "Quyền riêng tư là mặc định".
- Dòng tuyên bố "không liên kết với YouTube/Google…" ở chân trang mọi trang.
- Chữ "Sắp ra mắt trên App Store".
- Logo ở chân trang.

## Quy tắc
- Mọi animation tắt khi `prefers-reduced-motion: reduce`.
- Mobile: không cuộn ngang; thanh menu phải vừa 320px (đã có `.cta-short`, ẩn mũi tên, thu khoảng cách).
- Huy hiệu: chiều cao 52px (44px dưới 400px), không vẽ lại, không đổi màu; ảnh PNG đã cắt viền trong suốt và `width/height` trong HTML là kích thước thật.
- Nút/khối mới dùng lại token màu, bo góc `--radius 22px`, easing `--ease`.
