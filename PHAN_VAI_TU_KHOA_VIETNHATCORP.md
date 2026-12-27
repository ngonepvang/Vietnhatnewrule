# KỊCH BẢN PHÂN VAI & CHỐNG ĂN THỊT TỪ KHOÁ: vietnhatcorp.net

Phiên bản 1.0 · 27/12/2026 · Phạm vi: toàn bộ 594 URL (383 sản phẩm, 112 bài blog, 67 danh mục, 32 trang)
File đi kèm bắt buộc: `phan-vai-url.csv` (mỗi URL một dòng)

> AI sửa bài: đọc mục 0 đến mục 4, tra dòng của URL trong CSV, rồi mới viết. Không có dòng trong CSV thì không viết.

---

## 0. Cách dùng

### 0.1. Quyền ưu tiên
0. `LUAT_AN_TOAN_DU_LIEU.md` quyết định mọi việc ghi, xoá, 301.
1. `phan-vai-url.csv` quyết định **URL nào giữ từ khoá nào**.
2. File này quyết định **luật chuyển từ khoá và luật link**.
3. `mrtu-v6.0-core.md` quyết định dữ liệu, giá, Quality Gate.
4. `Haravan.md` quyết định trình bày.
5. Bản con 6.x quyết định thông số và mã model.

Bản con hoặc sitemap cũ ghi khác CSV về vai trang: **CSV thắng**.

### 0.2. Các cột trong CSV

| Cột | Ý nghĩa |
| --- | --- |
| `vai` | Pillar, Collection, Cluster, Hub model, Product, Dịch vụ, Gộp, Rà soát, Hệ thống |
| `tu_khoa_chinh` | Từ khoá URL này sở hữu. Không URL nào khác được dùng làm từ chính |
| `bien_the` | Cách gõ khác của cùng ý, gom hết vào trang này |
| `cam_nham` | Từ không được đặt ở Title, H1, câu mở bài |
| `link_len` | Các trang bắt buộc phải link tới |
| `viec_can_lam`, `uu_tien` | Việc và thứ tự: 1 làm trước, 3 làm sau |
| `title_de_xuat` | Title mới. Trống nghĩa là giữ Title cũ |
| `trang_manh` | CÓ = từ 15 click trong 90 ngày. Chỉ sửa nhẹ |
| `click_90n` … `truy_van_dang_len` | Số liệu Search Console 25/9 đến 24/12/2026 |

### 0.3. Quy trình 7 bước cho mỗi URL
1. Tra dòng CSV. Ghi lại vai, từ chính, từ cấm.
2. `vai` là Gộp, Nghi trùng, Rà soát hoặc Hệ thống: **dừng, không viết bài**, làm theo cột việc.
3. `trang_manh` = CÓ: chỉ sửa lỗi sai, thêm link, thêm ảnh. Không viết lại, không đổi slug.
4. Viết theo công thức của vai (mục 3).
5. Đặt link theo mục 5.
6. Quét: từ cấm không nằm ở Title, H1, 100 từ đầu.
7. Ghi nhật ký: URL, ngày, Title cũ, Title mới.

---

## 1. Năm luật khoá

1. **Một từ khoá, một URL.** Từ đồng nghĩa gom chung một trang: `xe tải gắn cẩu` = `xe cẩu tự hành` = `xe cẩu thùng` = `xe tải cẩu`; `giỏ` = `rọ` = `rổ nâng người`; `cẩu bánh xích` = `cẩu xích`; `cẩu bánh lốp` = `cẩu lốp` = `cần cẩu bánh hơi`.
2. **Từ bổ nghĩa quyết định trang.** Không có từ bổ nghĩa thì thuộc Collection (ngoại lệ ở luật 5).

