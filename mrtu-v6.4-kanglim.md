# Instruction v6.4 — Xe tải gắn cẩu Kanglim (bản con của v6.0) — Site Map / Audit Baseline
Phiên bản: v6.4.3 · Cập nhật 30/11/2026
Nguồn đối chiếu: Rà soát & chuẩn hóa toàn diện live Haravan 30/11/2026 · Catalogue gốc Kanglim Co., Ltd. (`adk-4840.pdf`) · Hồ sơ ĐKVN số `12907/NVICC09-01/26-00` (KS3105).

> **Trạng thái cụm (30/11/2026):** Đã hoàn tất chuẩn hóa Pillar `/pages/cau-kanglim` (kèm khối H4.17 17 thẻ sản phẩm ảnh 4:3 `72×54px`), Collection `/collections/kanglim`, 5 Collection tải trọng dùng chung (3T, 5T, 7–8T, 10–13T, 15T), 17 Product xe tải gắn cẩu Kanglim, 1 Product phụ tùng mâm quay toa, 9 bài Blog/Cluster cốt lõi, Pillar giá tổng `/pages/bang-gia-xe-tai-gan-cau-cap-nhat` và mạng lưới điều hướng đa hãng. Đạt **0 lỗi CSS Grid (3+1), 0 link gãy 404, 0 chuỗi cấm P21/P22, 0 `Default Title`, 100% liên kết Hub & Spoke hài hòa không ăn thịt từ khóa**.

## 0.0. Vai của bản này

- Đây là **Instruction con v6.4**, dành riêng cho cụm **xe tải gắn cẩu Kanglim** (hãng cẩu Kanglim gắn trên các xe nền). **Site Map nằm ngay trong bản này** (mục 3 → 6).
- Kế thừa 100% **`mrtu-v6.0-core.md` (v6.0.11)** — tầng nội dung, và **`Haravan.md` (v6.H.5)** — tầng trình bày.
- Bản này **không** đặt quy tắc viết, trình bày hay CTA riêng. Chỉ giữ: sitemap, slug, mã model, registry, luật phân vai, luật số cốt lõi, bảng audit. Mọi thứ về màu · HTML · CTA · bảng · khối chốt · số chữ · quy cách file đầu ra: **theo v6.H**.
- Xung đột: trình bày → v6.H thắng · intent / vai URL / registry / dữ liệu / luật khuyết dữ liệu → v6.0 thắng · slug / mã model / sitemap → bản này thắng.
- Ranh giới với bản con khác (không ghi đè quyết định của nhau):
  - **6.2 Soosan** — Collection tải trọng, Pillar chung, Cluster pháp lý là **dùng chung**, 6.4 không sở hữu.
  - **6.3 Mâm quay toa** — `/products/mam-quay-toa-kanglim` và bài so sánh mâm quay toa thuộc 6.3 (đã nối link về `/pages/cau-kanglim`).
  - **6.6 Cẩu cũ** — URL cũ `xe-hyundai-hd320-2012-cau-kanglim-ks5206-15-tan-cu` đã gỡ khỏi kho nên toàn bộ internal link trỏ tới URL 404 này trong cụm 6.4 đã được dọn sạch.
- Lệnh cập nhật: `~~6.4` cho sitemap / slug / model / registry / audit · `~~6.0` cho quy tắc nội dung · `~~6.H` cho trình bày.
- Mọi lần sửa bản này: trả về **nguyên file** để dán đè (v6.0 mục 19).

### 0.0.1. Luật khuyết dữ liệu — đọc trước khi viết bài cụm này

Bản con **được phép** ghi "CẦN BỔ SUNG" / "CẦN TẠO" trong chính file này (đây là sổ theo dõi). Các chuỗi đó **không bao giờ chảy vào bài viết**.

| Trong file này ghi | Khi viết bài thì làm gì |
| --- | --- |
| Ô "CẦN BỔ SUNG" trong bảng mục 8.1 | Bỏ DÒNG chỉ tiêu đó khỏi bảng thông số + 1 dòng ở mục 16.3 |
| Thiếu quá nửa chỉ tiêu của một bảng / khối | Bỏ CẢ KHỐI + gỡ heading, câu dẫn, dòng mục lục, link trỏ tới nó |
| "CẦN TẠO" ở registry mục 9 / đề xuất mục 6.2 | Trong bài vẫn đặt link theo slug đã chốt, **không ghi chú cạnh link**; trạng thái URL khai ở 16.3 |
| Kho Purple Cow mục 12 còn trống | Lấy Purple Cow từ nguồn dịch vụ; vẫn không đủ 4 tiêu chí → bỏ khối, khai 16.3 |
| Mục 11 ghi một nhận định hãng/đại lý **chưa có bằng chứng** | Không đưa nhận định đó vào bài cho tới khi có bằng chứng |

