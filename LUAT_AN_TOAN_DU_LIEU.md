# LUẬT AN TOÀN DỮ LIỆU: vietnhatcorp.net

Phiên bản 1.0 · 27/12/2026 · Áp cho mọi AI và mọi người sửa web hoặc sửa repo này.
Luật này **thắng mọi file khác** khi có xung đột về ghi, xoá, 301.

## A. Sáu luật cứng

1. **Đọc trước, ghi sau.** Phải đọc bản đang live của đúng URL ngay trước khi sửa. Không viết lại từ trí nhớ, từ bản tóm tắt hay từ tin nhắn cũ.
2. **Có bản sao lưu mới được ghi.** Không tạo được sao lưu thì không ghi.
3. **Sửa ít nhất có thể.** Sửa một đoạn thì thay đúng đoạn đó. Chỉ ghi đè cả bài khi vai trang đổi hoặc thiếu nhiều khối bắt buộc.
4. **Không làm mất thứ đang có.** Ảnh, video, catalogue, thông số, giá, dự án, link và FAQ trong bài cũ phải còn trong bài mới, hoặc có lý do bỏ ghi ở nhật ký.
5. **Không xoá, không ẩn, không 301, không đổi slug** nếu người dùng chưa duyệt đúng URL đó.
6. **Đọc lại sau khi ghi.** Nội dung live khác bản đã gửi thì dừng và khôi phục.

## B. Quy trình sửa một URL

| Bước | Việc | Không đạt thì |
| --- | --- | --- |
| 1 | Tra `phan-vai-url.csv`: vai, từ khoá, `trang_manh` | Không có dòng: dừng |
| 2 | Đọc bản live, ghi lại `updated_at` | Đọc lỗi: dừng |
| 3 | Lưu bản cũ: `id`, `handle`, Title, HTML, tags, giá | Dừng |
| 4 | Soạn bản mới | |
| 5 | Chạy `python kiem_tra.py noi-dung cu.html moi.html` | Có dòng `CHẶN`: sửa lại, không ghi |
| 6 | Kiểm `updated_at` lần nữa. Khác bước 2 nghĩa là có người vừa sửa | Quay về bước 2 |
| 7 | Ghi lên web | Lỗi: đọc lại xem đã ghi chưa rồi mới thử lại |
| 8 | Đọc lại: HTML, slug, trạng thái hiển thị, giá, SKU | Khác: khôi phục ngay |
| 9 | Ghi nhật ký: ngày, URL, Title cũ → mới, đã bỏ gì, tên bản sao lưu | |

Với tiện ích MCP Haravan: `haravan_update` và `haravan_replace_text` tự sao lưu và tự đọc lại. Dùng `backup_list` để xem, `backup_restore` để khôi phục. Luôn truyền `expected_updated_at`. **Không dùng `force=true`** nếu người dùng chưa đồng ý.
Công cụ khác không tự sao lưu thì AI phải tự làm bước 3 và 8.

## C. Phép so bản cũ và bản mới

| Kiểm | CHẶN khi |
| --- | --- |
| Ảnh | Thiếu bất kỳ `src` nào của bản cũ |
| Video, catalogue | Thiếu iframe hoặc link PDF/Drive của bản cũ |
| Thông số | Mất con số có đơn vị (tấn, kg, mm, m, L, HP, kW, tỷ…) |
| Link nội bộ | Mất link `/products/`, `/collections/`, `/pages/`, `/blogs/` |
| Độ dài | Chữ hiển thị giảm trên 40% |
| Thẻ cấm | Thêm `<h1>`, `<style>`, `<script>`, `class=` |
| Chuỗi cấm | Có "CẦN BỔ SUNG", "Đang cập nhật", ghi chú biên tập |

Số mới xuất hiện mà bản cũ không có được báo `CẢNH BÁO`: phải chỉ ra nguồn (catalogue, tem, báo giá). Không có nguồn thì xoá.

**Được phép bỏ có chủ đích** (cắt phần sai vai, sửa số sai, gỡ link 404): liệt kê từng mục bị bỏ, lý do và nơi chuyển tới. Phần kiến thức cắt khỏi Collection hoặc Product phải được **chép sang trang đích trước**, rồi mới cắt ở trang nguồn.

## D. Làm theo đợt

- Không cần duyệt từng bài (chủ web chốt 27/12/2026).
- Sau đó làm liên tục, không giới hạn số URL mỗi ngày (chủ web chốt 27/12/2026). Đăng theo lô 5 URL, kiểm xong lô này mới sang lô sau.
- Dừng cả đợt khi: 2 URL liên tiếp bị `CHẶN`, 1 lần phải khôi phục, hoặc giá, SKU, slug bị đổi ngoài ý muốn.
- `trang_manh` = CÓ: làm sau cùng, sửa xong chờ 14 ngày rồi mới sửa tiếp trang đó.

## E. Gộp, xoá, 301

1. Người dùng duyệt đúng cặp nguồn → đích.
2. Lưu bản đầy đủ của cả hai trang.
3. Chép phần riêng của trang nguồn sang trang đích, kiểm live.
4. Đặt 301, kiểm đích đúng ý người tìm. Không 301 về trang chủ.
5. Sửa link nội bộ đang trỏ về trang nguồn.
6. Ẩn trang nguồn trước. Chỉ xoá hẳn sau 90 ngày và khi có yêu cầu mới.

## F. An toàn cho chính repo này

Đã có hai lần `Haravan.md` bị ghi đè sai nội dung (09/09 và 10/09/2026).