| Người tìm gõ thêm | Trang giữ |
| --- | --- |
| là gì, cấu tạo, phân loại, của nước nào, cách đọc mã | Pillar |
| mua, bán, báo giá, hoặc không thêm gì | Collection |
| giá, bảng giá | Cluster giá |
| so sánh, và, hay | Cluster so sánh |
| cách chọn, kinh nghiệm | Cluster tư vấn |
| đăng kiểm, quy định, QCVN | Cluster pháp lý |
| thuê, cho thuê | Dịch vụ |
| hãng + mã cẩu | Hub model |
| xe nền + mã cẩu, hoặc hãng + model + đời | Product |

3. **Collection và Pillar không chung từ chính,** kể cả khi trùng slug (`cau-xich-cu`, `cau-lop-cu`, `cau-cu-trung-quoc`, `bua-dong-coc-starke`, `cau-tu-hanh-xcmg`, `xe-tai-gan-cau`).
4. **Trang đang thắng không bị tước từ đột ngột.** Muốn đổi chủ thì theo mục 2.
5. **Ngoại lệ do số liệu, không áp máy móc:**
   - `/blogs/news/bang-gia-cau-xcmg` giữ cả "cẩu XCMG" trần (372 click, trang số 1).
   - `/pages/xe-cuu-hoa-chua-chay` giữ "xe chữa cháy", "xe cứu hỏa" trần; Collection giữ "xe chữa cháy cứu hỏa", "mua", "báo giá".
   - `/pages/bang-gia-xe-tai-gan-cau-cap-nhat` và `/pages/bang-gia-xe-cau-cu-cap-nhat` giữ nguyên URL, không 301 sang blog.
   - Cẩu bánh lốp XCMG theo tấn (25, 50 tấn…) để Product giữ, vì chưa có Collection theo tấn và đang đứng vị trí 1–4.

---

## 2. Luật chuyển quyền từ khoá: 3 nấc

Dùng khi trang sai vai đang xếp hạng tốt hơn trang đúng vai. **Xoá từ khoá khỏi trang đang thắng ngay lập tức là cách mất hạng nhanh nhất.**

| Nấc | Làm gì | Khi nào sang nấc sau |
| --- | --- | --- |
| 1. Đẩy chủ mới | Sửa Title, H1, mở bài của trang đúng vai. Trang đang thắng thêm 1 link trong 200 từ đầu, anchor đúng từ khoá, trỏ về trang đúng vai. Chưa xoá gì | Trang đúng vai có hiển thị cho từ đó và vị trí ≤ 20 |
| 2. Thu hẹp trang cũ | Title trang cũ thêm từ bổ nghĩa của nó (giá, tên hãng, cấu tạo) | Trang đúng vai vượt trang cũ, hoặc sau 28 ngày |
| 3. Dọn | Bỏ từ trần khỏi H2 và anchor trỏ về trang cũ | Xong |

**Lùi lại:** sau 28 ngày mà tổng click của cả hai trang giảm trên 20%, trả Title cũ và để trang đang thắng giữ từ khoá, rồi sửa CSV.

---

## 3. Công thức theo vai

| Vai | Title | 100 từ đầu phải có | Cấm |
| --- | --- | --- | --- |
| Collection | {Từ chính} + dải tải/dung tích + hãng (nếu là danh mục đa hãng) | Bán gì, cho ai, dải giá có thật, link 3 sản phẩm | Bài kiến thức dài trên lưới sản phẩm |
| Pillar | {Chủ đề} là gì? + phân loại/cấu tạo | Định nghĩa 2 câu, link về Collection | Mua, báo giá |
| Cluster giá | Giá/Bảng giá {đối tượng} | Khoảng giá và ngày cập nhật | So sánh hãng |
| Cluster so sánh | So sánh A và B | Kết luận chọn bên nào, khi nào | Bảng giá |
| Hub model | Cẩu {hãng} {mã} {N tấn}: thông số | 3 số cốt lõi, danh sách xe nền đang bán | Tên một xe nền ở Title |
| Product xe gắn cẩu | {Xe nền + mã} gắn cẩu {hãng} {mã} {N tấn} | Xe nền, số chân, mã cẩu, tải, giá | Mở đầu bằng "Xe cẩu N tấn" |
| Product cẩu cũ | Cẩu bánh {lốp/xích} {N tấn} {hãng} {model} cũ đời {năm} | Đời, giờ máy, tình trạng, giá | "Giá cẩu N tấn" nhiều đời |
| Product khác | {Loại} {hãng} {model} {dung tích/tải} | Thông số chính, giá | Câu quảng cáo |