Cấm tuyệt đối trong thân bài: "Đang cập nhật" · "CẦN BỔ SUNG" · "CẦN TẠO" · "cần xác minh" · "chờ catalog" · "theo Map" · "N/A" · `[ ]` · dấu `—` thay cho số · ô bảng trống. Chi tiết: v6.0 mục 10.1.

---

## 0. Phạm vi cụm

Không ghi số lượng ở đây. Nguồn duy nhất là các danh sách bên dưới — muốn biết bao nhiêu thì đếm dòng.

| Hạng mục | Nguồn duy nhất | Ghi chú |
| --- | --- | --- |
| Product trong lưới Collection | mục 4 | Toàn bộ đang live, chuẩn biến thể & `inventory_management: null` |
| Model cẩu | mục 2 | Đã đối chiếu Catalogue gốc `adk-4840.pdf` & ĐKVN |
| Pillar chung | `/pages/xe-tai-gan-cau` | Dùng chung toàn ngành cẩu |
| Pillar hãng | `/pages/cau-kanglim` | ✅ Live — chuẩn v6.H kèm khối thẻ sản phẩm H4.17 |
| Collection hãng | `/collections/kanglim` | ✅ Live — chuẩn v6.H, Title "Xe tải gắn cẩu Kanglim" |
| Collection tải trọng | mục 3 | Dùng chung đa hãng (đã chuẩn hóa Flexbox & xóa link 404) |
| Blog / Cluster đang live | mục 6.1 | Đầy đủ Hub model & Cluster giá, so sánh, chọn tải, chọn xe nền |
| Cluster pháp lý | `/blogs/news/phap-ly-dang-kiem-xe-cau-2026` | Dùng chung mọi hãng |

## 0.1. Luật số đếm mở (áp theo v6.0 mục 15)

- Danh sách Product · Blog · Collection của cụm này là **danh sách mở**, sẽ còn tăng.
- **Số lượng không được khai ở bất kỳ đâu ngoài chính danh sách liệt kê.** Không cột đếm, không câu tổng kết số.
- **Cấm** số đếm model / cấu hình trong Title · Meta · Slug · H2 · 100 từ mở bài · CTA.
- **Cấm năm trong H2 / tiêu đề khối của Collection** (Collection evergreen — v6.0 mục 10).

---

## 1. Định danh cụm & quy ước slug

**Định nghĩa chuẩn dùng lại toàn cụm (1 câu):** Cẩu Kanglim là dòng cần cẩu thủy lực gắn trên xe tải của hãng Kanglim (Hàn Quốc), hệ mã KS, được VietNhatCorp lắp trên các xe nền Dongfeng, Chenglong, Hino, Isuzu, UD Trucks và HOWO.

**Slug đang live — giữ nguyên, không đổi.** Mọi internal link **chỉ dùng dạng canonical `/products/{handle}`** (tuyệt đối không dùng `/collections/kanglim/products/{handle}`).

**Khung slug bài mới:**
- Product mới: `/products/{xe-nen}-gan-cau-{model}-{X}-tan`
- Blog hub model mới: `/blogs/news/cau-kanglim-{model}-{X}-tan`
- Cluster: `/blogs/news/{chu-de}-kanglim`
- Page hãng: `/pages/cau-kanglim`

---

## 2. Mã model đã chốt (đối chiếu `adk-4840.pdf` & ĐKVN)

