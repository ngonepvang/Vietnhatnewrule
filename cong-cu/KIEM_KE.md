# Kiểm kê hai máy, 29/12/2026 13:00

Đối chiếu ba nguồn: sổ `da-lam.csv` trên GitHub, giờ sửa cuối thật trên Haravan, và mở toàn bộ 386 trang sản phẩm công khai.

## 1. Kết quả
| Loại | Đã viết lại và đăng | Chờ chủ web | Còn lại | Không làm |
| --- | --- | --- | --- | --- |
| Sản phẩm | 364 | 2 | 14 | 3 (đã ẩn hoặc gộp) |
| Blog | 2 | 0 | 109 | 1 |
| Danh mục | 0 | 0 | 67 | 0 |
| Trang tĩnh | 0 | 0 | 32 | 0 |

Bảng tính trên 594 URL trong sổ phân vai. Còn 222 trang chưa viết.

- 386/386 trang sản phẩm công khai mở được (mã 200). Đây là kiểm đường dẫn và khung bài, không phải đọc lại từng số trong 364 bài.
- Không có trang nào trong sổ mà thiếu trên web. Từ 22:51 ngày 28/12 tới lúc kiểm không có sản phẩm nào bị sửa.
- Blog, danh mục, trang tĩnh lần này chỉ đối chiếu theo sổ, chưa mở lại từng trang.

## 2. Máy nào làm gì
Chia theo giờ sửa cuối của 364 trang sản phẩm, xác nhận bằng bản sao lưu trên máy công ty. Trang nào sửa ở cả hai máy thì tính máy sửa sau cùng.
| Máy | Thời gian | Số trang |
| --- | --- | --- |
| Megau (tài khoản `ad`) | 27/12 chiều tới sáng 28/12, và tối 28/12 (21:30 tới 22:51) | 217 |
| Công ty (DESKTOP-912GRS3, tài khoản `ADMIN`) | 28/12, 11:06 tới 16:39 | 147, cùng 2 bài blog |

Kho GitHub là chung, nên AI làm ở máy nào cũng chỉ cần nhánh `main`. Bản sao lưu bài cũ thì riêng từng máy.

## 3. Đang dở đúng chỗ nào
- Lô cuối đã đăng: 5 trang mâm quay toa Komatsu, Sumitomo, Kobelco, Dongyang, Tadano Unic (22:50 ngày 28/12). Không có trang nào soạn dở nửa chừng.
- Việc kế tiếp: 14 trang sản phẩm mạnh ở mục 4. Đã đọc bài cũ, CHƯA viết chữ nào.
- Sau đó: blog, danh mục, trang tĩnh theo `02-VIEC-CON-LAI.csv`.
- Hai trang đã soạn, chờ chủ web: Staria cứu thương (máy xăng 240 hay 272 HP), xe hút tro bay (trang đang ẩn, hiện lại hay bỏ). Bài nằm sẵn ở `noi-dung/` và `bai-dang/` trên GitHub.
- 7 trang máy xúc LiuGong 922E, 925E, 933EHD, 939E, 952EHD, 965F, 975F do người khác tạo tối 28/12. Chưa có trong sổ phân vai, đừng sửa khi chưa hỏi chủ web.