**Để sản phẩm được tìm thấy, tên phải khớp cách người mua gõ:**
- Ghi **số chân bằng chữ** bên cạnh công thức trục: "3 chân 6x4", "4 chân 8x4". GSC có 782 hiển thị cho "xe tải hino 3 chân fm8jw7a gắn cẩu kanglim ks2056t/s (8 tấn)".
- Ghi **mã không gạch và có gạch** ít nhất một lần trong bài: "SS3506", "Dongyang 3506"; "KS5206", "Kanglim 5206".
- Tải ghi "8 tấn", không ghi "8T" ở Title.
- Bỏ khỏi Title: vượt trội, đỉnh cao, giải pháp tối ưu, siêu phẩm, giá tốt nhất, Vietnhatcorp.

---

## 4. Bảng tranh chấp cần xử lý

Số trong ngoặc là lượt hiển thị 90 ngày của riêng truy vấn đó. "28n" là số của 28 ngày gần nhất.

| # | Truy vấn | Hiện ai đang đứng | Chủ đúng | Cách xử lý |
| --- | --- | --- | --- | --- |
| 1 | xe cứu hộ chenglong m3 (3.463) | 2 sản phẩm chia đôi: 296 và 282 (28n) | `/products/xe-cuu-ho-chenglong-m3` | Trang 3 chức năng đặt "3 chức năng" lên đầu Title, link sang trang kia |
| 2 | xe tải hino 3 chân fm8jw7a gắn cẩu kanglim ks2056t/s (782) | Sản phẩm Chenglong, Collection 7–8 tấn, blog giá | `/products/hino-fm8jw7a-gan-cau-ks2056t-s-8-tan` | Đúng sản phẩm đã có và đã được lập chỉ mục nhưng không được chọn. Đổi Title, thêm link từ 4 trang đang đứng thay |
| 3 | cẩu tháp (842) | Sản phẩm cũ (đã 301), Collection vị trí 8, blog vị trí 10 (28n) | `/collections/cau-thap` | Blog cấu tạo link "cẩu tháp" về Collection ở đoạn đầu |
| 4 | xe cứu hộ 3 chức năng (536) | 3 sản phẩm | `/collections/xe-cuu-ho-giao-thong` | Collection đang vị trí 5 nhưng ít được chọn. Mỗi sản phẩm mở Title bằng tên hãng xe |
| 5 | đầu kéo faw jh6 (498) | 4 sản phẩm đã xoá | `/collections/xe-faw` | Trang FAW 460HP đang 301 về danh mục đầu kéo gắn cẩu, sai ý. Đổi đích; kiểm 4 trang còn lại |
| 6 | dongyang 3506, dongyang ss3506 (395) | Chủ yếu Dongfeng Hoàng Huy | `/blogs/news/cau-dongyang-ss3506-15-tan` | 4 sản phẩm link về Hub, anchor "cẩu Dongyang SS3506" |
| 7 | giá bánh xích 50, 80, 100 (628) | Từng máy cũ riêng lẻ | `/blogs/news/tong-hop-gia-ban-gia-thue-cau-xich-tham-khao` | Thêm bảng giá theo 50, 80, 100 tấn; máy cũ link về |
| 8 | mâm quay toa xe cẩu (373) | Sản phẩm Dongyang vị trí 4 | `/collections/mam-quay-toa-xe-tai-gan-cau` | Chuyển 3 nấc. Trang Dongyang đang 50 click, không đụng Title trước |
| 9 | xe chữa cháy (251) | Blog đô thị 68, Pillar 1 (28n) | `/pages/xe-cuu-hoa-chua-chay` | Blog đổi sang "kích thước xe cứu hỏa" |
| 10 | xe cẩu tự hành 3 tấn, cẩu tự hành 3 tấn (329) | 5 sản phẩm | `/collections/xe-tai-gan-cau-3-tan` | Đưa đúng cụm này lên đầu Title Collection |
| 11 | xe cẩu 8 tấn, xe cẩu tự hành 8 tấn (434) | Blog giá vị trí 8, Collection vị trí 22–45 | `/collections/xe-tai-gan-cau-7-8-tan` | Chuyển 3 nấc |
| 12 | mâm quay toa máy xúc và "… cũ" (324) | 5 sản phẩm theo hãng | Collection mới (mục 6) | Tạo danh mục cho 8 sản phẩm mâm máy xúc |
| 13 | cẩu bánh xích, xe cẩu bánh xích, cần cẩu bánh xích, cẩu xích (616) | 5 URL trộn lẫn | `/collections/cau-xich` | Chuyển 3 nấc từ blog danh sách và sản phẩm XGC50 |
| 14 | xe tải gắn cẩu (116) | Blog giá 12 tấn, Collection 15 tấn | `/collections/xe-tai-gan-cau` | Mọi anchor "xe tải gắn cẩu" trần trỏ về đây |
| 15 | giá xe cẩu (84) | Blog giá 12 tấn | `/pages/bang-gia-xe-tai-gan-cau-cap-nhat` | Các bài giá theo tấn link lên trang này |
| 16 | giá xe cẩu tự hành 3.5 tấn cũ (158) | Bài cũ đã 301 | `/blogs/news/xe-tai-gan-cau-cu-co-nen-dau-tu` | Trang nhận 301 chưa nhắc cụm này, thêm vào Title và H2 |
| 17 | kanglim ks3105 (209) | Sản phẩm Dongfeng 4 chân | `/blogs/news/cau-kanglim-ks3105-13-tan` | Hub đã vị trí 5, tăng link |
| 18 | giỏ nâng người, rọ nâng người (275) | Blog và 2 sản phẩm | `/blogs/news/huong-dan-mua-gio-nang-nguoi-lap-xe-tai-cau` | Sản phẩm luôn kèm chất liệu: thép, composite |