- **Đang có Product live tại VietNhatCorp (CHỈ viết bài, gắn link và đưa lên nội dung web cho 6 mã có xe thật này):** `KS1056` (5T) · `KS1256G-II` (6,6–7T) · `KS2056T-S` (8T) · `KS2825` (12T) · `KS3105` (13T) · `KS5206` (15T).
- **Luật phạm vi cứng:** Tuyệt đối **không tạo bài viết Product/Blog và không liệt kê trên thân bài web** cho các mã cẩu trong Catalogue `adk-4840.pdf` chưa có xe nền thật trên website (`KS733N` · `KS734N` · `KS735N` · `KS1065` · `KS1066` · `KS2056H` · `KS2057H` · `KS2605`). Chỉ cập nhật khi có xe thực tế lên bài.
- **Đã giải quyết 3 điểm đối chiếu cũ:**
  1. `KS1256G` và `KS1256G-II`: Catalogue gốc `adk-4840.pdf` trang 3 & 5 xác nhận mã chuẩn là **`KS1256G-II`** (sức nâng thiết kế 6.600 kg @ 2,5 m, thương mại xếp nhóm 6,6–7 tấn).
  2. `KS5206`: Thống nhất gọi **`KS5206`** (15.000 kg @ 3,2 m, bơm đôi `82 + 82 lít/phút`).
  3. `KS2056T-S`: Thống nhất cách viết gạch nối **`KS2056T-S`** trên toàn cụm.

---

## 3. Tầng trên

| Tầng | URL | Vai | Trạng thái |
| --- | --- | --- | --- |
| Pillar chung | `/pages/xe-tai-gan-cau` | Tổng quan toàn ngành, không nhắm hãng | ✅ Live — dùng chung |
| Pillar hãng | `/pages/cau-kanglim` | Kiến thức hãng: là gì · xuất xứ · cách đọc mã KS · biểu đồ tải · khối H4.17 | ✅ Live (`id=1004525213`) — chuẩn hóa 28/11/2026 |
| Collection hãng | `/collections/kanglim` | Danh mục điều hướng mua xe tải gắn cẩu Kanglim | ✅ Live (`id=1002644417`) — chuẩn hóa 28/11/2026 |
| Collection tải trọng | `/collections/xe-tai-gan-cau-3-tan` | Đa hãng | ✅ Live (`id=1004546891`) — đã chuyển Flexbox, xóa chuỗi cấm |
| Collection tải trọng | `/collections/xe-tai-gan-cau-5-tan` | Đa hãng | ✅ Live (`id=1004544898`) — đã chuẩn hóa v6.H |
| Collection tải trọng | `/collections/xe-tai-gan-cau-7-8-tan` | Đa hãng | ✅ Live (`id=1004784492`) — đã chuyển Flexbox, đủ 6 xe Kanglim 7–8T |
| Collection tải trọng | `/collections/xe-tai-gan-cau-10-13-tan` | Đa hãng | ✅ Live (`id=1004784510`) — đủ 6 xe Kanglim 12–13T |
| Collection tải trọng | `/collections/xe-tai-gan-cau-15-tan` | Đa hãng | ✅ Live (`id=1003209774`) — đã chuyển Flexbox 3×2, đủ 4 xe Kanglim 15T |
| Cluster pháp lý | `/blogs/news/phap-ly-dang-kiem-xe-cau-2026` | Dùng chung mọi hãng | ✅ Live |

---

## 4. Tầng Product (danh sách mở)