1. Không sửa thẳng `main`. Tạo nhánh, mở Pull Request, xem phần thay đổi rồi mới gộp.
2. Trước khi gộp: `python kiem_tra.py repo`. Có `CHẶN` thì không gộp.
3. Mỗi lần gộp vào `main` ghi 1 dòng nhật ký. Không force-push, không xoá lịch sử.
4. Sửa đúng đoạn cần sửa. File mới ngắn hơn bản cũ trên 20% thì phải giải thích.
5. Khôi phục: mở file trên GitHub → **History** → chọn bản cũ → chép lại nội dung.
6. **Không đưa lên repo:** token Haravan, file khoá JSON của Google, mật khẩu, dữ liệu khách hàng.

## G. Khi lỡ mất dữ liệu

1. Dừng mọi lệnh ghi.
2. `backup_list` theo `id`, chọn bản ngay trước lỗi, `backup_restore`.
3. Đọc lại trang live, so với bản sao lưu.
4. Không có sao lưu: báo người dùng ngay, không tự viết bù.
5. Ghi sự cố và cách tránh vào nhật ký dưới đây.

## Nhật ký
- 27/12/2026, v1.0. Tạo mới trước đợt sửa nội dung toàn web.
- 27/12/2026. Đổi tác giả 31 bài từ "Antigravity MCP" sang "Cao Hà".
- 27/12/2026. Thay "thành lập 2013, hơn 10 năm…" bằng "thành lập 2019, đội ngũ trên 10 năm…" ở toàn bộ sản phẩm, bài viết, trang, danh mục còn sót. Quét lại 594 mục: 0 chỗ còn "thành lập 2013". Mỗi trang có bản sao lưu riêng.
- 27/12/2026. Viết lại `/products/cau-xcmg-8-tan-sqs200-6`. Bỏ câu "chương trình khuyến mãi", "cứu hộ phương tiện" và lời khen chung chung của bản cũ. Bản sao lưu: `2026-12-27T14-39-29-690Z_product_1045951638.json`.
- 27/12/2026. Viết lại `/products/xe-tai-cau-8-tan-xcmg-sqs200-lap-chenglong`. Bỏ "ra cần 18,83 m / 37 giây" vì không khớp chiều dài cần, bỏ câu "rẻ hơn hàng trăm triệu", "bán chạy". Bản sao lưu: `2026-12-27T14-54-02-280Z_product_1050495632.json`.
- 27/12/2026. Chủ web giao: tự viết lại và đăng, không cần duyệt từng bài. Việc này KHÔNG bao gồm xoá, ẩn, 301 hoặc đổi slug; các việc đó vẫn phải hỏi theo đúng URL.
- 27/12/2026. Đăng `/products/howo-6x4-gan-cau-xcmg-sqs200-6-nang-dau`. Bỏ câu chở máy cỡ 70–75 (vượt tải), bỏ "18,83 m / 37 giây", bỏ chiều cao 2.950 mm. Sao lưu: `2026-12-27T15-09-07-366Z_product_1078788100.json`.
- 27/12/2026. Sửa loạt: thay link chết trong bài, bỏ "giá tốt nhất" ở các câu báo giá, gỡ chữ nháp "[Hình ảnh…]", "[CHÈN VIDEO…]". Mỗi trang có bản sao lưu riêng giờ 15:13–15:19 UTC.
- 27/12/2026. Lô 1: `/products/cau-lop-50-tan-xcmg`, `/products/cau-lop-25-tan-xcmg-qy25kc`, `/products/xe-cuu-ho-chenglong-m3`. Tên trang 50 tấn đổi từ "Cẩu Bánh Lốp 50 Tấn XCMG - VUA CẨU CÔNG TRÌNH QY50KD" thành "Cẩu Bánh Lốp 50 Tấn XCMG QY50KD: Thông Số & Báo Giá". Sao lưu giờ 15:36 UTC. Từ đây chạy theo `cong-cu/HUONG_DAN.md`, sổ trang đã làm là `da-lam.csv`.
- 27/12/2026. Lô 2: đăng 16 trang sản phẩm (xem `da-lam.csv`), đổi 11 tên trang có khẩu hiệu hoặc quá dài. Sao lưu giờ 15:50–15:53 UTC. Khoá an toàn chặn KS3105 một lần vì ngắn quá nửa, đã đưa lại thông tin bị rơi rồi mới đăng, không dùng `force`.
- 28/12/2026. Lô 64: đăng 16 trang cẩu cũ (xem `da-lam.csv`), không đổi tên, giá, slug. Sửa số sai: GR-600EX-3 là máy Mitsubishi 200 kW, 36 km/h (bài cũ ghi Cummins 194 kW, 25 km/h); Maeda LC785 rộng 2.350 mm. Sao lưu giờ 14:46–14:47 UTC.
- 29/12/2026. Thực hiện đủ 4 quyết định 29/12 (đổi 12 mâm quay toa về giá 0, hiện và đăng lại xe hút tro bay, ẩn Staria và bộ phụ tùng Isuzu kèm dọn 3 link nội bộ, sửa link SWCH650V) và viết lại, đăng đủ 13/13 trang sản phẩm mạnh còn lại (giữ nguyên tên trang, bỏ chữ VAT và dữ liệu chưa có nguồn, kiểm live 100% HTTP 200, 52/52 ảnh và 67/67 link). Sao lưu tại `C:\Users\ADMIN\HaravanBackup` (06:27–06:30 UTC).