---

## 5. Luật link để sản phẩm được tìm thấy

Trong 383 sản phẩm: **147 sản phẩm không có click nào**, trong đó **41 sản phẩm không có cả hiển thị** suốt 90 ngày. Một phần là trang mới đăng tháng 12.

### 5.1. Đường link chuẩn

```
Trang chủ → Collection tổng → Collection tải / Collection hãng → Product
                    ↕                        ↕
                 Pillar        →         Hub model   ↔  Product
                    ↕
              Cluster (giá, so sánh, pháp lý)  →  Product
```

### 5.2. Số link bắt buộc

| Trang | Link lên | Link ngang | Link xuống |
| --- | --- | --- | --- |
| Product | Đủ các trang ở cột `link_len` | 2–3 sản phẩm khác **cùng tải, khác xe nền** hoặc cùng xe nền, khác tải | Không |
| Hub model | Collection hãng, Collection tải | Hub liền kề cùng hãng | **Tất cả** sản phẩm dùng mã đó |
| Collection | Collection tổng, Pillar | Collection liền kề | Tất cả sản phẩm (lưới) + 3 sản phẩm nêu tên trong mở bài |
| Cluster | Collection và Pillar của cụm | 1–2 Cluster liên quan | Ít nhất 2 sản phẩm |
| Pillar | Trang chủ | Pillar liên quan | Mọi Collection và Cluster của cụm |