| # | Product ID | Handle (`/products/...`) | Xe nền · Cẩu | Nhóm tải | Giá niêm yết | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `1041199545` | `dongfeng-b180-gan-kanglim-ks1056-5-tan` | Dongfeng B180 · KS1056 | 5 tấn | 0₫ (Liên hệ) | ✅ Live — chuẩn v6.H & Hub link |
| 2 | — | `cau-tu-hanh-kanglim-ks1256g-ii-6-6-tan-thong-so-ung-dung` | Kanglim KS1256G-II (cẩu rời cũ) | — | — | ⛔ Đã gộp & **301 → `/blogs/news/kanglim-ks1256g-ii-6-tan`** |
| 3 | `1074013230` | `danh-gia-xe-cau-dongfeng-b180-kanglim-ks1256g-ii-2026` | Dongfeng B180 · KS1256G-II | 7–8 tấn | 0₫ (Liên hệ) | ✅ Live — đã chuyển từ 5T sang 7–8T, sửa Variant |
| 4 | `1070492890` | `xe-tai-chenglong-m3-gan-cau-kanglim-7-tan-ks1256g` | Chenglong M3 4×2 · KS1256G-II | 7–8 tấn | 1.850.000.000₫ | ✅ Live — chuẩn v6.H & Hub link |
| 5 | `1050903268` | `chenglong-gan-kanglim-ks2056t-s` | Chenglong LZ1250M5 3 chân · KS2056T-S | 7–8 tấn | 2.250.000.000₫ | ✅ Live — chuẩn v6.H & Hub link |
| 6 | `1070691348` | `xe-tai-isuzu-fvz-gan-cau-kanglim-ks2056-8-tan` | Isuzu FVZ 6×4 · KS2056T-S | 7–8 tấn | 0₫ (Liên hệ) | ✅ Live — đã gán thêm vào 7–8T |
| 7 | `1070629664` | `ud-truck-4-chan-lap-cau-kanglim` | UD Trucks 4 chân · KS2825 | 10–13 tấn | 0₫ (Liên hệ) | ✅ Live — đã gán thêm vào 10–13T, sửa Variant |
| 8 | `1037837407` | `xe-cau-tu-hanh-12-tan-l315-lap-ks2825` | Dongfeng L315 8×4 · KS2825 | 10–13 tấn | 3.100.000.000₫ | ✅ Live — chuẩn v6.H & Hub link |
| 9 | `1074015245` | `xe-dongfeng-5-chan-cau-kanglim-12-tan` | Dongfeng 5 chân 10×4 · KS2825 | 10–13 tấn | 3.400.000.000₫ | ✅ Live — chuẩn v6.H & Hub link |
| 10 | `1050300147` | `xe-tai-gan-cau-chenglong-kanglim-12-tan-ks2825` | Chenglong LZ1310M5 8×4 · KS2825 | 10–13 tấn | 3.100.000.000₫ | ✅ Live — chuẩn v6.H & Hub link |
| 11 | `1075790682` | `dongfeng-4-chan-cau-he-ks3105-13-tan` | Dongfeng 4 chân 340HP · KS3105 | 10–13 tấn | 3.110.000.000₫ | ✅ Live — nối Hub K10 & Pillar |
| 12 | `1050602831` | `xe-cau-15-tan-chenglong-gan-kanglim-ks5206` | Chenglong LZ1340 10×4 · KS5206 | 15 tấn | 3.450.000.000₫ | ✅ Live — chuẩn bơm 82+82 L/p |
| 13 | `1057123329` | `xe-cau-15-tan-kl340-gan-ks5206` | Dongfeng KL340 8×4 · KS5206 | 15 tấn | 0₫ (Liên hệ) | ✅ Live — xóa link 404, sửa Variant, bơm 82+82 L/p |
| 14 | `1044613637` | `xe-ud-quester-gan-kanglim-ks5206-15-tan` | UD Quester 8×4 · KS5206 | 15 tấn | 0₫ (Liên hệ) | ✅ Live — xóa link 404, sửa Variant, bơm 82+82 L/p |
| 15 | `1037849514` | `xe-tai-dongfeng-gan-cau-kanglim-ks5206` | Dongfeng L315 8×4 · KS5206 | 15 tấn | 0₫ (Liên hệ) | ✅ Live — đã thay bộ ảnh thật KS5206 4:3, xóa 2 ảnh nhầm KS2825 |
| 16 | `1078269361` | `howo-tx350-kanglim-ks3105` | HOWO TX350 8×4 · KS3105 | 10–13 tấn | 3.140.000.000₫ | ✅ Live — chuẩn Flexbox 3×2, nối Hub K10 & Pillar |
| 17 | `1077974495` | `hino-fm8jw7a-gan-cau-ks2056t-s-8-tan` | Hino 500 FM8JW7A 6×4 · KS2056T-S | 7–8 tấn | 3.000.000.000₫ | ✅ Live — đã chuẩn hóa 5 ảnh từ 16:9 sang 4:3 (`1200×900`) |
| 18 | `1077978102` | `dongfeng-n270-gan-cau-ks2056t-s-8-tan` | Dongfeng N270 6×4 · KS2056T-S | 7–8 tấn | 2.300.000.000₫ | ✅ Live — đã sửa link 301 sang `kl270-gan-cau-scs746l-8-tan` |

*(Ngoài lưới xe tải gắn cẩu: `/products/mam-quay-toa-kanglim` `id=1065447324` thuộc cụm 6.3 đã được cập nhật link sang `/blogs/news/so-sanh-mam-quay-toa-cau-tadano-unic-soosan-kanglim` và `/pages/cau-kanglim`.)*

---

## 6. Tầng Blog / Cluster / Page

### 6.1. Toàn bộ bài viết đang Live thuộc cụm & giao thoa