## 4. Ghi chú cho 14 trang sản phẩm còn lại
Giữ tên trang, giữ cụm từ khách đang tìm, bài mới từ 55% số chữ bài cũ trở lên.
| Trang | Cụm từ cần giữ | Lưu ý khi viết |
| --- | --- | --- |
| dau-keo-dien-sany-425 | đầu kéo điện sany, xe đầu kéo điện sany giá bao nhiêu | Pin 423 kWh, đầy tải tới 170 kWh/100 km, tổng 49.000 kg, xe 11.700 kg. Tính tầm chạy phải ghi là phép tính |
| chan-chong-sau | chân chống sau cẩu | 8 ảnh dùng được. Câu "cảm biến từng chân" và "từ 6 tấn phải có" chưa có nguồn |
| binh-tuoi-lop-xe-tai | bình lốp, tưới lốp xe tải, béc tưới lốp, téc nước tưới lốp | Bài cũ nhồi tên tỉnh, bỏ. Tính được khối lượng nước theo dung tích: 500 lít là 500 kg trừ vào tải |
| toi-phu-cho-cau | tời phụ xe cẩu | Phân vai: trang này chỉ nói tời phụ; trang hệ thống cần phụ nói cần phụ |
| he-thong-can-phu-va-toi-phu-cho-xe-tai-gan-cau | cần phụ xe tải gắn cẩu 12–15 tấn | Đừng chép ý của trang tời phụ |
| bo-phu-tung-xe-tai-isuzu | phụ tùng isuzu chính hãng, bảng giá phụ tùng xe tải isuzu, phụ tùng hàng bãi | Câu "đại lý ủy quyền của Isuzu" chưa xác thực, hỏi chủ web, chưa rõ thì bỏ |
| ban-xe-cuu-ho-3-chuc-nang-howo | xe cứu hộ 3 chức năng, xe cứu hộ howo | Xe 8.130 kg, chở 3.495 kg, tổng 11.820 kg; máy 160 mã lực; cẩu 4 tấn. Bảng so với Isuzu, Hyundai không có nguồn, bỏ. Một link trong bài cũ trỏ trang đã gộp |
| bom-thuy-luc-cho-xe-tai-cau-gan-cau | bơm thủy lực xe cẩu | Ảnh thứ hai có logo hãng khác, xem lại. Bơm Hyva "của Italia" chưa có nguồn |
| dung-dich-xu-ly-khi-thai-ure | madin adblue, dung dịch adblue mua ở đâu | Ure 32,5%, ISO 22241. Ảnh đầu là ảnh AI, ghi "Ảnh minh họa" |
| ro-nang-nguoi-composite | giỏ nâng người, rọ nâng người, giỏ nâng người làm việc trên cao | Giỏ 130 kg, 2 người. Chưa có giấy thử cách điện thì KHÔNG viết là an toàn khi gần dây điện. Ô giá đang ghi 25.000.000 |
| ghe-ngoi-dieu-khien-tren-cao-cua-xe-tai-gan-cau | ghế ngồi điều khiển trên cao | 3 ảnh thật. Giữ hai lựa chọn: chính hãng, gia công trong nước bảo hành 1 năm |
| mo-boi-tron-xe-can-cau | mỡ bôi trơn xe cẩu, dầu mỡ bôi trơn cầu trục | Giá 2.800.000 mỗi thùng 20 lít, bỏ chữ VAT. Bỏ cột giá Mobil, Shell vì không có nguồn |
| xe-ban-tai-gan-cau-robot | xe bán tải gắn cẩu | Bài cũ thiếu số cẩu. Trang Palfinger ghi PC 1500: nâng tối đa 990 kg, vươn thủy lực 3,1 m, kéo tay 4,2 m, cẩu nặng 164 kg, quay 325°. Lectura ghi còn 430 kg ở 3,1 m |
| xe-nang-dau-cho-may-chenglong-4-chan | xe nâng đầu chenglong 4 chân | Theo giấy chứng nhận trong bài: chở 15.500 kg, xe 13.870 kg, sàn 9.070 mm, máy 257 kW. Bỏ tên người ký giấy và chữ VAT |

## 5. Lỗi nhỏ cần dọn
- Trang máy khoan SWCH650V còn link tới `/products/xe-tai-gan-cau-co-khoan-hyundai-everdigm-hlc-8026`, trang này đã chuyển sang blog `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm`. Đổi link thẳng.
- Giao diện web có link `/pages/wishlist` báo 404 ở mọi trang. Sửa trong giao diện Haravan, chủ web hoặc người làm giao diện xử lý.
- 12 trang mâm quay toa còn hiện giá 12.000.000 (Kanglim, Caterpillar, Sany, Doosan, Hitachi, Kato, CSS/Hiab, Komatsu, Sumitomo, Kobelco, Dongyang, Tadano Unic). Ba trang mâm khác đã đổi "Liên hệ". Chờ chủ web chốt.

## 6. Công cụ
- Hàm dựng bài và bài đã viết của các trang mạnh: `cong-cu/manh/` trên GitHub (`lib.py`, `a1.py` tới `a7.py`).
- Lịch tự viết mỗi đêm "Viết lại bài vietnhatcorp mỗi đêm" đang tạm ngưng vì máy vắng mặt, tự chạy lại khi máy bật. Nó dùng chung hạn mức Claude của chủ web.

## Chủ web đã quyết, 29/12/2026 12:48 — ĐÃ THỰC HIỆN (29/12 chiều)
- [ĐÃ XONG] Bỏ giá 12 trang mâm quay toa còn 12.000.000: đã sửa ô giá về 0 qua Haravan MCP; 12/12 trang đã hiển thị "Liên hệ".
- [ĐÃ ẨN — chờ xoá vĩnh viễn] `/products/xe-hyundai-staria-cuu-thuong-thong-so`: đã chuyển `published: false` (HTTP 404), không đăng bài nháp.
- [ĐÃ XONG] HIỆN trang `/products/xe-hut-tro-bay-nhiet-dien-giai-phap-hieu-qua-cho-nha-may-nhiet-dien` và đăng bài mới (HTTP 200).
- [ĐÃ ẨN — chờ xoá vĩnh viễn] `/products/bo-phu-tung-xe-tai-isuzu`: đã chuyển `published: false` (HTTP 404), rà toàn web 0 chỗ khác còn "đại lý Isuzu", dọn link chết ở 3 trang liên quan.
- [ĐÃ XONG] Sửa link hỏng trên `may-khoan-xi-mang-dat-sunward-swch650v-125m` sang `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm`.
- [ĐÃ XONG] Lịch tự viết mỗi đêm đã TẮT hẳn (12:53).
- [ĐÃ XONG] 13/13 trang sản phẩm mạnh còn lại (bỏ phụ tùng Isuzu) đã viết lại, kiểm văn phòng & số liệu, giữ nguyên Title và đăng live toàn bộ (378/378 sản phẩm hợp lệ đã hoàn tất).
- Việc tiếp theo: mục "Lượt sau làm sớm", 109 bài blog, 67 danh mục, 32 trang tĩnh (và tự động cập nhật 103 Title SEO nếu chủ web duyệt nâng cấp MCP).