### 5.3. Anchor
- Anchor về một URL phải là **từ chính hoặc biến thể** của URL đó trong CSV.
- Không dùng cùng một anchor cho hai URL.
- Không dùng "xem thêm", "tại đây", "Pillar", "bài trụ cột".
- Chỉ link `/products/{slug}`. Không link `/collections/…/products/…`. GSC vẫn thấy 20 URL dạng lồng.

### 5.4. Sản phẩm chưa có hiển thị
1. Có link từ Hub hoặc Collection chưa.
2. Có trong 1 Cluster chưa.
3. Kiểm trạng thái lập chỉ mục bằng `gsc_inspect_url`.
4. Sau 28 ngày vẫn trống: xem lại Title có khớp cách người mua gõ không, trước khi viết dài thêm.

---

## 6. Gộp, 301 và tạo mới

### Gộp / đổi 301 (cần người duyệt từng dòng)

| Nguồn | Đích | Lý do |
| --- | --- | --- |
| `/blogs/news/xe-cuu-hoa-khu-cong-nghiep-dongfeng` | `/blogs/news/xe-chua-chay-danh-cho-khu-cong-nghiep` | Cùng ý "chọn xe theo diện tích KCN"; 1 click so với 15 |
| `/products/dau-keo-faw-460hp-jh6-cau-dau-model-2026` | `/collections/xe-faw` | Đang trỏ sai về đầu kéo gắn cẩu |
| `/products/xe-o-to-nang-nguoi-28m-xcmg` | `/products/xe-o-to-nang-nguoi-28m-xcmg-gks28` | ✅ Người dùng xác nhận 27/12/2026: cùng 1 sản phẩm. **Đã ẩn và 301 cùng ngày** |
| `/products/hyundai-ex8-3-tan-tadano` | `/products/3-tan-hyundai-tadano-tm-ze304` | ✅ Người dùng xác nhận 27/12/2026: cùng 1 sản phẩm. **Đã ẩn và 301 cùng ngày** |

### Tạo mới, chỉ khi đủ dữ liệu

| Ưu tiên | URL | Từ chính | Lý do |
| --- | --- | --- | --- |
| 1 | `/collections/mam-quay-toa-may-xuc` | mâm quay toa máy xúc | 8 sản phẩm chưa có danh mục riêng, 5 trang đang tranh nhau |
| 2 | `/blogs/news/cau-palfinger-pk32080-12-tan` | cẩu Palfinger PK32080 | Nhiều sản phẩm Palfinger 12 tấn chưa có Hub |
| 2 | `/blogs/news/cau-unic-ur-v344-v345-v375-3-tan` | cẩu Unic UR-V344 UR-V345 UR-V375 | Nhóm sản phẩm Unic chưa có Hub |

**Không tạo:** `/collections/phu-kien-xe-tai-gan-cau` (đã có `phu-tung-phu-kien`), `/blogs/news/bang-gia-xe-tai-gan-cau`, `/collections/xe-tai-gan-cau-tadano`.

---

## 7. Trạng thái đồng bộ repo (27/12/2026)

Đã sửa: 8 bài "CẦN TẠO" thật ra đã live; D2, D4, D5, D6, D7 trong sitemap xe tải gắn cẩu; "cẩu Tadano cũ" và URL giá cẩu cũ ở 6.6; vai "của nước nào" ở 6.2 và 6.5; vai "xe cứu hỏa", dung tích QCVN 10 và mức phạt ở sitemap xe cứu hoả; bộ nạp và AGENTS.

**Còn chờ người dùng chốt:**

| Việc | Vì sao chưa sửa |
| --- | --- |
| Mốc áp dụng Mẫu PC24 | Nguồn ghi khác nhau (15/9/2026 và 01/3/2027) |
| Thông số xe nâng người 28m XCMG | Mã "GKS28" và "XGS5040JGKJ6" cho thông số khác nhau ở các nguồn ngoài; cần catalogue hoặc ảnh tem xe |

**Công cụ (thử thật 27/12/2026):** API Haravan không đổi được Title/Meta SEO; đổi tên sản phẩm chỉ đổi H1, không đổi Title SEO. 301 và ẩn trang làm được bằng `url_merge`.