| Mã | URL | Vai / Từ khóa sở hữu | Trạng thái |
| --- | --- | --- | --- |
| **P1** | `/pages/cau-kanglim` | Pillar hãng: "cẩu Kanglim là gì · của nước nào · có tốt không · mã KS" | ✅ Live — chuẩn v6.H + khối H4.17 17 xe |
| **Hub 6,6T** | `/blogs/news/kanglim-ks1256g-ii-6-tan` | Blog hub model `KS1256G-II` | ✅ Live — gỡ class CSS, nối K3 |
| **K7 (Hub 8T)** | `/blogs/news/cau-kanglim-ks2056t-s-8-tan` | Blog hub model `KS2056T-S` | ✅ Live — bổ sung link Hino FM8JW7A & Dongfeng N270 |
| **K1 (Hub 12T)** | `/blogs/news/cau-kanglim-ks2825-12-tan` | Blog hub model `KS2825` | ✅ Live — gỡ class CSS, khôi phục icon tròn 40px |
| **K10 (Hub 13T)** | `/blogs/news/cau-kanglim-ks3105-13-tan` | Blog hub model `KS3105` (ĐKVN + `adk-4840.pdf`) | ✅ Live — xuất bản mới 28/11/2026 |
| **K2 (Hub 15T)** | `/blogs/news/cau-kanglim-15-tan-ks5206` | Blog hub model `KS5206` (nhận 301 từ `cau-kanglim-ks5206-15-tan`) | ✅ Live — chuẩn hóa bơm 82+82 L/p & góc 0–82° |
| **K3 (Giá)** | `/blogs/news/bang-gia-xe-tai-gan-cau-kanglim` | Cluster giá: "bảng giá xe tải gắn cẩu Kanglim", "giá xe cẩu Kanglim" | ✅ Live — xuất bản mới 28/11/2026 |
| **K4 (So sánh)** | `/blogs/news/so-sanh-cau-kanglim-ks2825-va-ks5206` | Cluster so sánh nội bộ 12T vs 15T | ✅ Live — chuẩn hóa bơm 82+82 L/p, nối K10 & K3 |
| **K6 (Tư vấn)** | `/blogs/news/chon-cau-kanglim-theo-tai-trong` | Cluster chọn cẩu Kanglim theo tải trọng 5–15T | ✅ Live — gỡ class CSS, nối K10 & K3 |
| **K9 (Xe nền)** | `/blogs/news/chon-xe-nen-gan-cau-kanglim` | Cluster chọn xe nền gắn cẩu Kanglim | ✅ Live — bổ sung Hino FM8JW7A & HOWO TX350 |
| **Đa hãng** | `/blogs/news/so-sanh-cau-tu-hanh` | So sánh 4 hãng Everdigm – Kanglim – Soosan – Dongyang | ✅ Live — sửa link 404 pháp lý, sửa Flexbox, nối `/pages/cau-kanglim` |
| **Đa hãng 15T** | `/blogs/news/so-sanh-cau-15-tan-everdigm-kanglim-dy-soosan` | So sánh 4 dòng cẩu 15 tấn Hàn Quốc | ✅ Live — chuẩn hóa bơm 82+82 L/p, nối `/pages/cau-kanglim` |

*(Ghi chú: Đề xuất K8 `so-sanh-cau-kanglim-va-soosan` không cần tạo riêng vì đã có `/blogs/news/so-sanh-cau-tu-hanh` phủ trọn trục thương hiệu Hàn Quốc, tránh trùng lặp intent).*

---

## 8. Bảng số cốt lõi theo model (đã mở khóa từ `adk-4840.pdf` & ĐKVN)

| Model | ① Sức nâng lớn nhất @ bán kính | ② Sức nâng @ bán kính xa nhất | ③ Bán kính làm việc lớn nhất | ④ Chiều cao nâng lớn nhất | Hệ thủy lực & Chân chống | Nguồn xác thực |
| --- | --- | --- | --- | --- | --- | --- |
| **KS733N / 734N / 735N** | 3.000 kg @ 2,0–2,5 m | 700@7,5m / 500@9,8m / 340@12,1m | 7,5 / 9,8 / 12,0 m | 9,5 / 11,3 / 13,5 m | 40 L/p · 180 kg/cm² · Bình 120 L · Chân 4,15 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.2, 4 |
| **KS1056** | 5.000 kg @ 2,4 m | 250 kg @ 15,5 m | 15,5 m (6 đốt) | 17,6 m | 60 L/p · 200 kg/cm² · Bình 90 L · Chân 5,0 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.2, 4 |
| **KS1065 / KS1066** | 6.000 kg @ 2,0 m | 400@13,3m / 300@15,8m | 13,3 m (5 đốt) / 15,8 m (6 đốt) | 15,3 / 17,8 m | 60 L/p · 200 kg/cm² · Bình 90 L · Chân 5,2 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.2, 5 |
| **KS1256G-II** | 6.600 kg @ 2,5 m | 300 kg @ 18,7 m (150@21,7m Jib) | 18,7 m (21,7 m Jib · 6 đốt) | 21,7 m (23,7 m Jib) | 60 L/p · 230 kg/cm² · Bình 120 L · Chân 5,7 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.3, 5 |
| **KS2056H / KS2056T-S** | 7.100 kg @ 2,4 m (H) / 8.100 kg @ 2,0 m (T-S) | 350 – 400 kg @ 20,3 m | 20,3 m (23,3 m Jib · 6 đốt) | 23,3 m (26,3 m Jib) | 60 L/p · 200–210 kg/cm² · Bình 170 L · Chân 6,0 m | ✅ Catalogue `adk-4840.pdf` tr.3, 6 & Hồ sơ xe T-S |
| **KS2605** | 10.000 kg @ 2,6 m | 600 kg @ 20,3 m | 20,3 m (24,9 m Jib · 5 đốt) | 22,07 m (27,2 m Jib) | 70+70 L/p · 240 kg/cm² · Bình 200 L · Chân 6,3 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.3, 8 |
| **KS2825** | 12.000 kg @ 2,0 m | 1.000 kg @ 20,3 m | 20,3 m (5 đốt) | 22,5 m | Bơm đôi · Cần lục giác 5 đoạn | ✅ Hồ sơ kỹ thuật các xe KS2825 đang phân phối |
| **KS3105** | 13.000 kg @ 2,0–2,8 m (10T@3,0m bản nội địa cũ) | 600 – 830 kg @ 22,5 m | 22,5 m (27,1 m Jib · 5 đốt) | 25,5 – 26,5 m (30,3 m Jib) | 70+70 L/p · 240 kg/cm² · Bình 200 L · Chân 6,3 m | ✅ ĐKVN `12907/NVICC09-01/26-00` & `adk-4840.pdf` tr.3, 9 |
| **KS5206** | 15.000 kg @ 3,2 m | 1.100 kg @ 25,3 m (400@29,9m Jib) | 25,3 m (29,9 m Jib · 6 đốt) | 28,3 m (32,3 m Jib) | 82+82 L/p · 240 kg/cm² · Bình 200 L · Chân 6,3 m | ✅ Catalogue Kanglim `adk-4840.pdf` tr.3, 10 |

---

## 15. Nhật ký

- **28/11/2026 — v6.4.2.** Hoàn tất đợt rà soát & chuẩn hóa toàn diện cụm Kanglim trên Haravan: (1) Mở khóa trọn bộ bảng số cốt lõi mục 8 từ Catalogue gốc `adk-4840.pdf`; đính chính lưu lượng bơm đôi `KS5206` từ `70+70` thành `82+82 lít/phút` và góc nâng `0°–82°` trên toàn bộ bài viết 15 tấn; (2) Xuất bản mới Cluster giá `K3` (`/blogs/news/bang-gia-xe-tai-gan-cau-kanglim`) và Blog hub `K10` (`/blogs/news/cau-kanglim-ks3105-13-tan`), xóa sạch 100% link gãy 404 trên Pillar `/pages/cau-kanglim`, `/collections/kanglim`, các Product KS5206 và bài so sánh đa hãng; (3) Chuẩn hóa bộ 5 ảnh `hino-fm8jw7a-gan-cau-ks2056t-s-8-tan` từ 16:9 sang 4:3 (`1200×900`) và thay bộ 3 ảnh thật KS5206 4:3 cho `xe-tai-dongfeng-gan-cau-kanglim-ks5206` (xóa 2 ảnh nhầm cẩu KS2825); (4) Xóa 100% biến thể `Default Title`, phân nhóm lại `collects` chuẩn tải trọng, chuyển toàn bộ CSS Grid trên các Collection tải trọng 3–15T sang Flexbox cân đối và kéo link Hub & Spoke 100% về `/pages/cau-kanglim`.
- **26/11/2026 — v6.4.1.** Bổ sung Product #16 `howo-tx350-kanglim-ks3105`, mở khóa số cốt lõi KS3105.
- **11/11/2026 — v6.4.0.** Tạo mới baseline audit cụm Kanglim.