**Đã chốt 27/12/2026:** sản phẩm tư vấn hiện "Liên hệ" (ô Price để `0`); hai cặp ở mục 6 là cùng 1 sản phẩm.

---

## 8. Thứ tự triển khai

| Đợt | Việc | Điều kiện sang đợt sau |
| --- | --- | --- |
| 0 | Gộp bản repo này vào `main`, chốt các việc ở mục 7. Lưu số GSC làm mốc | Bộ nạp đã trỏ tới CSV |
| 1 | Các URL ưu tiên 1, trừ dòng cần 301 hoặc cần xác nhận. Làm 10 URL đầu, người duyệt rồi mới làm tiếp | 10 URL đầu không lỗi |
| 2 | Link: Hub ↔ Product, Product ↔ Collection theo cột `link_len` | Hết link sai, link 404 |
| 3 | Các URL ưu tiên 2, mỗi ngày tối đa 20 URL, làm trọn từng cụm | |
| 4 | Các dòng 301 và tạo mới ở mục 6 | Có người duyệt |
| 5 | Ưu tiên 3: chỉ sửa khi có lỗi thật | |

**Không đổi Title quá 1 lần trong 28 ngày cho cùng một URL.** Đổi liên tục thì không biết thay đổi nào có tác dụng.

### Đo sau 28 ngày
- Số truy vấn có từ 2 URL trở lên cùng nhận hiển thị: mốc hiện tại **63** (28 ngày, mỗi URL ≥ 3 hiển thị).
- Số sản phẩm có hiển thị: mốc **342/383**.
- Click toàn web 90 ngày: mốc **4.044**, hiển thị **186.195**.

---

## 9. Câu lệnh mẫu để giao cho AI

```
Đọc LUAT_AN_TOAN_DU_LIEU.md, PHAN_VAI_TU_KHOA_VIETNHATCORP.md, mrtu-v6.0-core.md và Haravan.md.
Lấy 10 dòng đầu trong phan-vai-url.csv có uu_tien = 1 và cum = xtgc,
bỏ qua dòng có vai là Gộp, Nghi trùng, Rà soát, Hệ thống.
Với mỗi URL:
1. Đọc nội dung đang live, sao lưu trước.
2. Sửa theo đúng vai, tu_khoa_chinh, bien_the, cam_nham, link_len.
3. trang_manh = CÓ thì chỉ sửa nhẹ theo viec_can_lam.
4. Không thêm thông số, giá, dự án không có trong bài cũ hoặc catalogue.
5. Không đổi slug, không 301, không xoá.
6. Chạy kiem_tra.py noi-dung, hết CHẶN mới trình.
Trình bảng: URL | Title cũ | Title mới | đã sửa gì | link đã thêm.
Dừng chờ tôi duyệt trước khi ghi lên web.
```

---

## 10. Giới hạn của bản này

- GSC ẩn các truy vấn hiếm, nên số tranh chấp thật có thể cao hơn.
- Chưa có lượng tìm kiếm hằng tháng (Keyword Planner), chưa phân tích đối thủ.
- Vai và từ khoá được gán theo tên trang, slug và số liệu GSC. Chưa đọc hết thân bài của 594 URL; AI sửa bài phải đọc bản live trước khi sửa.
- `title_hien_tai` và `title_de_xuat` là **tên hiển thị (H1)** trên Haravan. Title SEO và Meta nằm ở ô riêng trong admin, công cụ API hiện dùng chưa sửa được, phải dán tay.
- Slug lệch nội dung (ví dụ `cau-soosan-cua-nuoc-nao-co-tot-khong`) được giữ nguyên để không mất hạng.

## Nhật ký
- 27/12/2026, v1.0. Lập từ danh sách URL live qua API Haravan, GSC 25/9 đến 24/12/2026 và repo Vietnhatnewrule bản 23/12/2026.
