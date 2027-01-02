# NHẬT KÝ LÀM VIỆC vietnhatcorp.net
Mới nhất ở trên cùng. Mỗi lần xong một lệnh thì thêm một mục: giờ, chủ web yêu cầu gì, đã làm gì, kết quả kiểm tra, việc dở dang, việc chờ chủ web.

## 02/01/2027 16:40 — Nâng cấp toàn bộ ảnh 4:3 ~160KB (bỏ chữ TQ/watermark) cho 28/28 sản phẩm danh mục Xe Thu Gom Rác Điện (Antigravity)
- **Yêu cầu:** Thay thế ảnh yếu/cắt nền nhỏ/dính chữ Trung Quốc và bổ sung thêm ảnh thực tế đẹp (tham khảo `mingma.vn` và các hãng cùng mẫu `xwqchina`, `electricgarbagetruck`, `sdluhuan`, `by-enviro`, `marshell`), xóa sạch chữ Trung Quốc, chuẩn hóa `4:3` (`1200×900`, ~`160 KB`, không viền mờ) cho toàn bộ 28 sản phẩm trong `/collections/xe-thu-gom-rac-dien`.
- **Đã triển khai (đã sao lưu bản gốc tại `C:\Users\ADMIN\HaravanBackup\2027-01-02_collection_xe-thu-gom-rac-dien_28_products.json`):**
  - **Xử lý sạch & xuất chuẩn `126` ảnh `1200×900` JPG progressive (trung bình `159.6 KB`, 0 viền mờ, 0 chữ Trung Quốc, 0 logo/watermark ngoài):** Xử lý dứt điểm các bài trước đây lộ chữ Trung Quốc lớn (`xe-phun-rua-cao-ap-day-tay-va-m1`, `xe-thu-gom-rac-dien-2-tan-lithium-2-khoi`, `xe-thu-gom-rac-chay-dien-500kg`, `xe-tai-dien-ben-tu-do-3-banh-900kg`) và bổ sung ảnh thực tế đa góc nhìn cho các bài trước đây chỉ có 1–2 ảnh nhỏ (`xe-dien-3-banh-cho-3-thung-660l` 1→4 ảnh, `xe-quet-duong-mini-yx-14c-14a-1360a` 2→5 ảnh, `xe-quet-duong-cong-nghiep-2m2-2m5` 2→5 ảnh, `xe-thu-gom-rac-thong-minh-3-7-khoi` 2→4 ảnh, `xe-rua-ap-luc-cao-dien-m2-m3` 2→4 ảnh, `xe-dien-bon-banh-phun-rua-cao-ap` 2→4 ảnh, `xe-dien-3-banh-thu-gom-rac-400l` 2→4 ảnh, `xe-thu-gom-rac-chay-dien-thung-inox` 2→5 ảnh...).
  - **Duyệt trực quan 100% ảnh trước khi đăng** qua contact sheet `out_qa_1_14.jpg`, `out_qa_15_28.jpg` và `micro_6_qa.jpg`.
  - **Xuất bản không gián đoạn trên Haravan (`28/28` SP):** Tải mới `126` ảnh → cập nhật đồng bộ `body_html` (đổi khung Hero `aspect-ratio:4/3` chống cắt đầu/đáy, bổ sung khối ảnh Flexbox 2 cột cân đối cho bài thiếu ảnh, giữ nguyên 100% nội dung/thông số/link, `28/28` đạt `kiem_tra.py van-phong`) → gỡ sạch `86` ảnh cũ thừa/dính chữ TQ khỏi Gallery.
- **Kiểm tra live, GSC & đồng bộ:** Live `28/28` URL sản phẩm + `/collections/xe-thu-gom-rac-dien` đều `HTTP 200`, `broken=0`, `dup=0`, Mobile `390px` `maxOverflow=0`, đã duyệt trực quan ảnh chụp Desktop/Mobile và lưới danh mục; đã gửi lại `sitemap.xml` GSC (`ok: true`, `635` URL), chạy `kiem_tra.py repo: ĐẠT` và đồng bộ GitHub (`ban-ngay-21`) + Google Drive.

## 02/01/2027 16:12 — Đồng bộ giá 1,65 tỷ & tải 7.200 kg của Chenglong M3 HLC-5014 trên 3 trang sản phẩm anh em (Antigravity)
- **Yêu cầu:** Đồng bộ 3 trang sản phẩm còn trích so sánh theo giá/tải cũ của Chenglong M3 (`1,6 tỷ / 7.500 kg / 9,87 m / 213 triệu/tấn`).
- **Đã triển khai (đã sao lưu bản gốc tại `C:\Users\ADMIN\HaravanBackup`, giữ nguyên Title/Slug/ảnh/link):**
  - `/products/dongfeng-b180-gan-cau-hlc-5014-5-tan` (`id=1035340146`): đổi so sánh sang `"Chênh có 50 triệu"` / `"Rẻ hơn M3 50 triệu"`, tải nhỉnh `"6 tạ"`, thẻ M3 `"Từ 1,65 tỷ, chở 7.200 kg"`.
  - `/products/xe-tai-jac-9-tan-gan-cau-hyundai-5-tan-hlc5014` (`id=1071150279`): cập nhật thanh so sánh giá/tải (`1,65 tỷ · 7.200 kg`, `~229 triệu/tấn` vs JAC `221 triệu/tấn`), chiều dài xe (`9,745 m`), tỉ lệ thanh phần trăm và thẻ liên kết M3.
  - `/products/xe-tai-jac-n900-gan-cau-soosan-scs334` (`id=1076235571`): cập nhật biểu đồ chi phí/tấn của M3 thành `229 triệu mỗi tấn` (`1,65 tỷ, 7.200 kg`, `width:94.6%`) và mốc cập nhật `02/01/2027`.
- **Kiểm tra live & GSC:** `kiem_tra.py van-phong: ĐẠT` cả 3/3; `kiem_tra.py noi-dung`: 0 mất ảnh/link/độ dài; cả 3 URL live `HTTP 200`, `missing=[]`, `stale=[]`; gửi lại `sitemap.xml` GSC và đồng bộ GitHub + Google Drive.

## 02/01/2027 15:43 — Cập nhật thông số đăng kiểm mới & giá 1,65 tỷ cho Chenglong M3 gắn cẩu Everdigm HLC-5014 5 tấn (Antigravity)
- **Yêu cầu:** Cập nhật `/products/chenglong-m3-gan-cau-hlc-5014-5-tan` theo Giấy chứng nhận kiểu loại mới số `12350/NVICC09-01/26-00` (cấp `25/09/2026`, hiệu lực đến `25/09/2029`, đạt `QCVN 09:2024/BGTVT`, TT `55/2024/TT-BGTVT`) và đổi giá mới thành **`1,650 tỷ`** (`1.650.000.000 đ`).
- **Đã triển khai (sao lưu bản gốc trước khi sửa tại `C:\Users\ADMIN\HaravanBackup`):**
  - **Cập nhật trang sản phẩm (`product_id=1050052913`, `variant_id=1112349163`, giữ nguyên Slug & Title gốc theo `phan-vai-url.csv`):**
    - Mã kiểu loại & tên biến thể: `LZ1161M3ABT/NPU-GC1` → **`LZ1161M3ABT/VHC-TLGC26-HD5T + HLC-5014`** (đổi trực tiếp trong Haravan Admin PUT `200`, `SKU: CLM3-HLC5014`, `inventory_management: null`).
    - Giá bán: `1.600.000.000 đ` (`1,6 tỷ`) → **`1.650.000.000 đ` (`1,65 tỷ`)**.
    - Thông số GCN mới: tự trọng `8.305` → **`8.605 kg (4.790 / 3.815)`**; tải chở hàng `7.500` → **`7.200 kg`** (vẫn xếp đủ 6 pallet × 1,2 tấn); phân bổ toàn bộ `16.000 kg` (`6.140 / 9.860` → **`6.210 / 9.790`**); kích thước bao `9.870 × 2.500 × 3.630` → **`9.745 × 2.500 × 3.600 mm`**; lòng thùng `6.700 × 2.350 × 600` → **`6.500 × 2.360 × 650 mm`**; bổ sung phanh đỗ khí nén kết hợp lò xo tích năng trục 2; cập nhật đồng bộ toàn bộ phép tính suy dẫn (`144 bao` xi măng, dư `50 cm` thép 6 m, tầm cuối thùng `6,8–7,3 m`, nhẹ hơn B180 `600 kg`, quá tải `1,2 tấn` khi xếp 7 pallet, vốn trả trước 20–30% `330–495 triệu`, chênh `50 triệu` so với Dongfeng B180).
    - SEO Admin (`update-seo-any.mjs`, `st=200`): giữ nguyên Title `Xe tải Chenglong M3 gắn cẩu Hyundai Everdigm HLC-5014 5 tấn`, cập nhật Meta Description mới (`152` ký tự: `chở 7.200 kg, thùng 6,5 m, nâng 5 tấn, giá từ 1,65 tỷ`).
    - `kiem_tra.py van-phong`: **ĐẠT**; `kiem_tra.py noi-dung`: 0 mất ảnh/link/độ dài, chỉ thay đúng 15 số cũ của GCN/giá cũ.
  - **Đồng bộ bài Hub model (`/blogs/news/cau-hyundai-everdigm-5-tan-hlc-5014`, `article_id=1003081877`, `author: "Cao Hà"`, `tags: ""`):** Cập nhật bảng đối chiếu 5 xe nền & thẻ liên kết cho Chenglong M3 thành `7.200 kg`, lòng thùng `6,50 m`, giá `1,65 tỷ` (`~229 triệu/tấn hàng`); `kiem_tra.py van-phong`: **ĐẠT**. (Hai bảng giá `/blogs/news/bang-gia-xe-tai-gan-cau-hyundai-everdigm` và `/blogs/news/bang-gia-xe-cau-5-tan` đã sẵn mức `1,65 tỷ`).
- **Kiểm tra live & GSC:** Live Product & Hub đều `HTTP 200`, `<title>`/`<meta>` khớp chuẩn, `0` chuỗi cũ sót lại, `3/3` ảnh thân bài nạp nét (`0` lỗi, `0` lặp), `11/11` link nội bộ `HTTP 200`, mobile `390px` `overflow = 0`, duyệt trực quan 5 ảnh chụp Desktop/Mobile; đã gửi lại `sitemap.xml` GSC (`ok: true`, `635` URL).
- **Ghi nhận cần đồng bộ tiếp (nếu chủ web duyệt):** 3 trang sản phẩm anh em còn trích so sánh theo giá/tải cũ của Chenglong M3 (`1,6 tỷ / 7.500 kg / 9,87 m / 213 triệu/tấn`): `/products/dongfeng-b180-gan-cau-hlc-5014-5-tan`, `/products/xe-tai-jac-9-tan-gan-cau-hyundai-5-tan-hlc5014` và `/products/xe-tai-jac-n900-gan-cau-soosan-scs334` (đã ghi vào `cho-xu-ly.md`).

## 02/01/2027 15:28 — Tạo mới & xuất bản sản phẩm Xe Quét Đường 5 Khối Isuzu Fulongma FLM5070TSLQL6 (Antigravity)
- **Yêu cầu:** Lấy bài xe quét đường 5 khối Fulongma từ `thegioixechuyendung.vn/xe-quet-duong-5-khoi-fulongma/` kết hợp Giấy chứng nhận Đăng kiểm `25KOT/420768` (29/12/2025), chuẩn hóa và xuất bản lên `vietnhatcorp.net` theo Plugin v2.0.0 (thông số lấy theo phiếu đăng kiểm, ảnh tách Gallery + Haravan Files, giá để `0`).
- **Đã triển khai:**
  - **Xử lý ảnh sạch 100% (8/8 ảnh `1200×900` JPG `180–198 KB`, 0 blur padding, 0 trùng lặp):** 4 ảnh thực tế nhà máy có logo Minh Hải Auto (`xe-quet-duong-5-khoi-fulongma-flm5070tslql6-1..4.jpg`, xử lý khung 4:3 sạch nền sàn bê tông) làm Gallery sản phẩm; 4 ảnh chi tiết chính hãng Fulongma (`cabin-isuzu-4kh1`, `goc-truoc-trai-7300kg`, `mieng-hut-chan-khong-sau`, `goc-sau-thung-inox`) upload riêng lên Haravan Files (`/settings/files`) minh họa thân bài.
  - **Tạo mới & xuất bản sản phẩm (`id=1079082488`, LIVE `HTTP 200`):** `/products/xe-quet-duong-5-khoi-isuzu-fulongma-flm5070tslql6`, `price: 0` (hiển thị Liên hệ), `inventory_management: null`, biến thể `Isuzu 4KH1CN6LB · Fulongma FLM5070TSLQL6` (`SKU: FLM5070TSLQL6-ISUZU-5M3`), Thương hiệu `Fulongma`, Chủng loại `Xe môi trường`, gắn đủ 2 Collection (`/collections/xe-mt`, `/collections/isuzu`).
  - **Nội dung & đối chiếu pháp lý (`kiem_tra.py van-phong: ĐẠT`):** Sạch 100% thông tin nguồn (`VNEU`, `thegioixechuyendung`, `0912 39 8586`) và bảo mật tuyệt đối số khung/số máy/tờ khai hải quan trên GCN; toàn bộ thông số cốt lõi lấy chính thức từ GCN `25KOT/420768` (tự trọng `4.870 kg`, tải chở `2.300 kg`, tổng tải `7.300 kg` lái được bằng C1, kích thước `5.845 × 1.990 × 2.370 mm`, trục `3.360 mm`, máy `4KH1CN6LB` `2.999 cm³` `88 kW`, lốp `7.00R16`, 02 chỗ ngồi, đạt TT `54/2024/TT-BGTVT`); tách riêng mục tham khảo hệ quét hút theo `fulongmagroup.com`.
  - **SEO Admin & Hub-Spoke:** Ghi trực tiếp SEO Title (`Xe Quét Đường 5 Khối Isuzu Fulongma FLM5070TSLQL6: Thông Số`, 59 ký tự) & Meta Description (156 ký tự kèm `0918 666 480`) trong Haravan Admin (`update-seo-any.mjs`). Cập nhật liên kết ngược 2 chiều trên cả 3 Hub (sao lưu tại `C:\Users\ADMIN\HaravanBackup` & `kiem_tra.py noi-dung: ĐẠT` cả 3): `/collections/xe-mt` (kèm sửa lỗi thừa `› ›` breadcrumb), `/collections/isuzu` và `/products/may-quet-duong-mini-fulongma-flmsd22c` (thành lưới 10 thẻ cân đối 5×2).
- **Kiểm tra live & GSC:** Live `HTTP 200`, `<title>`/`<meta>` khớp chuẩn, 8/8 ảnh thân bài `1200×900` (`broken=0`, `0` lặp), 9/9 link nội bộ `HTTP 200`, 3/3 Hub nhận link ngược, mobile `390px` `overflow=0`, duyệt trực quan 7 ảnh chụp desktop/mobile; đã gửi lại `sitemap.xml` GSC (`ok: true`, `635` URL).
- **Chờ bổ sung sau (nếu cần):** Giá công khai (nếu muốn hiện), dự án bàn giao thực tế (tên/SL/năm) và video vận hành thực địa.


## 02/01/2027 14:35 — Tạo mới & xuất bản sản phẩm UD Quester CGE 350 (8×4) gắn cẩu Dongyang SS2725LB 12 tấn (Antigravity)
- **Yêu cầu:** Lấy bài xe tải gắn cẩu UD Trucks Quester CGE 350 (8×4) lắp cẩu Dongyang SS2725LB 12 tấn 5 khúc từ nguồn `ototruongphat.com.vn` + 6 ảnh local `UD SS2725LB`, chuẩn hóa cho `vietnhatcorp.net` sau khi chủ web duyệt phương án.
- **Đã triển khai:**
  - **Xử lý ảnh sạch 100%:** Xóa sạch dấu ngôi sao Gemini trên cả 6 ảnh local (`1200×900` JPG `174–190 KB`, `ud-quester-8x4-cau-dongyang-ss2725lb-1..6.jpg` làm gallery chính); tải & chuẩn hóa 4 ảnh chi tiết hãng (`khung-gam-8x4`, `dong-co-gh8e-350-euro5`, `noi-that-cabin`, `vo-lang-dong-ho`, `1200×900`) lên Haravan Files để minh họa trong thân bài (không đưa vào gallery chính).
  - **Tạo mới & xuất bản sản phẩm (`id=1079080629`, LIVE `HTTP 200`):** `/products/ud-quester-8x4-cau-dongyang-ss2725lb-12-tan`, `price: 0` (hiển thị Liên hệ), `inventory_management: null`, biến thể `UD Quester CGE 350 8×4 + SS2725LB (12 tấn, 5 khúc)` (`SKU: UD-8X4-SS2725LB-12T`), gắn đủ 3 Collection (`xe-tai-gan-cau`, `dongyang`, `xe-tai-gan-cau-10-13-tan`).
  - **Nội dung & chuẩn hóa kỹ thuật (`kiem_tra.py van-phong: ĐẠT`):** Sạch 100% thương hiệu nguồn (`Trường Phát`, `Mr. Khanh`, `0909`, mã kiểu loại cơ sở đóng thùng); chốt bộ tải `10.700 kg` / tổng tải `30.000 kg` / lòng thùng `8.250 × 2.350 × 625 mm` tham khảo; không ghi *"nhập khẩu Nhật Bản"*; đồng bộ thông số cẩu `SS2725LB` theo VIPEC–DY (`12.000 kg @ 2 m`, `29 tấn·m`, `20,2 m`, chân `6,2 / 5,36 m`) kèm đối chiếu song song tài liệu hãng (`10.000 kg @ 3 m`, `1.700 kg @ 12,8 m`); 7/7 ảnh thân bài độc lập `1200×900`, `0` lặp.
  - **SEO Admin & Hub-Spoke:** Ghi trực tiếp SEO Title (`Xe tải UD Quester 8×4 gắn cẩu Dongyang SS2725LB 12 tấn`) & Meta Description (`157` ký tự) trong Haravan Admin (`update-seo-any.mjs`). Cập nhật liên kết ngược trên cả 4 Hub Dongyang (`kiem_tra.py noi-dung: ĐẠT` cả 4): `/collections/dongyang`, `/collections/xe-tai-gan-cau-10-13-tan`, `/pages/cau-dongyang` (bổ sung thẻ thứ 8 cân đều 4×2) và `/blogs/news/cau-dongyang-ss2725lb-12-tan` (`author: "Cao Hà"`, `tags: ""`).
- **Kiểm tra live & GSC:** Live `HTTP 200`, `<title>`/`<meta>` khớp chuẩn, `7/7` ảnh thân bài `1200×900` (`broken=0`), `14/14` link nội bộ `HTTP 200`, mobile `390px` `overflow=0`, duyệt trực quan 6 ảnh chụp desktop/mobile/Pillar; đã gửi lại `sitemap.xml` GSC (`ok: true`, `635` URL).
- **Chờ chủ web bổ sung khi có xe giao:** Giấy chứng nhận đăng kiểm thực tế (tự trọng, tải chính thức, lòng thùng) và giá công khai nếu muốn hiển thị.

## 02/01/2027 09:38 — Rà live 43 dòng `title-seo-can-dan.csv`, cập nhật 14 Title SEO lỗi/cũ & đóng dứt điểm backlog Title (Antigravity)
- **Yêu cầu:** Rà live toàn bộ 43 dòng còn `title_nen_dan` trong `title-seo-can-dan.csv` và xử lý dứt điểm (AI tự dán trong Haravan Admin, chủ web không cần dán tay).
- **Đã phân loại & xử lý (không đụng 2 trang mạnh `XGC50`, `Kobelco 7080` và 27 trang có Title đang tốt):**
  - **Cập nhật trực tiếp 14/14 Title SEO qua Playwright (`update-seo-any.mjs`, `failed=[]`):** 3 trang cắt cụt (`STARKE LH65–LH145`, `STARKE PH350X/PH800X/PH1200Z`, `Nippon Sharyo DH608-120M`), 1 trang sai đơn vị (`LiuGong LTC1000L5` `"đối trọng 31,5m"`), 3 trang chính tả `"Cẩu gấp"` + đồng bộ 4 mẫu Sunhunk siêu trọng (`K2680`, `H3480`, `H7280`, `H8280`), 3 trang còn năm cũ `2025/2026` (`Isuzu FVR 13 Khối`, `Sany STC550T`, `XCMG XGC45`, cộng `Chenglong M3` `"2026"` = 4!), 2 trang lặp từ / thiếu mã (`JAC N750 Plus E5`, `Dongfeng KL340 HLC-12015`).
  - **Kiểm tra live:** **`14/14` `<title>` khớp chính xác 100%**.
  - **Đóng backlog:** Làm sạch toàn bộ 43 dòng `title_nen_dan` trong `title-seo-can-dan.csv` (`remaining_non_empty = 0`).

## 31/12/2026 17:13 — Trả lại khoảng cách dòng gốc của menu dọc trang sản phẩm & Blog (`changeSet: 175`, Antigravity)
- **Yêu cầu:** Menu dọc sau khi thêm CSS `flex`/`line-height` bị xít nhau quá — trả về y nguyên độ thoáng cũ, chỉ giữ rút gọn 7 tên danh mục dài để khỏi chờm ra.
- **Đã sửa (`templates/product.liquid` & `snippets/blog-sidebar.liquid`):** Gỡ toàn bộ inline style `flex`/`line-height` và thẻ `<span>` thừa; khôi phục đúng markup gốc (`rowHeight = 38px`), chỉ giữ lại `case collection.handle` rút gọn 7 nhãn dài (`title` tooltip vẫn giữ nguyên tên đầy đủ, SEO `<title>`/H1 các Collection không đổi).
- **Kiểm tra live:** `50/50` mục trang sản phẩm `badCount = 0`, `50/50` mục trang Blog `badCount = 0`, duyệt trực quan `restored_product_sidebar.png` & `restored_blog_sidebar.png` thoáng đúng chuẩn gốc.

## 31/12/2026 16:36 — Hoàn tất Giai đoạn 4/C: Pillar `/pages/cau-sunhunk` & 4 Blog giãn cách 7 ngày/bài (Antigravity)
- **Yêu cầu:** Làm nốt giai đoạn 4 (Pillar `/pages/cau-sunhunk` + Giai đoạn C 4 Blog có ảnh `4:3`, giãn cách đăng 7 ngày/bài).
- **Đã triển khai & tối ưu SEO Title/Meta trực tiếp trong Haravan Admin (`0` dấu vết `Trường Thịnh`, `author: "Cao Hà"`, `tags: ""` rỗng, `0` ảnh trùng lặp):**
  - **Pillar `/pages/cau-sunhunk` (`id=1004562263`, LIVE `HTTP 200`):** 1.469 từ, 14 ảnh CDN duy nhất (`bad=0`), cách đọc mã S/K/H, bảng thông số gốc K268–K1080, FAQ, **khối thẻ `H4.17` đủ 12 mẫu Sunhunk chia 3 nhóm** (`metaLen: 144`).
  - **Blog 1 (`id=1003303241`, LIVE `HTTP 200` — đăng ngay `31/12/2026`):** `/blogs/news/dau-keo-gan-cau-khac-gi-xe-tai-gan-cau` (1.075 từ, 3 ảnh + bìa, `metaLen: 136`).
  - **Blog 2 (`id=1003303242`, ẨN/NHÁP `HTTP 404` — hẹn `07/01/2027 09:00`):** `/blogs/news/cau-sunhunk-co-tot-khong` (859 từ, 3 ảnh + bìa, `metaLen: 149`).
  - **Blog 3 (`id=1003303243`, ẨN/NHÁP `HTTP 404` — hẹn `14/01/2027 09:00`):** `/blogs/news/cau-gap-sunhunk-k268-11-tan` (749 từ, 4 ảnh + bìa, `metaLen: 139`).
  - **Blog 4 (`id=1003303244`, ẨN/NHÁP `HTTP 404` — hẹn `21/01/2027 09:00`):** `/blogs/news/lich-su-va-cong-nghe-cau-gap-khuc` (783 từ, 3 ảnh + bìa, `metaLen: 152`).
- **Lưu ý vận hành:** API công khai của Haravan bỏ qua `published: false` khi tạo bài mới — đã chủ động chuyển lại cả 3 bài #2–#4 về `isVisible: false` (`HTTP 404`) kèm `publishedDate` +7/+14/+21 ngày qua API nội bộ. Tới mỗi mốc ngày, anh chỉ cần bật **Hiển thị** trong Haravan Admin là bài lên đúng lịch.
- **Kiểm tra & đồng bộ:** Duyệt trực quan ảnh chụp `/pages/cau-sunhunk` & Blog 1 (phát hiện và sửa thêm cùng lỗi tràn chữ trên menu dọc cột phải trang Blog tại `snippets/blog-sidebar.liquid`, `changeSet: 174`); `kiem_tra.py repo: ĐẠT` (`644 URL, 637 từ khoá chính`); đã gửi lại `sitemap.xml` GSC và đồng bộ GitHub + Google Drive.

## 31/12/2026 16:20 — Rút gọn 7 nhãn dài & chống tràn menu dọc trang sản phẩm (`templates/product.liquid`, Antigravity)
- **Yêu cầu:** Menu dọc bị vài chữ dài chờm ra ngoài khung đen — rút gọn các nhãn đó.
- **Đã sửa (`templates/product.liquid`, theme `1001128209`, `changeSet: 173`):** Giữ nguyên 100% H1 và SEO `<title>` của các Collection; dùng `case collection.handle` rút gọn 7 nhãn hiển thị trên sidebar (`Búa Đóng Cọc STARKE`, `Búa Đóng Cọc Diesel`, `Búa Thủy Lực STARKE`, `Xe Chữa Cháy Cứu Hỏa`, `Phụ Tùng & Thủy Lực`, `Cẩu Hyundai Everdigm`, `Xe Nâng Đầu Chở Máy`) và thêm flex + `text-overflow:ellipsis` để không bao giờ tràn khung sang ảnh sản phẩm.
- **Kiểm tra live:** `50/50` mục đạt `overflow = 0`, duyệt trực quan `after_product_sidebar_fixed.png` sạch đẹp, số lượng căn thẳng bên phải.

## 31/12/2026 16:08 — Tạo `/collections/sunhunk` (12 SP) & đưa `Cẩu Sunhunk` lên Mega Menu, Mobile Drawer, Sidebar trang chủ (Antigravity)
- **Yêu cầu:** Cập nhật `Sunhunk` lên Menu website `vietnhatcorp.net`.
- **Đã làm:**
  - **Tạo mới danh mục hãng `/collections/sunhunk` (`id=1004924542`, 393 từ):** Không tranh từ khóa `"cẩu gập siêu trọng"` với `/collections/cau-gap-sieu-trong` (`pos 4,6`); gắn đủ **12/12 sản phẩm Sunhunk** (6 SP cũ + 6 SP mới Giai đoạn B); cập nhật trực tiếp SEO Title & Meta Description trong Haravan Admin (`Title: Cẩu Sunhunk & Xe Tải Gắn Cẩu Sunhunk Chính Hãng`, `Meta: 147 ký tự kèm 0918 666 480`).
  - **Cập nhật Menu `xe-cau-chuyen-dung` (`id=10001808989`, `CẨU CHUYÊN DÙNG & CẨU GẬP` — dùng chung Mega Menu Desktop & Mobile Drawer):** Chèn mục **`Cẩu Sunhunk` → `/collections/sunhunk`** vào vị trí **#7** (ngay sau *Cẩu gập Sany Palfinger* và trước *Cẩu gập siêu trọng Sunhunk*; tổng `13 → 14` mục).
  - **Cập nhật Sidebar danh mục trang chủ (`snippets/section-collections.liquid`, theme `1001128209`):** Thêm **`sunhunk|Cẩu Sunhunk,`** ngay sau *Cẩu Gập Palfinger* (`26 → 27` mục, hiển thị tự động `Cẩu Sunhunk (12)`).
- **Kiểm tra live:** `/collections/sunhunk` `HTTP 200`, đúng `<title>`/`<meta>`, hiển thị đủ 12/12 SP; `5/5` danh mục liên quan `HTTP 200`; chụp ảnh nghiệm thu trực quan Mega Menu Desktop & Sidebar trang chủ; đã gửi lại `sitemap.xml` GSC và cập nhật `phan-vai-url.csv` & `da-lam.csv`.
- **Việc tiếp theo khi làm tiếp:** Tạo Pillar `/pages/cau-sunhunk` (khối thẻ SP `H4.17`) và triển khai Giai đoạn C (4 Blog ngắn có ảnh 4:3, giãn cách đăng 7 ngày/bài).

## 31/12/2026 15:08 — Phục hồi & xóa sạch chữ `Trường Thịnh` trên 8 ảnh gốc đẹp cho 6 SP Giai đoạn B (Antigravity)
- **Yêu cầu:** Tận dụng lại các ảnh gốc đẹp bị bỏ sót do dính biển hiệu `Trường Thịnh` — xóa sạch chữ thay vì loại bỏ ảnh.
- **Đã xử lý & xuất chuẩn `1200×900` (4:3, 191–217 KB):**
  - **AI editing (Nano Banana):** `HOWO T7H PK18500-C` `#16` (xóa `TMM TRUONG THINH MOTORS` trên vách tôn sóng) & `SHACMAN X3000 K828` `#02` (vươn cần trời xanh, giữ nguyên `RITAVÕ`/`SHACMAN`/`WEICHAI`).
  - **Tái tạo tôn sóng / xóa cục bộ OpenCV+NumPy (giữ nguyên 100% điểm ảnh xe & số kỹ thuật):** `Hyundai HD1000 SPK12000-C` (`#02` trước trái & `#09` trước phải — xóa `TMM`/`TRUONG THINH MOTORS` cả sau cần đỏ `SPK 12000`), `HOWO T7H` `#02` (xóa biển hiệu + dòng chữ kính chắn gió, giữ biển vàng `PALFINGER`), `FAW JH6 K268` `#06`, `SHACMAN X3000 K328` `#02` (xóa cả biển nền & chữ trên thành thùng nhôm), và bản vẽ `SHACMAN 8x4 K628` `#07` (xóa băng rôn góc phải dưới bằng nền trắng tuyệt đối, giữ 100% thông số).
- **Đã cập nhật live 6 SP (xóa ảnh cũ yếu/trùng):**
  - `1078986490` Hyundai HD1000 (6 ảnh — 2 góc trước trái/phải mới làm #1/#2, bỏ góc trước cũ)
  - `1078986482` SHACMAN X3000 K828 (6 ảnh — ảnh vươn cần trời xanh làm #1)
  - `1078986483` HOWO T7H PK18500-C (5 ảnh — ảnh vươn cần + chính diện mới làm #1/#2, xóa 2 ảnh ghép studio trùng)
  - `1078986476` FAW JH6 K268 (6 ảnh — ảnh ngoài trời làm #1)
  - `1078986479` SHACMAN X3000 K328 nâng đầu (5 ảnh — ảnh trước sắc nét làm #1)
  - `1078986480` SHACMAN 8x4 K628 (4 ảnh — bổ sung bản vẽ thiết kế tổng thể vào gallery & thân bài)
- **Kiểm tra live:** `47/47` ảnh gallery HTTP 200 (`6,91 MB`, 0 lỗi) · `28/28` ảnh inline HTTP 200 (0 trùng lặp) · duyệt trực quan `AFTER_PHASE2_9_HEROES_V2.jpg` đạt sạch 100%.

## 31/12/2026 14:32 — Xuất bản Giai đoạn B: 9 SP mới cụm Sunhunk / Palfinger / Sany Palfinger (Antigravity)
- **Yêu cầu:** Lên các bài theo Giai đoạn 2 (`Giai đoạn B` trong `SKILL_Sunhunk_Dau_Keo_Gan_Cau.md`).
- **Đã xuất bản 9/9 Product mới (giá `0` = Liên hệ, `inventory_management: null`, sạch 100% thương hiệu `Trường Thịnh`, giữ nguyên `SHACMAN`/`RITAVÕ`, `42` ảnh `1200×900` = `6,66 MB`, `3` ảnh inline độc lập/bài):**
  1. `1078986474` — `/products/dau-keo-howo-sitrak-440hp-gan-cau-sunhunk-k268` (5 ảnh, 2.075 từ)
  2. `1078986476` — `/products/dau-keo-faw-jh6-430hp-gan-cau-sunhunk-k268` (5 ảnh, 1.880 từ)
  3. `1078986477` — `/products/dau-keo-ud-8x4-350hp-gan-cau-sunhunk-k1080` (5 ảnh, 1.953 từ)
  4. `1078986479` — `/products/xe-nang-dau-shacman-x3000-8x4-gan-cau-sunhunk-k328` (4 ảnh, 1.905 từ)
  5. `1078986480` — `/products/xe-tai-shacman-8x4-400hp-gan-cau-sunhunk-k628` (3 ảnh, 1.814 từ)
  6. `1078986482` — `/products/xe-tai-shacman-x3000-8x4-400hp-gan-cau-sunhunk-k828-35-tan` (5 ảnh, 1.766 từ)
  7. `1078986483` — `/products/dau-keo-howo-t7h-440hp-gan-cau-palfinger-pk18500c` (5 ảnh, 1.662 từ — **đã đẩy ảnh vươn cần có ghế trên cao lên vị trí #1** để tách biệt hoàn toàn với #1 `HOWO SITRAK K268`)
  8. `1078986486` — `/products/dau-keo-howo-th7-460hp-gan-cau-sany-palfinger-spk42502d` (5 ảnh, 1.832 từ)
  9. `1078986490` — `/products/dau-keo-hyundai-hd1000-gan-cau-sany-palfinger-spk12000c` (5 ảnh, 1.676 từ)
- **Tối ưu & kiểm tra live:**
  - Cập nhật trực tiếp **9/9 ô Tiêu đề trang (SEO) & Mô tả trang (SEO)** trong Haravan Admin qua trình duyệt (`Title OK=9/9`, `Meta OK=9/9`, 144–148 ký tự kèm hotline `0918 666 480`).
  - `9/9` trang HTTP 200 · `42/42` ảnh gallery HTTP 200 · `27/27` ảnh inline độc lập (`0` trùng) · `28/28` link nội bộ HTTP 200 · `collects.json` khớp 100% cả 9/9 SP · `0` dấu vết `Trường Thịnh`.
  - Cập nhật `SKILL_Sunhunk_Dau_Keo_Gan_Cau.md`, `phan-vai-url.csv` (+9 dòng), `da-lam.csv` (+9 dòng), `kiem_tra.py repo: ĐẠT` (`638 URL, 631 từ khoá chính`).
  - Đã gửi lại `sitemap.xml` lên Google Search Console (`ok: true`, `31/12/2026 14:31`).
- **Việc dở dang tiếp theo (theo `SKILL_Sunhunk_Dau_Keo_Gan_Cau.md`):** Tạo `/pages/cau-sunhunk` & `/collections/sunhunk`, gắn 6 SP Sunhunk cũ + 6 SP Sunhunk mới vào `/collections/sunhunk`, cập nhật Menu/Sidebar, và viết Giai đoạn C (4 Blog ngắn có ảnh 4:3, `author: "Cao Hà"`, `tags: ""`, giãn cách đăng 7 ngày/bài).

## 31/12/2026 12:52 — Nâng cấp ảnh 4:3 & lọc lỗi cho 14 SP Sunhunk / Đầu kéo Palfinger & Sany Palfinger + đẩy Instruction lên GitHub (Antigravity)
- **Yêu cầu:** Nâng cấp chất lượng ảnh các bài viết sẵn có (chỉ loại thương hiệu `Trường Thịnh`, giữ `Shacman`/`Ritavõ`, chuẩn `4:3 1200×900`) và đưa Instruction tinh giản (`SKILL_Sunhunk_Dau_Keo_Gan_Cau.md`) lên GitHub để làm tiếp các phần sau.
- **Đã hoàn thành Giai đoạn A trên Haravan (giữ nguyên URL 14/14 SP, 0 ảnh `body_html` hỏng):**
  - **4 mẫu siêu trọng Sunhunk (`K2680`, `H3480`, `H7280`, `H8280`):** Gỡ sạch ảnh sai model (`H8280/H5280` trong `K2680`, 3 ảnh `H8280` trong `H7280`), ảnh AI trong `H3480` và ảnh lệch tỷ lệ; thay bằng **19 ảnh gốc chính hãng `hctm.com.cn` (4K–6K)** xử lý chuẩn `1200×900` (75–175 KB).
  - **`dau-keo-shacman-s6000-gan-cau-gap-sunhunk-k268`:** Nén 4 ảnh nặng (`#4/#6/#7/#8` → 172–184 KB), giữ nguyên logo `RITAVÕ`/`SHACMAN`, **đã gắn vào `/collections/dau-keo-gan-cau` & `/collections/cau-gap`** (hết mồ côi collection).
  - **Xử lý thương hiệu Trường Thịnh & lỗi model:** Gỡ 2 ảnh sai `PK18500` & dính chữ `TRUONG THINH` trên `dau-keo-howo-6x4-cau-gap-palfinger-pk32080c`; **xóa sạch chữ `M TRUONG THINH` trên kính chắn gió `#1`** của `dau-keo-gan-pk32080` (UD Quester).
  - **Tối ưu dung lượng:** Nén toàn bộ ảnh nặng ở `Daewoo CL4TF` (656/720 KB → 221/241 KB), `Isuzu Giga` (`#2/#3`), `FAW JH6` (684–1.076 KB → 198–229 KB), `UD Quester` (611–851 KB → 170–274 KB), `FAW J6P SPK18500` (**3,39 MB & 3,33 MB → 205 KB**, giảm ~6,9 MB/lượt tải).
  - **Đã thêm Instruction chuẩn vào repo:** `SKILL_Sunhunk_Dau_Keo_Gan_Cau.md` (chốt phạm vi tinh giản 1 Pillar + 1 Collection + 9 SP mới + 4 Blog có ảnh 4:3 giãn cách 7 ngày/bài).
- **Kiểm tra live:** `64/64` ảnh gallery HTTP 200 · `0` ảnh `body_html` hỏng · `0` ảnh trùng · `0` ảnh `>295 KB` (tổng 9,57 MB) · `0` dấu vết `Trường Thịnh` · `dau-keo-shacman-s6000-gan-cau-gap-sunhunk-k268` đã hiện trong cả `dau-keo-gan-cau` & `cau-gap`.
- **Việc dở dang (làm tiếp sau theo `SKILL_Sunhunk_Dau_Keo_Gan_Cau.md`):** Tạo `/pages/cau-sunhunk` & `/collections/sunhunk`, gắn 6 SP Sunhunk cũ vào `/collections/sunhunk`, viết 9 SP mới (Giai đoạn B) và 4 Blog ngắn giãn cách 7 ngày/bài (Giai đoạn C).

## 31/12/2026 10:48 — Thay khối Logo đối tác cuối trang chủ bằng khối 8 Bài Blog Tương Tác Cao Nhất (Antigravity)
- **Yêu cầu:** Gỡ dải logo đối tác (`section-brand`) ở cuối trang chủ và thay bằng khối bài Blog có tương tác tốt nhất kèm ảnh đại diện/logo của từng bài.
- **Tuyển chọn theo dữ liệu GSC 90 ngày thực tế (`phan-vai-url.csv` — tổng 725 lượt nhấp / 27.738 lượt hiển thị):**
  1. `bang-gia-cau-xcmg` (372 clicks / 10.556 hiển thị)
  2. `phap-ly-dang-kiem-xe-cau-chuyen-dung` (71 clicks / 3.581 hiển thị)
  3. `quy-dinh-trang-bi-xe-chua-chay-qcvn-10-2025` (58 clicks / 699 hiển thị)
  4. `phap-ly-dang-kiem-xe-cau-2026` (57 clicks / 1.439 hiển thị — giữ trọn logo tròn 1:1 `contain`)
  5. `huong-dan-mua-gio-nang-nguoi-lap-xe-tai-cau` (48 clicks / 1.947 hiển thị — giữ trọn logo tròn 1:1 `contain`)
  6. `gia-cau-12-tan` (43 clicks / 3.520 hiển thị)
  7. `danh-sach-xe-cau-banh-lop-banh-xich-vietnhatcorp` (43 clicks / 3.176 hiển thị)
  8. `bang-gia-xe-cau-8-tan` (33 clicks / 2.820 hiển thị)
- **Đã cập nhật giao diện (`snippets/section-blog.liquid`, `assets/timber.scss.liquid`, `config/settings_data.json`):** Chuyển `home_section_8` từ `section-brand` sang `section-blog`; dựng lưới 4 cột × 2 hàng (2 cột tablet, 1 cột mobile) có nhãn chủ đề, ảnh/logo tự khớp khung (không cắt chữ trên logo vuông 1:1), tiêu đề 2 dòng, tóm tắt gọn và nút `"Xem tất cả bài viết ›"` về `/blogs/news`.
- **Kiểm tra live:** 8/8 ảnh tải đầy đủ, 9/9 liên kết HTTP 200, 0 khối `section-brand` thừa, đồng bộ Drive & push Git `ban-ngay-21`.

## 31/12/2026 10:30 — Chuẩn hóa toàn bộ Hệ thống Menu, Mega Menu 5 cột, Mobile Drawer & Giao diện Trang chủ (Antigravity)
- **Yêu cầu:** Rà soát và nâng cấp Menu + giao diện `vietnhatcorp.net` để hiển thị đủ toàn bộ danh mục sản phẩm đang kinh doanh (đặc biệt cụm mới Máy xúc điện LiuGong, Máy xúc đào LiuGong, Xe tải điện, Búa đóng cọc STARKE, Xe bơm bê tông, Xe cứu hộ, Xe nâng đầu, Xe nâng người, Cẩu cũ...).
- **Sao lưu trước khi sửa:** Lưu trọn bộ JSON cấu hình 8 Menu gốc, `settings_data.json` và 16 tệp Liquid/HTML/SCSS gốc của theme `Customize WD - 16/09/2023` (`id=1001128209`) tại `C:\Users\ADMIN\HaravanBackup\menu_theme_20261231`.
- **Đã tái cấu trúc toàn bộ 8 Menu Haravan (0 link trùng, 0 link hỏng trỏ về `/`):**
  - **Mega Menu `SẢN PHẨM` nâng thành 5 cột link đầy đủ (63 mục, thay cột 5 ảnh "PHỤ TÙNG" bị trùng bằng nhóm sản phẩm thật):**
    1. `XE TẢI GẮN CẨU` (15 mục — đủ 7 hãng cẩu, đầu kéo gắn cẩu, đủ 5 dải tải trọng 3T→15–22T & Bảng giá).
    2. `CẨU CHUYÊN DÙNG & CẨU GẬP` (13 mục — cẩu lốp, cẩu xích, cẩu mini, cẩu tháp, Palfinger, Sany Palfinger, Sunhunk, LiuGong, Zoomlion, XCMG, Sany, cho thuê cẩu 800–4.000T).
    3. `MÁY XÚC & NỀN MÓNG` (11 mục — Máy xúc điện LiuGong + cẩm nang, Máy xúc đào LiuGong, Xe bơm bê tông Zoomlion, trọn bộ Búa đóng cọc STARKE thủy lực/diesel/rung + Khoan cọc nhồi & xi măng đất).
    4. `XE ĐIỆN & MÔI TRƯỜNG` (9 mục — tạo mới menu `xe-dien-moi-truong`: Xe tải điện & Đầu kéo điện, Xe thu gom rác điện Mingma, Xe môi trường, Xe phun nước rửa đường, Xe chữa cháy cứu hỏa & cẩm nang PCCC).
    5. `XE CHUYÊN DÙNG & XE NỀN` (15 mục — Xe nâng đầu, Xe cứu hộ giao thông, Xe nâng người & SOCAGE, Xe chở thức ăn chăn nuôi, Xe ben, Sát-xi & 7 hãng xe nền Hino/Isuzu/Hyundai/Chenglong/Dongfeng/FAW/Thaco).
  - **Thêm mới Dropdown `XE CẨU CŨ` (6 mục):** Tất cả xe cẩu cũ, Cẩu Nhật bãi, Cẩu Trung Quốc, Cẩu lốp cũ, Cẩu xích cũ, Bảng giá xe cẩu cũ.
  - **Chuẩn hóa Dropdown `PHỤ TÙNG - PHỤ KIỆN` (6 mục):** Thay các tiêu đề SEO quá dài bằng nhãn gọn rõ (Tất cả phụ tùng, Mâm quay toa xe tải gắn cẩu, Phụ tùng máy công trình, Thủy lực Hyva, 2 cẩm nang chọn mâm quay toa).
  - **Sửa sạch Footer (3 cột `ĐIỀU HƯỚNG` / `XE CHUYÊN DÙNG` / `XE CẨU & TẢI TRỌNG`):** Sửa link hỏng `/collections/xe-cuu-ho-giao-thong/Cứu-hộ` → `/collections/xe-cuu-ho-giao-thong`, sửa `/collections/cac-xe-khac` → danh mục thật, bỏ link `/pages/wishlist` 404 ở icon tài khoản.
- **Đã nâng cấp giao diện Theme (`snippets/menu.liquid`, `layout/theme.liquid`, `assets/timber.scss.liquid`, `snippets/section-collections.liquid`, `snippets/section-product-new2.liquid`, `templates/index.liquid`, `config/settings.html`, `config/settings_data.json`):**
  - **Sửa lỗi nghiêm trọng trên Mobile Drawer (`layout/theme.liquid`):** Sửa cú pháp Liquid `linklists[settings[mega_col]]` bị rỗng 0 link thành 63 link hoạt động đầy đủ trên di động (tăng `max-height` mở rộng menu mobile & phân cấp màu sắc dễ bấm).
  - **Mở rộng Mega Menu full-width 100% khung header:** Cân 5 cột đều nhau 20%, tiêu đề cam `#ff9f00` thẳng hàng, chữ thường có dấu dễ đọc, tự cuộn nếu màn hình thấp.
  - **Nâng cấp Trang chủ:** Mở rộng cột `DANH MỤC` bên trái từ 9 lên **26 danh mục** kèm số sản phẩm tự động (khớp chiều cao khối sản phẩm bên phải); bật thêm khối trưng bày **`MÁY XÚC ĐIỆN LIUGONG — XÚC ĐÀO & XÚC LẬT ĐIỆN`** (12 mẫu ảnh HD); sửa chính tả khối `"Tại sao chọn chúng tôi?"` (`Cữa hàng`, `cam kêt`, `tân nơi`, `bảo hàng`).
- **Kiểm tra live & nghiệm thu:** Chụp ảnh kiểm duyệt trực quan Desktop (Mega Menu, 2 Dropdown, toàn trang chủ, Footer) và Mobile Drawer; kiểm tra **81/81 liên kết nội bộ trên Header/Mobile/Sidebar/Footer đạt HTTP 200 (0 lỗi 404)**; đồng bộ Drive & push Git `ban-ngay-21`.

## 30/12/2026 17:28 — Nâng cấp toàn bộ 54 ảnh gốc HD thực tế từ nguồn LiuGong quốc tế cho 17 SP + Pillar + 3 Blog Máy Xúc Điện (Antigravity)
- **Yêu cầu:** Thay thế toàn bộ ảnh thumbnail cũ chất lượng thấp bằng ảnh gốc độ phân giải cao tìm trên mạng/nguồn chính hãng LiuGong (giữ nguyên logo LiuGong, bỏ sạch watermark đại lý khác).
- **Đã làm:** Thu thập, kiểm duyệt trực quan từng tấm (contact sheet) và xử lý **54 ảnh HD chuẩn 4:3 (`1200×900`)** cho đủ 17/17 model (2–4 góc chụp thực tế công trường & studio sáng sạch/model, loại bỏ hoàn toàn ảnh có watermark `MASCUS`, `Hải Âu`, `machines4u`, `Alibaba`).
- **Đã đồng bộ Haravan & Repo:** Upload 54 ảnh HD mới và xoá sạch 38 ảnh cũ khỏi thư viện media của 17 sản phẩm; cập nhật lại `body_html` đồng bộ ảnh CDN mới cho **17 trang Product + Pillar `/pages/may-xuc-dien-liugong` (17 thẻ `72×54px` + 2 ảnh hiện trường) + 3 bài Blog chuyên sâu** (giữ nguyên 22/22 SEO Title Admin đã chốt).
- **Kiểm tra live:** **54/54 ảnh CDN mới HTTP 200**, **0 cảnh báo văn phong**, `kiem_tra.py repo: ĐẠT`, đồng bộ Drive & push Git `ban-ngay-21`.

## 30/12/2026 16:50 — Xây dựng & xuất bản trọn bộ cụm Máy Xúc Điện LiuGong (22 URL mới — Phương án 3, Antigravity)
- **Yêu cầu:** Nghiên cứu và triển khai trọn bộ Phương án 3 cho cụm Máy xúc điện LiuGong trên `vietnhatcorp.net` từ `D:\ECOAUTO` và thông số hãng; bỏ hoàn toàn thương hiệu/thông tin ECO AUTO, giá bán để `"Liên hệ"`, ẩn danh khách hàng trong bảng TCO (`Cảng Sơn Tây` → bài toán mẫu cảng bốc xếp hàng rời), giữ mốc hoàn vốn `~6 tháng`.
- **Đã tạo mới & xuất bản 22 URL chuẩn SEO (giá `0đ` = Liên hệ, `inventory_management: null`, tác giả Blog `Cao Hà`, `tags: ""`, 0 cảnh báo `van-phong`):**
  - **1 Collection:** `/collections/may-xuc-dien` (`id=1004923781`, gắn đủ 17 model điện LiuGong + `may-xuc-dao-dien-xcmg-xe215ev` = 18 SP).
  - **1 Pillar Page:** `/pages/may-xuc-dien-liugong` (`id=1004561597`, `2.669 từ`, bảng so sánh 12 tiêu chí máy điện vs máy dầu, bảng phân dải 17 model, khối thẻ sản phẩm `H4.17` `72×54px` đủ 17 mẫu, 19/19 ảnh độc lập).
  - **17 trang Product (9 xúc đào/gắp liệu điện + 8 xúc lật điện):** `9018FE`, `9027FE`, `906FE`, `922FE bản pin`, `922FE điện 3 pha`, `924FE`, `939FE điện 3 pha`, `953FEMH`, `960FE`, `820TE`, `838TE`, `848TE`, `856HE`, `856HE-MAX`, `860HE`, `870HE`, `8110TE` — xử lý và upload **38 ảnh chuẩn 4:3 (`1200×900`)** sạch logo lên CDN Haravan, đã hiệu đính chéo lỗi nguồn (`838TE` 120 kW & trụ sạc 160 kW; `860HE` thùng dầu thủy lực 230 L & tùy chọn pin 350/423 kWh; ghi rõ chênh lệch trọng lượng bản catalogue cho `820TE`, `860HE`, `9027FE`).
  - **3 bài Blog chuyên sâu (mỗi bài 4 ảnh CDN độc lập & 5–11 link `/products/...`):**
    1. `/blogs/news/so-sanh-may-xuc-dien-pin-lfp-va-dien-3-pha` (`1.492 từ`)
    2. `/blogs/news/bai-toan-hoan-von-may-xuc-lat-dien-860he-va-862h` (`1.824 từ` — ẩn danh cảng hàng rời, giữ mốc hoàn vốn ~6 tháng, `42 kWh/h` vs `20 L/h`, giảm `81,3%` năng lượng & `33,5%` bảo dưỡng)
    3. `/blogs/news/cach-chon-may-xuc-dien-theo-co-gau-va-tram-sac` (`1.617 từ` — ma trận cỡ gầu & công suất trụ sạc DC `20–360 kW`)
- **Liên kết nội bộ 2 chiều & SEO Title Admin:** Đã chèn liên kết trỏ sang cụm mới từ `/pages/xe-tai-dien`, `/pages/may-xuc-dao-liugong` và `/collections/xe-tai-dien-viet-nam`; cập nhật trực tiếp 22/22 ô SEO Title & Meta Description trong Haravan Admin qua Playwright.
- **Kiểm tra live & đồng bộ:** **22/22 URL HTTP 200**, **22/22 `<title>` khớp chính xác 100%**, **0/22 chữ cấm** (`ECO AUTO` / `Cảng Sơn Tây` / `VAT`), **38/38 ảnh CDN & 32/32 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT` (`629 URL`, `622 từ khoá chính`), đã đồng bộ Drive `G:\My Drive\Claude AGent`, push Git `ban-ngay-21` và gửi lại Sitemap lên GSC.

## 30/12/2026 11:20 — Hoàn tất 100% mảng Collections (63/63) & Pages (33/33) trên vietnhatcorp.net (Antigravity)
- **Yêu cầu:** Chuẩn hóa, xuất bản, cập nhật SEO Title Haravan Admin và nghiệm thu toàn bộ 63 Collections đang hoạt động cùng 33 Pages (sao lưu bản cũ đầy đủ tại `C:\Users\ADMIN\HaravanBackup`).
- **Đã làm mảng Collections (63/63 danh mục hoạt động — 5 danh mục hệ thống/theme `frontpage`, `onsale`, `hot-products`, `san-pham-moi-nhat`, `cac-xe-khac` giữ nguyên theo quy tắc):**
  - Wave 1–4B (54 danh mục không mạnh) & Strong 8 (8 danh mục mạnh): chuẩn hóa gọn 450–720 từ bằng `dung_bai.py`, gắn link thật tới `/products/...` đang mở bán, 0 `"VAT"`, 0 `"2027"` thừa, 0 link/ảnh hỏng, `van-phong: ĐẠT` 0 cảnh báo. Xác nhận danh mục `may-xuc-dao-liugong` đạt chuẩn văn phong & Title.
  - Điền đủ nội dung 3 danh mục trống (`/collections/xe-hyundai`, `/collections/xe-dongfeng`, `/collections/xe-thaco` — đóng mục `cho-xu-ly.md`), gỡ trích dẫn & chuyên gia không xác thực (`"cầu vượt sông ABC"`, `"TS. Lê Văn Minh"`) khỏi `/collections/xe-van-tai`, sửa link xuống dòng hỏng trên `/collections/xe-nang-nguoi-socage`, đồng bộ Mẫu PC24 `01/3/2027` trên `/collections/xe-chua-chay-cuu-hoa`.
  - Giữ nguyên 100% `<title>` cũ của 7/8 danh mục mạnh; riêng `/collections/cau-xich` nâng từ `"Cẩu xích"` (8 ký tự) lên `"Cẩu Bánh Xích Mới & Cũ (30–250 Tấn) – XCMG, Kobelco, Sumitomo"`.
  - Cập nhật trực tiếp **52/52 ô SEO Title** trong Haravan Admin qua Playwright.
- **Đã làm mảng Pages (33/33 trang — giữ nguyên 100% thông số, bảng, FAQ, catalogue PDF & khối thẻ `72×54px`):**
  - Nâng cấp toàn bộ 33 Pages đạt `van-phong: ĐẠT` 0 cảnh báo, `kiem_tra.py noi-dung` 0 mất dữ liệu, **340/340 ảnh & 461/461 link nội bộ HTTP 200**, 0 emoji tiêu đề, 0 `DUP_IMG`, 0 `"VAT"`, 0 `"2027"` thừa.
  - Giữ nguyên 100% `<title>` cũ của **4 trang mạnh** (`bang-gia-xe-cau-cu-cap-nhat`, `about-us`, `cach-chon-mam-quay-toa-may-cong-trinh`, `catalog-san-pham`) và 14 trang đã đạt chuẩn.
  - Đóng mục `cho-xu-ly.md`: chuẩn hóa mốc Mẫu PC24 `01/3/2027` (Khoản 2 Điều 41 NĐ 347/2026) & khử 3 ảnh trùng trên `/pages/xe-cuu-hoa-chua-chay`; đồng bộ `SCS1516S` (`27,5 m` móc / `28,5 m` đầu cần) & khử thẻ N270 trùng trên `/pages/cau-soosan`; khử ảnh trùng trên `/pages/xe-tai-dien`; thêm khối CTA dẫn trực tiếp xuống `/collections/cau-lop` và `/collections/cau-xich` trên `/pages/cau-banh-lop-cau-banh-xich`; viết mới hoàn chỉnh `/pages/sat-xi` (1.718 từ) và nâng cấp `/pages/lien-he` (giữ bản đồ Google Maps).
  - Cập nhật trực tiếp **15/15 ô SEO Title** Pages cần sửa trong Haravan Admin qua Playwright.
- **Kiểm tra live & Nghiệm thu toàn bộ website:** **96/96 URL (63 Collections + 33 Pages) HTTP 200**, **96/96 `<title>` khớp chính xác 100%**, `kiem_tra.py repo: ĐẠT`, đồng bộ bàn giao lên `G:\My Drive\Claude AGent`, push Git `ban-ngay-21` và khai báo lại `sitemap.xml` trên Google Search Console. **Chỉ còn duy nhất 7 sản phẩm máy xúc đào LiuGong (giữ theo quy tắc chưa đụng), 5 danh mục hệ thống/theme trống và 6 URL BỎ QUA.**

## 30/12/2026 10:18 — Hoàn tất 100% mảng Blog (113/113 bài XONG + 3 BỎ QUA): 12 bài Blog trang mạnh cuối (Antigravity)
- **Yêu cầu:** Hoàn thiện toàn bộ 12 bài Blog trang mạnh còn lại theo quy tắc giữ nguyên 100% `<title>` & URL đang có traffic, chuẩn hoá văn phong, hình ảnh và liên kết nội bộ.
- **Đã làm Đợt 1 (6 bài mạnh đầu — 24/24 ảnh & 86/86 link nội bộ HTTP 200, giữ nguyên 100% `<title>`):**
  1. `/blogs/news/bang-gia-cau-xcmg` — giữ trọn bảng giá XGC/QY, so sánh QY50K vs XGC85, 5 ảnh thật & 32 link; gỡ `"VAT"`, `"2027"`, trích dẫn chưa xác nhận & tên đơn vị ngoài.
  2. `/blogs/news/phap-ly-dang-kiem-xe-cau-chuyen-dung` — tăng 1→4 ảnh thật, sửa cảnh báo văn phong, giữ đúng mốc pháp lý `01/01/2027` bỏ tem dán kính theo TT 30/2026.
  3. `/blogs/news/gia-cau-12-tan` — củng cố chuyển quyền 3 nấc về `/collections/xe-tai-gan-cau` & `/pages/bang-gia-xe-tai-gan-cau-cap-nhat`, tăng 1→4 ảnh xe cẩu 12 tấn.
  4. `/blogs/news/danh-sach-xe-cau-banh-lop-banh-xich-vietnhatcorp` — củng cố chuyển quyền 3 nấc về `/collections/cau-lop` & `/collections/cau-xich`, tăng 2→4 ảnh thật, giữ 27 link hub & SP.
  5. `/blogs/news/bang-gia-xe-cau-8-tan` — củng cố chuyển quyền 3 nấc về `/collections/xe-tai-gan-cau-7-8-tan`, tăng 1→4 ảnh xe cẩu 8 tấn, 16 link SP & hub.
  6. `/blogs/news/huong-dan-mua-gio-nang-nguoi-lap-xe-tai-cau` — sửa 4 URL ảnh thiếu `https://`, sửa lỗi chính tả `"bàng thép"`, cập nhật `QCVN 22:2018/BGTVT`, gỡ `"2027"` & chân trang lặp.
- **Đã làm Đợt 2 (6 bài mạnh cuối — 27/27 ảnh & 54/54 link nội bộ HTTP 200, giữ nguyên 100% `<title>`):**
  7. `/blogs/news/phap-ly-dang-kiem-xe-cau-2026` — giữ đủ QCVN 09:2024, NĐ 89/2026, TT 30/2026, TT 79/2024–37/2026, QĐ 43/2025; gỡ `"VAT"` & `"2027"`, tăng 1→4 ảnh thật.
  8. `/blogs/news/tong-quan-cac-doi-xe-cau-kato-25-tan` — chuẩn hoá 7 ảnh Kato độc lập, giữ đủ bảng 3 thế hệ (V2/V3 vs V5/V6 Power Jib vs V7/SR-250R EJIB), 5 rủi ro xem xe & link đủ 2 SP KR-25H.
  9. `/blogs/news/cau-kanglim-15-tan-ks5206` — sửa `"Việt Nhật Auto"` → `"VietNhatCorp"`, giữ đủ 4 ảnh, bơm đôi `82+82 L/phút`, `240 kg/cm²`, Load Chart & 4 xe nền 4–5 chân.
  10. `/blogs/news/quy-dinh-trang-bi-xe-chua-chay-qcvn-10-2025` — **đóng phần Blog mục Mẫu PC24 trong `cho-xu-ly.md`**: giữ chuẩn mốc `01/3/2027` (Khoản 2 Điều 41 NĐ 347/2026) & phạt `30–50 triệu` (Điều 32), tăng 3→4 ảnh thật, tạm gỡ ví dụ chưa xác nhận `KCN Trần Đề – Sóc Trăng`.
  11. `/blogs/news/xe-dien-thu-gom-rac-co-can-dang-ky-khong` — giữ chuẩn Thông báo `418/TB-VPCP` (10/8/2026), Công văn `2182/3457`, Điều 77 Luật BVMT 2020 & lộ trình LEZ 2027; gỡ `"VAT"`, tăng 1→4 ảnh thật Mingma.
  12. `/blogs/news/phap-ly-dang-kiem-ro-nang-nguoi-qcvn` — sửa ảnh thiếu `https://` & tăng 1→4 ảnh, giữ khách thật `Công ty TNHH Đầu tư Thương mại & Xây dựng Nhật Minh` (Unic UR-V370), tạm khái quát đơn vị môi trường chưa xác nhận, đủ QCVN 22:2018 & TT 36/2019.
- **Kiểm tra live & Nghiệm thu toàn mảng Blog:** **12/12 bài trang mạnh HTTP 200**, **12/12 `van-phong: ĐẠT` 0 cảnh báo**, **12/12 `<title>` cũ giữ nguyên chính xác 100%** (0/12 thay đổi), **51/51 ảnh & 140/140 link nội bộ HTTP 200**, tác giả `Cao Hà`, `tags: ""`, `kiem_tra.py repo: ĐẠT`. **Tổng kết mảng Blog: 113/113 bài XONG + 3 BỎ QUA = 116/116 hoàn tất 100%, 0 bài Blog còn lại.**

## 30/12/2026 09:38 — Hoàn tất 100% nhóm Blog không mạnh: 8 bài Lô Blog 19 (Antigravity)
- **Yêu cầu:** Hoàn thiện 8 bài Blog không mạnh cuối cùng trước khi chuyển sang 12 bài Blog trang mạnh.
- **Đã làm (8/8 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/cau-dongyang-ss2036-va-ss2037-8-tan` — sửa Title Admin cũ cắt cụt `"Bảng T"`, tăng 2→4 ảnh thật, đồng bộ tốc độ ra cần `SS2037` `17,8 m / 36s` & đối chiếu tải 22,6 m (`280 / 250 kg`).
  2. `/blogs/news/cau-dongyang-ss2725lb-12-tan` — tăng 2→4 ảnh thật, bổ sung đối chiếu VIPEC (`12T @ 2 m`) vs hãng (`10T @ 3 m`), đủ 3 xe nền 8×4.
  3. `/blogs/news/cau-soosan-scs746l-8-tan` — **đóng phần Blog của mục `cho-xu-ly.md`**: xác nhận `8.000 kg @ 2,0 m`, giữ rõ `Dongfeng N270` bán song song `KL270`, 4 ảnh & 8 link SP.
  4. `/blogs/news/cau-soosan-scs1516s-15-tan` — **đóng dứt điểm lỗi thông số Spec Sheet trong `cho-xu-ly.md`**: sửa chiều cao nâng móc `28,5 m` → `27,5 m` (đầu cần `28,5 m`), áp suất `200` → `220 kgf/cm²`, thùng dầu `200` → `250 lít`, sửa ảnh thiếu `https://`, tăng 2→4 ảnh.
  5. `/blogs/news/bang-gia-may-xuc-dao-liugong` — chuẩn hoá khung `dung_bai.py`, tăng 1→4 ảnh thật máy xúc LiuGong 922E–975F, giữ nguyên Title & số liệu catalogue PDF.
  6. `/blogs/news/cach-chon-may-xuc-dao-liugong-theo-co-gau` — chuẩn hoá khung `dung_bai.py`, tăng 1→4 ảnh thật, giữ trọn bảng 7 model 1,0–5,6 m³.
  7. `/blogs/news/so-sanh-may-xuc-dao-liugong-dong-e-va-f` — chuẩn hoá khung `dung_bai.py`, tăng 2→4 ảnh thật, giữ trọn đối chiếu `952EHD` vs `965F / 975F`.
  8. `/blogs/news/bao-duong-may-xuc-dao-liugong-dong-co-cummins` — chuẩn hoá khung `dung_bai.py`, tăng 1→4 ảnh thật, giữ trọn bảng dung tích bảo dưỡng 7 model Cummins.
- **Kiểm tra live:** **8/8 bài HTTP 200**, **8/8 `<title>` khớp chính xác 100%** (sửa trực tiếp 3/3 ô SEO Admin bị ghi đè/cắt cụt), **32/32 ảnh & 47/47 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **101 xong** · **3 bỏ qua** · **0 bài không mạnh còn lại** · còn đúng **12 bài trang mạnh** (tổng 116).

## 30/12/2026 09:32 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 17 & 18 — Antigravity)
- **Yêu cầu:** Tiếp tục chuỗi triển khai toàn bộ bài Blog còn lại.
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/so-sanh-xe-thu-gom-rac-dien-va-xang-nen-mua-gi-2026` — sửa lỗi `"inox 206"` → `"Inox 201"`, bỏ `"leo dốc 25°"`, gỡ khối CTA lặp đôi & tag nhầm `"xe tải gắn cẩu"`, tăng 2→4 ảnh thật Mingma.
  2. `/blogs/news/so-sanh-dau-keo-dien-sany-va-xcmg-ex700s` — sửa Title Admin bị cắt cụt `"Nên Chọn Dò"` về đúng 57 ký tự (`PV_DX`), chuẩn hoá bảng đối chiếu 3 đầu kéo điện Sany 425 / MTB 588 / EX700S.
  3. `/blogs/news/ha-tang-tram-sac-dc-va-doi-pin-xe-tai-dien` — rút gọn Title 72→52 ký tự, hệ thống 3 cấp hạ tầng nạp điện & 4 bước khảo sát bãi xe, 4 ảnh & 6 link SP.
  4. `/blogs/news/so-sanh-chi-phi-van-hanh-xe-tai-dien-va-xe-dau-diesel` — sửa Title Admin bị cắt cụt `"Bài Toán Hoàn Vố"` về 52 ký tự, làm rõ CAPEX/OPEX, phanh tái tạo >36% & điều kiện nên giữ xe Diesel.
  5. `/blogs/news/bang-gia-xe-tai-gan-cau-soosan` — đồng bộ `SCS524/525` (`5.300 kg @ 2,0 m` / `10 t·m`, ghi chú Spec Sheet `7.000 kgf`) & `SCS746L` (`8.000 kg @ 2,0 m`), tăng 2→4 ảnh thật & 7 link SP.
  6. `/blogs/news/cau-soosan-cua-nuoc-nao-co-tot-khong` — sửa URL ảnh thiếu `https://`, tăng 2→4 ảnh, đồng bộ bảng 8 model 3–15 tấn & ghi rõ 4 ưu điểm + 3 giới hạn thực tế.
  7. `/blogs/news/chon-xe-tai-gan-cau-theo-so-chan-6x2-6x4-8x4` — sửa URL ảnh thiếu `https://`, gỡ khối Soosan lạc đề & chu kỳ bơm mỡ `40–50h`, tăng 2→4 ảnh & 7 link SP.
  8. `/blogs/news/bieu-do-tai-cau-dongyang` — gỡ tiêu đề H2 trùng lặp, bổ sung 3 ảnh thật Dongyang (1→4 ảnh), giữ trọn bảng tải VIPEC–DY cho cả 6 model `SS1416–SS3506` kèm đối chiếu tài liệu hãng.
  9. `/blogs/news/bang-gia-xe-cau-5-tan` — sửa Title Admin bị cắt cụt `"SCS524, KS1"`, gỡ 2 chữ `"năm 2027"`, đồng bộ `SCS524/525`, tăng 1→4 ảnh thật & 6 link SP.
  10. `/blogs/news/bang-gia-xe-tai-gan-cau-kanglim` — gỡ chữ `"VAT"` & sửa URL ảnh thiếu `https://`, tăng 2→4 ảnh, giữ đủ bảng 11 cấu hình `1,85–3,45 tỷ` và 3 cảnh báo trước khi cọc.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` khớp chính xác 100%** (cập nhật trực tiếp 9/9 ô SEO Admin bị ghi đè/cắt cụt), **34/34 ảnh & 69/69 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **93 xong** · **3 bỏ qua** · còn **8 bài không mạnh** + **12 bài mạnh** (tổng 116).

## 30/12/2026 09:24 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 15 & 16 — Antigravity)
- **Yêu cầu:** Tiếp tục chuỗi triển khai toàn bộ bài Blog còn lại.
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/cach-chon-cau-xich-cu-theo-tai-trong-va-cong-trinh` — bổ sung 2 ảnh thật (2→4), hệ thống công thức 4 bước tra Load Chart + 4 phân khúc 4,9–250 tấn.
  2. `/blogs/news/bao-duong-va-kiem-tra-gam-xich-cau-banh-xich-cu` — bổ sung 2 ảnh thật (2→4), checklist 4 cụm gầm xích/mâm quay/cáp tời, đồng bộ chu kỳ bơm mỡ EP2 `100–150h`.
  3. `/blogs/news/so-sanh-cau-xich-cu-kobelco-sumitomo-hitachi-ihi` — đối chiếu 4 hãng cẩu xích Nhật bãi, bổ sung 2 ảnh thật (2→4) & 6 link SP.
  4. `/blogs/news/so-sanh-cau-lop-liugong-ltc550l5-va-sany-stc550t` — **đóng dứt điểm 2 mục `cho-xu-ly.md`**: đồng bộ chuẩn brochure `LTC550L5` (`80 km/h`, `40.800 kg`, ra cần `95s`) và hồ sơ `STC550T` 2019 (`46 m`, `44.000 kg`, Weichai `276 kW`), sửa breadcrumb (gỡ Soosan lạc đề), thay ảnh 404 `stc55t-2019`.
  5. `/blogs/news/xcmg-xct85-va-qy85kh` — thay thế 2 ảnh 404 cũ bằng ảnh tài liệu QY85KH & minh họa dòng QY-KH (4 ảnh), đối chiếu 12 chỉ tiêu thế hệ 2 vs thế hệ 3.
  6. `/blogs/news/so-sanh-mam-quay-toa-cau-tadano-unic-soosan-kanglim` — sửa breadcrumb (gỡ Soosan lạc đề), đồng bộ chu kỳ bơm mỡ EP2 `100–150h`, bổ sung 4 ảnh đủ 4 hãng & 5 link SP.
  7. `/blogs/news/bua-dong-coc-thuy-luc-dien-gio-ngoai-khoi-starke` — sửa Title Admin cũ cắt cụt `"Giải Pháp STAR"` (75→54 ký tự đúng `PV_DX`), giữ đủ 6 ảnh dự án & bảng phân dải HHP20–HHD1000 / Tandem SV.
  8. `/blogs/news/so-sanh-ro-nang-composite-va-thep` — sửa URL ảnh thiếu `https://`, tăng 2→4 ảnh, chuẩn hoá 7 chỉ tiêu & 4 nhóm ngành nghề.
  9. `/blogs/news/lo-trinh-chuyen-doi-xe-rac-dien-ha-noi-tphcm-2026-2028` — tăng 1→4 ảnh thật Mingma, gỡ chữ `"bảng giá 2027"` thừa trong FAQ, giữ đúng mốc chính sách LEZ 2026–2028.
  10. `/blogs/news/cach-chon-xe-thu-gom-rac-dien-theo-be-rong-ngo-hem` — tăng 1→4 ảnh thật Mingma, bỏ câu `"leo dốc 25°"` chưa xác nhận theo `cho-xu-ly.md`, đủ 5 khoảng bề rộng 0,9 m → >1,8 m.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` khớp chính xác 100%** (sửa trực tiếp 2/2 ô SEO Admin bị ghi đè/cắt cụt), **42/42 ảnh & 69/69 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **83 xong** · **3 bỏ qua** · còn **18 bài không mạnh** + **12 bài mạnh** (tổng 116).

## 30/12/2026 09:16 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 13 & 14 — Antigravity)
- **Yêu cầu:** Chủ web yêu cầu triển khai trọn bộ toàn bộ các bài Blog còn lại (`"Còn bao nhiêu bài nữa. Triển luôn hết di"`).
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/cau-dongyang-tam-trung-ss1416-ss1926` — chuẩn hoá đối chiếu VIPEC-DY (`SS1416` 14 t·m / 15,5 m vs `SS1926` 19 t·m / 19,8 m), cách chọn xe nền 2–3 chân, 4 ảnh thật & 2 link SP.
  2. `/blogs/news/kinh-nghiem-kiem-tra-cau-cu-truoc-khi-mua` — thay thế ảnh hỏng 404 (`stc55t-2019`), hệ thống 6 bước kiểm tra thực địa cho cả cẩu lốp và cẩu xích cũ, 5 ảnh thật & 4 link SP.
  3. `/blogs/news/so-sanh-xcmg-qy30k5c-va-qy30k5h` — sửa link hỏng `/products/xe-cau-xcmg-qy30k5h-30-tan`, gỡ đoạn boilerplate xe tải gắn cẩu lạc đề & bỏ năm `2026` trong Title Admin, 4 ảnh & 4 link SP.
  4. `/blogs/news/huong-dan-lap-dat-gio-nang-nguoi-len-can-cau` — chuẩn hoá 2 kiểu lắp đầu chốt và mặt bích, giữ khách thật đã xác nhận `Công ty TNHH Đầu tư Thương mại & Xây dựng Nhật Minh` (Unic UR-V370), 6 ảnh bản vẽ/thực tế.
  5. `/blogs/news/xe-chua-chay-dongfeng-2-5-6-khoi-giao-toan-quoc-tron-goi` — đổi đúng Title `Đăng Kiểm & Nghiệm Thu Xe Chữa Cháy: Hồ Sơ, Quy Trình` (53c) tránh giẫm Collection, cập nhật mốc Mẫu PC24 `01/3/2027`, tạm gỡ ví dụ chưa xác nhận `KCN Trần Đề – Sóc Trăng`, gắn `"Ảnh minh họa."`, 4 ảnh.
  6. `/blogs/news/so-sanh-cau-cu-nhat-ban-va-trung-quoc` — đối chiếu 7 tiêu chí và 3 phân khúc 25T / 50–55T / 80–130T, 4 ảnh & 6 link SP.
  7. `/blogs/news/bang-gia-xe-cau-dongyang-2026` — đồng bộ bảng 6 model `SS1416–SS3506` với hồ sơ sản phẩm, phân tách 4 nhóm chi phí lăn bánh, 4 ảnh & 6 link SP.
  8. `/blogs/news/cau-gap-sieu-trong-40-220-tan` — chuyển góc ứng dụng & chọn tải (`Chọn Cẩu Gập 40–220 Tấn Theo Tải Trọng & Công Trình`, 51c) tránh trùng Collection, đối chiếu bảng tải H7280 & góc đẩy 50° trên 4 model Sunhunk, 4 ảnh.
  9. `/blogs/news/cho-thue-xe-cau-banh-lop-va-banh-xich` — bổ sung 4 ảnh thật (0→4 ảnh), hệ thống 4 phân khúc thuê 4,9–1.600 tấn & bảng so cẩu lốp vs cẩu xích, 5 link SP.
  10. `/blogs/news/bua-rung-thuy-luc-starke-sv-series-thi-cong-cang-bien` — đưa `"Cảng Biển"` lên trọng tâm Title (`Thi Công Cọc Cảng Biển Bằng Búa Rung Thủy Lực SV Series`, 55c) tách khỏi Collection, giữ chuẩn công nghệ No-Welding & SV400 sâu 37 m, 6 ảnh hãng.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` khớp chính xác 100%** (đã sửa trực tiếp 6/6 ô SEO Admin bị ghi đè), **38/38 ảnh & 71/71 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **73 xong** · **3 bỏ qua** · còn **28 bài không mạnh** + **12 bài mạnh** (tổng 116).

## 30/12/2026 09:02 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 11 & 12 — Antigravity)
- **Yêu cầu:** Chủ web duyệt tiếp tục (`"ok"`).
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/so-sanh-cau-soosan-va-hyundai-everdigm` — bổ sung 4 ảnh thật (0→4 ảnh), đồng bộ số `SCS524/525` & `SCS1516S` (móc 27,5 m / đầu cần 28,5 m) và đối chiếu 4 cỡ 5–15 tấn.
  2. `/blogs/news/chon-xe-nen-gan-cau-kanglim` — đồng bộ tải & lòng thùng 4 hãng xe nền theo đúng hồ sơ sản phẩm (`UD` 9.400 kg/7,1 m, `L315` 11.500 kg/8,3 m, `Chenglong` 11.500 kg/8,4 m, `Dongfeng 5 chân` 14.600 kg/8,6 m, `Hino` 9.650 kg/7,9 m), sửa chính tả, gỡ khối chốt lặp đôi, thêm 2 ảnh (2→4).
  3. `/blogs/news/so-sanh-xe-cau-20-tan-xcmg-gsqs500-6-va-22-tan-sunhunk-s5506` — bổ sung 2 ảnh thật Sunhunk S5506 (2→4 ảnh), đồng bộ khung giá `3,5–3,6 tỷ`, giữ trọn vùng tải 4–16 m & bảng đối chiếu nhóm 15–22 tấn.
  4. `/blogs/news/cau-hyundai-everdigm-hlc-12015-12-tan` — **đóng dứt điểm mục `cho-xu-ly.md`**: dùng ảnh thật Chenglong/Dongfeng + gắn rõ nhãn `"Ảnh minh họa."` trên ảnh AI Hyundai HD320; bổ sung đủ tải & lòng thùng 3 xe nền (`10.600 / 10.200 / 10.300 kg`, `8,2–8,5 m`), 4 ảnh.
  5. `/blogs/news/so-sanh-cau-tu-hanh` — **sửa lỗi bản chất kỹ thuật nặng:** bài cũ ghi nhầm Hyundai Everdigm HLC là cẩu gập khúc và lộ chữ `"silo / cannibal"`, `"bảng thông số bạn cung cấp"`, `"2027"`, khối chốt lặp đôi; chuẩn hoá đúng 4+1 hãng cẩu thước Hàn Quốc (dẫn nhánh cẩu gập sang Palfinger), thêm 3 ảnh thật (1→4).
  6. `/blogs/news/nang-cap-cau-xcmg-20-tan-gsqs500-6-2026` — chuẩn hoá so sánh đời 2025 vs 2026 (2 ty nâng cần, chân chống giữa, góc nâng 75°, tự trọng +570 kg = 23.870 kg), giữ trọn 4 ảnh thật cận cảnh & bổ sung đủ 3 link SP.
  7. `/blogs/news/cong-nghe-bom-be-tong-zoomlion-cifa-va-ky-luc-can-bom` — bổ sung 2 ảnh thật (2→4 ảnh), hệ thống bảng 4 công nghệ CIFA (ABC ≤ 0,4 m, APC giảm >50% tắc ống, kết cấu 400.000 m³, bảo trì nhanh 50–75%) kèm FAQ & 4 link SP.
  8. `/blogs/news/kinh-nghiem-chon-bua-dong-coc-starke-theo-duong-kinh-coc` — sửa Title Admin cũ bị cắt cụt `"& Địa C"` về đúng 53 ký tự (`Cách Chọn Búa Đóng Cọc Theo Đường Kính Cọc & Địa Chất`), giữ trọn ma trận 7 nhóm cọc & 6 ảnh tài liệu hãng.
  9. `/blogs/news/cau-hyundai-everdigm-hlc-8016-8-tan` — bổ sung đủ tải & lòng thùng 4 xe nền 3 chân (`9.000 / 9.500 / 9.605 kg`, `8,185–8,3 m`), tăng từ 2→4 ảnh và gắn rõ `"Ảnh minh họa."` cho ảnh minh họa Hino/Dongfeng N270.
  10. `/blogs/news/kinh-nghiem-chon-mua-xe-bom-be-tong-can-zoomlion` — sửa Title Admin cũ bị cắt cụt (`82→48 ký tự` đúng `title_dx`), thêm 2 ảnh thật (2→4), hệ thống bảng 5 điểm soi kỹ thuật & GCN đăng kiểm.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` khớp chính xác 100%** (đã sửa trực tiếp 6/6 ô SEO Admin bị ghi đè/cắt cụt), **37/37 ảnh & 62/62 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **63 xong** · **3 bỏ qua** · còn **38 bài không mạnh** + **12 bài mạnh** (tổng 116).

## 30/12/2026 08:48 — Gộp KCN + 301, Xoá Rơ-moóc & Viết lại 10 bài Lô Blog 9 & 10 (Antigravity)
- **Yêu cầu:** Chủ web chốt: (1) gộp `/blogs/news/xe-cuu-hoa-khu-cong-nghiep-dongfeng` vào bài mạnh `/blogs/news/xe-chua-chay-danh-cho-khu-cong-nghiep` rồi 301; (2) xoá `/blogs/news/thi-truong-ro-mooc-viet-nam`; (3) triển khai tiếp Lô Blog 9 & 10.
- **Đã xử lý 2 yêu cầu đặc biệt (đều sao lưu bản gốc tại `C:\Users\ADMIN\HaravanBackup`):**
  - **Gộp + 301 KCN:** Gộp trọn bảng định mức QCVN 10:2025/BCA (75–300 ha ≥ 1 xe, >300 ha ≥ 2 xe), khung chọn theo diện tích nhà xưởng (`<5.000 m²` đến `>30.000 m²`) và 4 cấu hình Dongfeng vào `/blogs/news/xe-chua-chay-danh-cho-khu-cong-nghiep` (giữ nguyên Title mạnh, 5 ảnh, 12 link `HTTP 200`, `van-phong: ĐẠT`, bỏ chữ VAT & 2027, cập nhật mốc Mẫu PC24 `01/3/2027`); sửa sạch 4 link nội bộ trỏ vào URL cũ trên 2 blog + 1 page; xoá bài cũ `1002960938` và tạo redirect 301 (`id=1003122168`). Kiểm tra live: trả đúng **HTTP 301** về đích, trang đích **HTTP 200**.
  - **Xoá bài Rơ-moóc:** Xác nhận 0 link nội bộ từ trang khác trỏ tới; xoá vĩnh viễn `/blogs/news/thi-truong-ro-mooc-viet-nam` (`1002814739`). Kiểm tra live: **HTTP 404**. Cập nhật `phan-vai-url.csv` đánh dấu `CẤM viết lại` cho cả 2 URL.
- **Đã làm Lô Blog 9 & 10 (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`):**
  1. `/blogs/news/ban-cho-thue-cau-lop-1600-tan-xcmg-xca1600` — đổi vai thuần cho thuê (`Cho Thuê Cẩu Lốp 1600 Tấn XCMG XCA1600`), đồng bộ thông số `xe-cau-banh-lop-1600-tan` (96T xe / 235T đối trọng / ô 13×13 m), gỡ 3 dự án chưa xác nhận & đoạn xe tải lạc đề.
  2. `/blogs/news/so-sanh-xe-bom-be-tong-zoomlion-40m-47m-56m-62m` — bổ sung 2 ảnh thật (2→4 ảnh đủ 40X/47X/56X/62X), đồng bộ thông số 4 trang SP và bỏ câu khẳng định 56X-6RZ giao ngay theo `cho-xu-ly.md`.
  3. `/blogs/news/cau-tao-bom-nuoc-bep-phun-sung-phun-xe-rua-duong` — bổ sung 4 ảnh thật (0→4 ảnh), giữ chuẩn bơm `65QZF-40/45` & `80QZF-60/90`, bỏ mốc `1.880 vòng/phút` vô lý.
  4. `/blogs/news/so-sanh-bua-dong-coc-thuy-luc-va-bua-diesel-starke` — chuẩn hoá cấu trúc so sánh 8 tiêu chí HHP vs D-Series (STARKE Manual 2026), 6 ảnh thực tế tài liệu hãng & 4 link SP STARKE.
  5. `/blogs/news/cau-kanglim-ks2825-12-tan` — **đóng dứt điểm mục `cho-xu-ly.md`**: sửa đúng tải & thùng 4 xe nền (`UD`: 9.400 kg / 7,1 m; `L315`: 11.500 kg / 8,3 m; `Chenglong`: 11.500 kg / 8,4 m; `Dongfeng 5 chân`: 14.600 kg / 8,6 m), gỡ mục lục & khối chốt lặp đôi, 4 ảnh thật.
  6. `/blogs/news/dau-hieu-mam-quay-toa-may-xuc-bi-hong` — chuẩn hoá URL ảnh `https://` + thêm ảnh Hitachi (3→4 ảnh), đồng bộ chu kỳ bơm mỡ `100–150 giờ` (50–100h nếu lội bùn) với các bài cùng cụm.
  7. `/blogs/news/so-sanh-cau-kanglim-ks2825-va-ks5206` — đồng bộ đúng chênh lệch `1.950 kg` tải thùng trên cùng xe nền L315 (`11.500` vs `9.550 kg`), bỏ khối chốt lặp đôi, thêm 3 ảnh thật (1→4 ảnh).
  8. `/blogs/news/xe-tai-gan-cau-cu-co-nen-dau-tu` — cập nhật đúng Title `Xe Tải Gắn Cẩu Cũ: Giá Xe Cẩu 3,5 Tấn Cũ, Thuê Hay Mua?` đón từ khoá 301 (158 imp), thêm 3 ảnh thật (1→4 ảnh), phân tích mốc 500–800 triệu & 6 điểm soi máy.
  9. `/blogs/news/cau-hyundai-everdigm-5-tan-hlc-5014` — đưa mã cẩu `HLC-5014` lên đầu Title, thay sạch 5 chỗ trống `"Liên hệ hotline"` bằng thông số tải & lòng thùng đối chiếu từ 5 trang SP (`6.550–11.550 kg`, `6,11–8,54 m`, `1,45–2,0 tỷ`), 4 ảnh.
  10. `/blogs/news/bang-gia-xe-thu-gom-rac-dien-2026` — sửa Title Admin bị lặp `"2026"` hai lần, sửa lỗi `"inox 206"` → `"inox 201"`, gỡ chữ `2027` & tag nhầm `"xe tải gắn cẩu"`, thêm 3 ảnh thật (1→4 ảnh).
- **Kiểm tra live:** **10/10 bài Lô 9 & 10 + 1 bài KCN gộp đều HTTP 200**, **10/10 `<title>` khớp 100%** (đã sửa trực tiếp 8/8 ô SEO Admin bị ghi đè), **41/41 ảnh & 79/79 link Lô 9 & 10 HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog: **53 xong** · **3 bỏ qua** · còn **48 bài không mạnh** + **12 bài mạnh** (tổng 116).

## 30/12/2026 08:35 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 7 & 8 — Antigravity)
- **Yêu cầu:** Chủ web duyệt tiếp tục (`"Tiếp"`). Tạm giữ nguyên `/blogs/news/xe-cuu-hoa-khu-cong-nghiep-dongfeng` (chờ duyệt gộp + 301 về bài mạnh) và kéo bài kế tiếp `cac-loai-pin-acquy-xe-gom-rac-dien-3-banh` vào đủ 10 bài.
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/huong-dan-chon-xe-tai-gan-cau-palfinger-2026` — bỏ năm 2026/2027 & chữ VAT, đồng bộ rõ thông số `PK/SPK32080` (tên thương mại 12 tấn vs catalogue hãng 8.500 kg, bản C 8.100 kg @ 3,6 m, 2.260 kg @ 12,2 m), 4 ảnh & 6 link sản phẩm.
  2. `/blogs/news/kinh-nghiem-chon-mam-quay-toa-cau-tadano-unic-3-5-tan` — bỏ `"2027"` & đoạn boilerplate xe tải thừa, giữ đủ thông số `UR30V` (lỗ trơn φ18) vs `UR330` (ren M16×2), `UR500` cũ/mới/UV500 và quy trình đo 6 số (6 ảnh).
  3. `/blogs/news/so-sanh-cau-soosan-va-kanglim` — phát hiện & sửa lỗi nặng ô Title Admin bị dán nhầm `"Bảng Giá Xe Cẩu 3 Tấn"`, bổ sung 4 ảnh thật (0→4 ảnh), đồng bộ số `SCS524/525` & `SCS1516S` (móc 27,5 m / đầu cần 28,5 m).
  4. `/blogs/news/cau-kanglim-ks3105-13-tan` — chuẩn hoá URL ảnh `https://`, giữ nguyên thông số ĐKVN `12907/NVICC09-01/26-00` (13.000 kg @ 2,0–2,8 m, 22,5 m, cao 25,5–26,5 m), ghép xe 4 chân.
  5. `/blogs/news/so-sanh-xe-phun-nuoc-9-khoi-chenglong-howo-dongfeng-foton` — bổ sung 5 ảnh thật (0→5 ảnh), sửa dải sản phẩm `"2–17 khối"` → `"2–21 khối"`, đối chiếu 4 nền xe Chenglong, Howo, Dongfeng, Foton.
  6. `/blogs/news/cach-bao-duong-mam-quay-toa-may-xuc` — gỡ breadcrumb & đoạn mở bài nhầm `"Xe tải gắn cẩu"`, gỡ khối chốt lặp đôi, giữ trọn quy trình siết bu-lông chéo 3 bước & lịch bơm mỡ 100–150 giờ (5 ảnh).
  7. `/blogs/news/quy-dinh-dang-kiem-va-mua-xe-phun-nuoc-rua-duong-tra-gop` — xử lý dứt điểm mục chờ trong `cho-xu-ly.md` về bằng lái `C1` (>3.500–7.500 kg) và `C` (>7.500 kg) theo Khoản 3 Điều 57 Luật 36/2024/QH15 (hiệu lực 01/01/2025), bổ sung 4 ảnh thật (0→4 ảnh), tách phần vay sang `/blogs/news/vay-mua-xe`.
  8. `/blogs/news/cau-dongyang-ss3506-15-tan` — giữ đối chiếu minh bạch giữa VIPEC-DY (`15.000 kg @ 2,0 m`, `37,5 tấn.m`, `25,2 m`, `28,2 m`) và catalogue hãng (`3,0 m`), 4 ảnh & 5 link sản phẩm.
  9. `/blogs/news/so-sanh-cau-15-tan-everdigm-kanglim-dy-soosan` — bổ sung 4 ảnh thật (0→4 ảnh), chuẩn hoá tầm với `SS3506` (`21,4 m` mốc 5 đốt vs `25,2 m` bản 6 đốt), bảng so 4 hãng Hàn Quốc.
  10. `/blogs/news/cac-loai-pin-acquy-xe-gom-rac-dien-3-banh` — rút gọn Title từ 83 xuống 56 ký tự khớp `title_dx`, bổ sung 3 ảnh thật (1→4 ảnh), giữ trọn 6 mã pin Lithium (15–46 triệu) + 2 mã ắc quy chì & bài toán hoàn vốn 3 năm.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` ngoài web khớp 100%** (đã sửa trực tiếp 10/10 ô SEO bị ghi đè trong Haravan Admin), **42/42 ảnh & 81/81 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog đã xong: **42/116 bài** (còn 60 bài không mạnh + 14 bài mạnh).

## 30/12/2026 08:15 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 5 & 6 — Antigravity)
- **Yêu cầu:** Chủ web duyệt tiếp tục (`"Tiếp"`).
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/vay-mua-xe` (142 imp) — chuẩn hoá 5 bước vay trả góp 70–80%, bảng so vay ngân hàng vs thuê mua tài chính, bỏ chữ VAT, thêm 3 ảnh thật (1→4 ảnh).
  2. `/blogs/news/chi-phi-thay-mam-quay-toa-may-xuc` (131 imp) — đưa `"Giá"` lên đầu Title (`50 ký tự`), xoá sạch khối cẩu lạc chủ đề & lịch bơm mỡ 40–50 giờ sai ở cuối bài (xử lý dứt điểm mục chờ trong `cho-xu-ly.md`), đồng bộ chu kỳ 100–150 giờ với bài quy trình, bổ sung 3 ảnh mâm máy xúc (1→4 ảnh).
  3. `/blogs/news/cach-chon-pto-theo-hop-so` (114 imp) — thêm `"PTO Là Gì?"` vào Title (`47 ký tự`), giữ trọn bảng tra 27 mã hộp số – PTO, gỡ khối chốt lặp đôi, thêm 3 ảnh PTO & bơm thủy lực (1→4 ảnh).
  4. `/blogs/news/gia-xe-tai-gan-cau-15-tan` (111 imp) — sửa Title Admin cũ chứa `"Mới Nhất 2026 | Top 5 Mẫu Xe Hot Nhất"`, gỡ chữ VAT, tách rõ giá cẩu rời và xe hoàn thiện 6 hãng 3,0–3,5 tỷ, thêm 3 ảnh xe 15 tấn (1→4 ảnh).
  5. `/blogs/news/kinh-nghiem-chon-xe-tai-gan-cau` (110 imp) — đổi Title chuẩn bỏ `"Chuẩn Nhất Vietnhatcorp"` & `"5 lưu ý"`, gỡ khối chốt lặp đôi, hệ thống 8 bước chọn tải trọng – xe nền, thêm 3 ảnh thật (1→4 ảnh).
  6. `/blogs/news/bang-gia-xe-tai-gan-cau-hyundai-everdigm` (84 imp) — bỏ năm 2026/2027 thừa, xoá dòng lỗi khuyết tên model ở nhóm 15 tấn, chuẩn hoá link ảnh `https://`, giữ trọn bảng giá 14 cấu hình HLC 5–15 tấn.
  7. `/blogs/news/cau-kanglim-ks2056t-s-8-tan` (79 imp) — xoá mục lục bị lặp 3 lần liên tiếp và khối chốt lặp đôi, giữ đủ thông số KS2056T-S (8.100 kg @ 2 m, 20,3 m), thêm 3 ảnh thật xe 3–4 chân (1→4 ảnh).
  8. `/blogs/news/cau-8-tan-7-dot-hyundai-everdigm-hlc-8027` (75 imp) — gỡ đoạn nháp lộ `"Dự án thực tế đang tổng hợp"`, sửa FAQ sai từ `"HLC-8016 5 đốt"` → đúng `"6 đốt (19,8 m còn 630 kg)"`, chuẩn hoá ảnh `https://` + thêm ảnh đối chiếu (3→4 ảnh).
  9. `/blogs/news/chon-cau-kanglim-theo-tai-trong` (70 imp) — gỡ khối chốt lặp đôi và khối sản phẩm chen giữa bảng, hệ thống bảng 6 mã KS1056–KS5206, 4 kịch bản & 3 bước tự tính tải.
  10. `/blogs/news/bang-gia-xe-tuoi-nuoc-rua-duong-va-kinh-nghiem-chon` (60 imp) — sửa Title Admin cũ `"2–17 Khối 2026"` thành `"Giá Xe Tưới Nước Rửa Đường 2–21 Khối & Kinh Nghiệm Chọn"`, gỡ chữ VAT & lỗi chính tả, bổ sung 4 ảnh thật (0→4 ảnh).
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` ngoài web khớp 100%** (đã sửa trực tiếp 9/9 ô SEO bị ghi đè trong Haravan Admin), **39/39 ảnh & 90/90 link nội bộ HTTP 200**, `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog đã xong: **32/115 bài** (còn 70 bài không mạnh + 13 bài mạnh).

## 29/12/2026 17:30 — Viết lại, chuẩn hoá & đăng 10 bài Blog kế tiếp (Lô Blog 3 & 4 — Antigravity)
- **Yêu cầu:** Chủ web duyệt triển khai tiếp Lô Blog 3 & 4 (`"Ok triển luôn đi"`).
- **Đã làm (10/10 bài `van-phong: ĐẠT` 0 cảnh báo, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/cau-dongyang-co-tot-khong` (219 imp) — xoá chuỗi cấm `"đang được cập nhật"`, bổ sung 3 ảnh xe Dongyang thật (1→4 ảnh), giữ trọn công nghệ & lịch sử DY Hàn Quốc.
  2. `/blogs/news/kanglim-ks1256g-ii-6-tan` (198 imp) — chốt thống nhất 1 nhãn tải `6,6 tấn theo biểu đồ tải gốc (6.600 kg @ 2,5 m) — xếp nhóm thương mại 7 tấn`, gỡ khối chốt bị lặp 2 lần.
  3. `/blogs/news/mua-phu-tung-mo-boi-tron-xe-can-cau-ship-toan-quoc` (187 imp) — đổi Title sang `"Cách Chọn Mỡ Bôi Trơn (Mỡ Chì EP) & Phụ Tùng Xe Cần Cẩu"` (bỏ `"Mua Phụ Tùng"` giẫm Collection), thay ảnh cũ có `(Đã VAT)` bằng ảnh thông số sạch, gỡ toàn bộ chữ VAT và chuẩn hoá từ khoá `"mỡ chì"`.
  4. `/blogs/news/cau-lop-25-tan-kato-kr25h-v6-phan-tich-jib` (179 imp) — rút gọn Title từ 85 xuống 63 ký tự, giữ trọn đối chiếu Manual Jib (`541-74501000`) vs Power Jib (`541-74602000`), quy tắc cấm nội suy và trừ 1.200 kg.
  5. `/blogs/news/bang-gia-xe-cau-3-tan` (172 imp) — thêm `"tự hành"` vào Title (`53 ký tự`), bổ sung 4 ảnh xe cẩu 3 tấn thật (từ 0 ảnh) kèm đủ 8 link sản phẩm.
  6. `/blogs/news/tong-hop-gia-ban-gia-thue-cau-xich-tham-khao` (166 imp) — bỏ hoàn toàn phần cho thuê (chỉ dẫn link sang bài thuê), dựng bảng đối chiếu giá cẩu bánh xích cũ 50 / 80 / 100 / 120–250 tấn Nhật vs Trung Quốc, đổi Title chuẩn.
  7. `/blogs/news/quy-trinh-lap-dat-bao-duong-mam-quay-toa-cau` (165 imp) — chuẩn hoá 7 bước lắp đặt & bảo dưỡng mâm quay toa (6 ảnh sơ đồ, siết chéo 30–60–100%, khe hở răng 0,03–0,04 × module, 6 dấu hiệu thay).
  8. `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm` (165 imp) — gỡ breadcrumb/khối chốt bị lặp đôi và chuỗi `"đang chờ catalogue"`, bổ sung 2 ảnh thật (2→4 ảnh) và 4 link sản phẩm Everdigm (từ 0 link SP).
  9. `/blogs/news/phan-biet-cac-loai-cau-xcmg` (153 imp) — đưa `"Cách Đọc Mã Cẩu XCMG"` lên đầu Title, bổ sung 3 ảnh thật (XCT130, XGC55, SQS400-5 — từ 1→4 ảnh), loại link 404.
  10. `/blogs/news/tong-quan-cac-doi-xe-cau-kato-50-tan` (146 imp) — sửa lỗi Title bị cắt cụt `"Khung Giá Nh"` trong Admin, bổ sung 3 ảnh 50 tấn thật (1→4 ảnh), giữ trọn thông số KR-500 & 3 khung giá 1995–2012.
- **Kiểm tra live:** **10/10 bài HTTP 200**, **10/10 `<title>` ngoài web khớp 100%** (đã sửa trực tiếp 8/8 ô Tiêu đề trang & Mô tả SEO bị ghi đè trong Haravan Admin), **46/46 ảnh & 82/82 link nội bộ HTTP 200** (0 ảnh trùng, 0 chữ VAT), `kiem_tra.py repo: ĐẠT`. Tổng lũy kế Blog đã xong: **22/115 bài** (còn 80 bài không mạnh + 13 bài mạnh).

## 29/12/2026 17:15 — Chuẩn hoá, cứu ảnh & dọn sạch kho File Haravan (`settings/files`, giảm ~1 GB host — Antigravity)
- **Yêu cầu:** Rà soát toàn bộ `3.068` file (~1,07 GB) trong `settings/files`: nén ảnh to, đổi tên chuẩn SEO theo sản phẩm/bài viết, bổ sung ALT, tận dụng cứu các ảnh tốt bị bỏ không đưa lại vào bài thiếu ảnh, xong mới xoá ảnh rác/trùng lặp.
- **Đã làm:**
  1. **Tối ưu 298/298 ảnh đang dùng** (ảnh >300 KB hoặc tên lỗi/lăng nhăng): nén JPG chuẩn từ **107,34 MB → 38,99 MB** (−63,7%), đặt tên chuẩn `<slug>-hinh-<n>.jpg`, cập nhật **309 lượt thay URL** + chuẩn hoá ALT trên **131 trang live** (`0` lỗi) và đồng bộ **168 file** trong repo.
  2. **Soi mắt & cứu ảnh tốt bị bỏ không:** Tự soi toàn bộ 15 bảng xem trước (231 ứng viên), chọn lọc **128 ảnh thật / bản vẽ thông số sắc nét, đúng mã xe** (nén **76,70 MB → 17,32 MB**, đặt tên `<slug>-thuc-te-<n>.jpg`), lọc trùng dấu vân tay ảnh (ngăn 3 ảnh trùng) và chèn bổ sung **125 ảnh giá trị** kèm ALT đầy đủ vào **63 sản phẩm & bài blog thiếu ảnh** (gồm nhiều trang trước đây thiếu ảnh thật như `XCA1200`, `XCA300H`, `STC800`, `RK500-2`, `XCA130`, `LTC450L5`, `HLC-15026`, `Hino 5,5 khối`, `Isuzu 4 khối`, `Sany SCC2000`, `Sumitomo SC1000`, `Mâm quay toa Soosan`, `Mâm quay toa Tadano/Unic`...).
  3. **Dọn sạch kho File Haravan:** Quét lại toàn bộ site sau khi hoàn tất 2 bước trên; xuất bản sao lưu danh sách xoá vào `C:\Users\ADMIN\HaravanBackup\deleted_files_manifest_20261229.json`; xoá **2970/2970 file không còn sử dụng** (~**1052.79 MB**), thu gọn kho `settings/files` từ **3.068 file (~1.068 MB)** xuống còn **524 file sạch đang dùng (~71.5 MB)**.
- **Kiểm tra live sau khi xoá:** **524/524 ảnh đang dùng HTTP 200 (0 ảnh vỡ)**; `kiem_tra.py repo: ĐẠT`.

## 29/12/2026 16:30 — Viết lại, chuẩn hoá & đăng 10 bài Blog hiển thị cao nhất (Lô Blog 1 & 2 — Antigravity)
- **Yêu cầu:** Chủ web giao tiếp tục triển khai các lô Blog (`"Tiếp đi"`).
- **Đã làm (10/10 bài `van-phong: ĐẠT`, tác giả `Cao Hà`, `tags: ""`, sao lưu bản cũ tại `C:\Users\ADMIN\HaravanBackup`):**
  1. `/blogs/news/xe-nang-dau` (943 imp) — đổi Title đưa `"Kinh Nghiệm Mua Xe Nâng Đầu"` lên đầu, gỡ đoạn boilerplate cẩu tự hành bị dán nhầm cuối bài.
  2. `/blogs/news/bao-gia-thue-cau-banh-xich-100-500-tan` (498 imp) — giữ Title, cấu trúc lại bảng giá ca/tháng, 8 khoản mục làm chênh giá và 5 điều khoản hợp đồng.
  3. `/blogs/news/xe-chua-chay-dongfeng` (453 imp) — bỏ `"Cứu Hỏa"` khỏi đầu Title tách Collection, đồng bộ thông số 4 bản 2,5–8 khối, cập nhật mốc Mẫu PC24 (01/3/2027), bỏ khách chưa xác nhận.
  4. `/blogs/news/xe-cuu-hoa-chua-chay-do-thi` (448 imp) — đưa `"Kích Thước Xe Cứu Hỏa"` lên đầu Title đúng từ khoá chính (chống ăn thịt Pillar), bổ sung bảng kích thước D×R×C & chiều dài cơ sở 6 cỡ xe.
  5. `/blogs/news/cau-tao-va-cach-van-hanh-cau-thap` (431 imp) — rút gọn Title, gắn anchor `"cẩu tháp"` về `/collections/cau-thap` ngay đoạn đầu, gỡ ảnh cẩu lốp lạc chủ đề và văn mẫu AI cũ.
  6. `/blogs/news/cong-nghe-khoan-xi-mang-dat-giai-phap-thiet-bi-sunward-tai-viet-nam` (426 imp) — rút gọn Title còn 52 ký tự, sửa breadcrumb về nhóm máy khoan Sunward, thay ảnh đúng giàn khoan.
  7. `/blogs/news/gia-cau-15-tan-cu` (362 imp) — thêm `"tự hành"` vào Title đúng truy vấn người mua, bỏ câu chuyện khách chưa xác nhận, bổ sung quy trình kiểm tra nóng 3 bước tại bãi.
  8. `/blogs/news/su-khac-biet-giua-cau-thuoc-va-cau-gap-khuc` (306 imp) — rút gọn Title từ 101 xuống 58 ký tự, cắt đoạn kể lịch sử Ai Cập, bảng so 14 tiêu chí thực chiến.
  9. `/blogs/news/bang-gia-xe-chua-chay-dongfeng-2-8-khoi` (301 imp) — giữ Title, bỏ chữ VAT & trích dẫn khách chưa xác nhận, làm rõ bước nhảy giá giữa nhóm 4×2 và 6×4.
  10. `/blogs/news/ban-xe-cau-banh-lop-cu-25-4000-tan-toan-quoc` (234 imp) — giữ Title, gỡ 1 ảnh 404 hỏng (`stc55t-2019`), cấu trúc lại 4 phân khúc 25–500 tấn và 5 hạng mục kiểm định nóng.
- **Kiểm tra live:** 10/10 bài HTTP 200, toàn bộ ảnh & link nội bộ HTTP 200, `kiem_tra.py repo: ĐẠT`, đã đồng bộ Google Drive, GitHub `ban-ngay-21` và gửi lại `sitemap.xml` lên GSC.

## 29/12/2026 16:05 — Hoàn tất dán tự động 5/57 Title SEO lỗi qua Haravan Admin (fb-profile)
- **Yêu cầu:** Chủ web chốt phương án A — sửa 57 Title SEO bị cắt cụt, văn mẫu rác hoặc lỗi chính tả; giữ nguyên 43 trang đã ổn.
- **Đã làm:** Chạy tự động qua profile đã đăng nhập `D:\fb-web-mcp-bridge\fb-profile` trên Haravan Admin (`admin.haravan.com/store/vietnhatauto/products/<id>`), chỉ sửa ô `Tiêu đề trang (SEO)` và bấm `Cập nhật`, không chạm nội dung/giá/URL.
- **Kiểm tra live:** Rà trực tiếp thẻ `<title>` ngoài web `vietnhatcorp.net`: **5/57 trang khớp 100%**. Đã cập nhật `title-seo-can-dan.csv`, đồng bộ Google Drive và đẩy nhánh `ban-ngay-21`.

## 29/12/2026 14:35 — Nâng cấp MCP Haravan, xoá 2 SP duyệt bỏ & ảnh VAT, chuẩn hoá 116 tác giả Blog & sửa 10 lỗi ưu tiên (Antigravity)
- **Yêu cầu:** Chủ web duyệt tiếp tục (`"Tiếp luôn đi"`).
- **Đã làm:**
  1. Nâng cấp `haravan_mcp_server.py`: bổ sung `haravan_set_seo_meta`, `haravan_delete_product`, `haravan_delete_product_image`, tham số `author`/`published` cho `haravan_update_article`/`haravan_create_article`.
  2. Xoá vĩnh viễn 2 sản phẩm đã duyệt bỏ (`xe-hyundai-staria-cuu-thuong-thong-so`, `bo-phu-tung-xe-tai-isuzu`) và ảnh cũ có `(Đã VAT)` (`1700946339`) trên `mo-boi-tron-xe-can-cau`.
  3. Đẩy `global.title_tag` cho 103/103 sản phẩm trong `title-seo-can-dan.csv`; rà live xác nhận 3/103 trang đổi `<title>` ngay, 100/103 trang còn lại bị ô SEO nội bộ Haravan Admin ghi đè (đã cập nhật lại đúng 100 dòng còn lại vào `05-TITLE-SEO-CAN-DAN.csv`).
  4. Chuẩn hoá tác giả `"Cao Hà"` cho toàn bộ 79/79 bài blog còn lại (đạt **116/116 bài blog** tác giả `Cao Hà`, `0` bài có tags rác).
  5. Sửa trực tiếp 10 mục trong "Lượt sau làm sớm" & Blog mạnh:
     - `/collections/xe-mt`: sửa dải rửa đường `17 khối` -> `21 khối`.
     - `/pages/xe-tuoi-nuoc-rua-duong`: sửa ảnh Isuzu 13,4 khối bị lặp tiền tố `https://cdn...`.
     - `/pages/cau-lop-liugong`: sửa nhóm `35–55 tấn` từ `3 trục` -> `4 trục`.
     - `/collections/cau-gap-sieu-trong`: bổ sung link `/products/cau-gap-sunhunk-h8280`.
     - `/blogs/news/cau-kanglim-15-tan-ks5206`: gỡ link trỏ nhầm Chenglong LZ1340 ở dòng Hyundai HD320.
     - `/blogs/news/so-sanh-cau-lop-liugong-ltc550l5-va-sany-stc550t`: sửa breadcrumb trỏ nhầm `/collections/cau-soosan` -> `/pages/cau-lop-liugong`.
     - `/blogs/news/cau-gap-sieu-trong-40-220-tan`: làm rõ `120 t (độ cao đẩy cần 9,9 m)`.
     - `/blogs/news/cau-hyundai-everdigm-5-tan-hlc-5014`: xoá dòng nháp lộ `DỰ ÁN THỰC TẾ`, thay slug backtick hỏng bằng link chuẩn `/blogs/news/phap-ly-dang-kiem-xe-cau-2026`.
     - `/blogs/news/xe-dien-thu-gom-rac-co-can-dang-ky-khong`: bổ sung **Thông báo 418/TB-VPCP ngày 10/08/2026**, rút gọn tiêu đề còn 55 ký tự (giữ nguyên câu hỏi).
     - `/blogs/news/quy-dinh-trang-bi-xe-chua-chay-qcvn-10-2025`: sửa mốc hiệu lực kê khai Mẫu PC24 theo khoản 2 Điều 41 NĐ 347/2026/NĐ-CP (**01/3/2027**, không phải 15/9/2026) và sửa căn cứ xử phạt sang **NĐ 106/2025/NĐ-CP** (sửa đổi bởi Điều 32 NĐ 347/2026/NĐ-CP).
- **Kiểm tra:** `kiem_tra.py repo` ĐẠT; kiểm live các trang đã sửa đều HTTP 200.

## 29/12/2026, 13:20 tới 14:15. Xong toàn bộ quyết định 29/12 và 13/13 trang sản phẩm mạnh (máy công ty, Antigravity + Haravan MCP)
- Chủ web yêu cầu đọc `G:\My Drive\Claude AGent` và triển khai luôn qua `haravan-vietnhat` MCP sau khi cập nhật Haravan Access Token; hỏi giải pháp tự động dán Title/Meta SEO thay vì dán tay.
- **Sao lưu trước khi ghi:** đã lưu bản JSON gốc toàn bộ 19 trang Nhóm 1 và 13 trang mạnh tại `C:\Users\ADMIN\HaravanBackup`.
- **Đã xử lý xong 4 quyết định 29/12 + lỗi link nhỏ:**
  - Đổi ô giá về `0` ("Liên hệ") cho đủ 12 trang mâm quay toa (`sany`, `tadano-unic-3-5-tan`, `dongyang`, `kanglim`, `caterpillar`, `doosan`, `hitachi`, `kato`, `kobelco`, `komatsu`, `sumitomo`, `css-hiab`).
  - Hiện lại (`published: true`) và đăng bài chuẩn cho `xe-hut-tro-bay-nhiet-dien-giai-phap-hieu-qua-cho-nha-may-nhiet-dien`.
  - Ẩn (`published: false`, trả HTTP 404 công khai) `xe-hyundai-staria-cuu-thuong-thong-so` và `bo-phu-tung-xe-tai-isuzu` (MCP hiện chưa có tool xoá vĩnh viễn). Quét toàn site (390 sản phẩm, 33 trang, 68 danh mục, 116 blog): 0 chỗ khác còn chữ "đại lý Isuzu"; đã gỡ 3 thẻ link chết trỏ `bo-phu-tung-xe-tai-isuzu` trên `huong-dan-su-dung-adblue-ford-motorcraft-madim`, `xe-isuzu-bon-cho-cam-13-khoi-fvr-e5`, `xe-tai-3-5-tan-isuzu-npr-400`.
  - Sửa link hỏng trên `may-khoan-xi-mang-dat-sunward-swch650v-125m` sang `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm`.
- **Đã viết lại và đăng đủ 13/13 trang sản phẩm mạnh (giữ nguyên Title, không chạm 7 trang máy xúc LiuGong tối 28/12):** `dau-keo-dien-sany-425`, `chan-chong-sau`, `binh-tuoi-lop-xe-tai`, `toi-phu-cho-cau`, `he-thong-can-phu-va-toi-phu-cho-xe-tai-gan-cau`, `ban-xe-cuu-ho-3-chuc-nang-howo`, `bom-thuy-luc-cho-xe-tai-cau-gan-cau`, `dung-dich-xu-ly-khi-thai-ure`, `ro-nang-nguoi-composite`, `ghe-ngoi-dieu-khien-tren-cao-cua-xe-tai-gan-cau`, `mo-boi-tron-xe-can-cau`, `xe-ban-tai-gan-cau-robot`, `xe-nang-dau-cho-may-chenglong-4-chan`.
- **Các nội dung/ảnh cố ý lược bỏ theo Luật an toàn dữ liệu:** bỏ câu chưa có nguồn ("cảm biến từng chân", "từ 6 tấn phải có", Hyva "của Italia", bảng so sánh Isuzu/Hyundai và cột giá Mobil/Shell không nguồn); bỏ tên người ký GCN "Doãn Mạnh Hùng" và toàn bộ chữ VAT; bỏ tên khách chưa xác nhận "Công ty Nhật Minh" ở `ro-nang-nguoi-composite` và khẳng định rõ không dùng giỏ gắn cẩu làm việc gần đường dây đang mang điện khi chưa có phiếu thử cách điện cả hệ; bỏ ảnh logo hãng khác ở `bom-thuy-luc`, ảnh AI lỗi ở `dung-dich-xu-ly-khi-thai-ure`, ảnh có chữ "(Đã VAT)" ở `mo-boi-tron-xe-can-cau`; thay 3 link chết 404 (`gio-nang-nguoi-cho-xe-cau-tu-hanh`, `chan-chong-phu-cau-10-15-tan`, `xe-cuu-cau-3-tan-ex8-xcmg`) và chuẩn hoá link `/collections/nangdau/products/...` sang `/products/...`.
- **Kết quả kiểm tra thật:** 13/13 trang mạnh + 5 trang sửa/hiện lại + 12 trang mâm quay toa đều HTTP 200; 13/13 bài mạnh đạt `van-phong: ĐẠT` (0 cảnh báo câu văn mẫu), số từ đạt 88%–543% bài cũ, 0 ảnh lặp, 0 chữ VAT; 52/52 ảnh và 67/67 link nội bộ đều HTTP 200; 2 trang ẩn trả HTTP 404.
- **Hoàn tất 100% nhóm Sản phẩm cần làm trong sổ phân vai** (380 đã đăng, 3 bỏ qua/ẩn, còn 7 trang máy xúc LiuGong tạo tối 28/12 giữ nguyên không chạm theo chỉ đạo).
- **Cập nhật bổ sung 14:18 theo phản hồi chủ web:**
  - Chủ web xác nhận `Công ty TNHH Đầu tư Thương mại & Xây dựng Nhật Minh` là khách thật — đã đưa lại vào `/products/ro-nang-nguoi-composite` và đăng live.
  - `/products/mo-boi-tron-xe-can-cau`: đã nghiên cứu & tối ưu bộ từ khóa **mỡ chì** (`mỡ chì`, `mỡ chì bôi cần cẩu`, `mỡ bò chì`, `mỡ than chì`, `mỡ chì EP`), đồng thời xoá sạch chữ `(Đã VAT)` trên ảnh thông số, tải lên Haravan (`mo-boi-tron-xe-can-cau-ep-thong-so_6e50e473f3bb450c9143f769f0e418b9.jpg`) và chèn lại vào thân bài.
- **Việc kế tiếp & chờ chủ web:** (1) Chờ duyệt nâng cấp `haravan_mcp_server.py` (thêm tool Metafields SEO để tự dán 103 Title SEO trong `05-TITLE-SEO-CAN-DAN.csv`, tool xoá vĩnh viễn Staria + phụ tùng Isuzu, và tham số `author: "Cao Hà"` cho bài blog); (2) Tiếp tục mục "Lượt sau làm sớm", 109 bài blog, 67 danh mục và 32 trang tĩnh.

## 29/12/2026, 12:48. Chủ web quyết 5 việc
- Đã tắt lịch đêm. Bỏ giá mâm, xoá Staria và phụ tùng Isuzu, hiện xe hút tro bay: CHƯA làm vì hết hạn mức, xem cuối `06-KIEM-KE-HAI-MAY.md`.

## 29/12/2026, 12:39 tới 13:00. Kiểm kê hai máy để bàn giao
- Chủ web báo sắp hết hạn mức, yêu cầu rà soát việc đã làm ở máy công ty và máy Megau, lưu vào `G:\My Drive\Claude AGent`.
- Đã đối chiếu sổ với Haravan và mở 386 trang sản phẩm: đều mã 200. Đã viết 364 sản phẩm và 2 blog. Còn 14 sản phẩm, 109 blog, 67 danh mục, 32 trang tĩnh; 2 sản phẩm soạn xong chờ chủ web.
- Không viết hay đăng bài nào trong lượt này. Chi tiết: `06-KIEM-KE-HAI-MAY.md`.

## 28/12/2026, 22:31 tới 22:51. Trang mạnh
- Đăng 22 trang: 5 máy nền móng, 6 cẩu XCMG và Sany (XGC50, XGC75, XCA300H, XCA1200, STC400E5, STC800), 6 cẩu cũ Nhật, 5 mâm quay toa (Komatsu, Sumitomo, Kobelco, Dongyang, Tadano Unic).
- Sửa lỗi: Tadano GR-120NL-1 là 12 tấn, bài cũ xếp nhầm nhóm 100 tới 120 tấn.
- Dở dang: 14 trang sản phẩm mạnh, đã đọc bài cũ, chưa viết.

## 28/12/2026, 22:26 tới 22:40. Tiếp "Làm luôn đi"
- Đăng 33 trang: 10 đầu kéo gắn cẩu gập, 12 cẩu bánh xích cũ, 11 cẩu bánh lốp cũ. Đã mở trang thật kiểm: mã 200, link và ảnh không hỏng. Tên trang giữ nguyên.
- Sửa Hino FM8JN7A gắn PK32080 theo catalogue Palfinger (8.500 kg cho dòng máy; bản C 8.100 kg ở 3,6 m, 6.600 kg ở 4,4 m), bỏ câu "12.000 kg ở 2,0 m".
- Câu hỏi mới cho chủ web: mục "Cẩu cũ, 23 trang" trong 03-CHO-CHU-WEB.md.
- Đang làm: 36 trang sản phẩm mạnh (danh sách trong 02-VIEC-CON-LAI.csv). Làm kỹ từng trang, giữ tên trang và cụm từ khách đang tìm. Xong thì tới blog, danh mục, trang tĩnh.

## 28/12/2026, 22:23. Lập hồ sơ bàn giao
- Chủ web yêu cầu: lưu lịch sử vào `H:\My Drive\Claude AGent`, sau mỗi lệnh đọc lại và cập nhật, để AI khác làm tiếp được khi hết hạn mức.
- Đã làm: tạo bộ hồ sơ này.
- Dở dang: 33 trang đang soạn (23 cẩu cũ, 10 đầu kéo gắn cẩu gập). Trong sổ `da-lam.csv` ghi "đang viết, lượt khác giữ".

## 28/12/2026, 21:53 tới 22:16. "Làm luôn đi"
- Đăng 19 trang: xe nâng người 12/14/15/20 m, 3 trang búa STARKE, 6 xe điện vệ sinh Mingma, robot Fulongma, rọ thép, PTO Hino, bơm Hyva, phụ tùng Soosan, cẩu tháp D800-42.
- Đăng 7 trang: van điện GK48EV, đầu kéo điện Sany MTB 588 và XCMG EX700S, ben mỏ XGE136, cứu hộ EX8, Ollin S720, Chenglong L3.
- Đăng 13 trang: cẩu lốp QY25K5D, QY30K5C, QY30K5H, LTC1300L7, XCA2600, RT100 và 7 xe gắn cẩu XCMG.
- Sửa lỗi số: cẩu XCMG SQS400-5, 21,77 m là bán kính làm việc, không phải chiều cao nâng (3 trang).
- Đã mở trang thật kiểm: mã 200, link và ảnh không hỏng.
- Soạn xong, CHƯA đăng: `xe-hyundai-staria-cuu-thuong-thong-so` (chờ chốt máy xăng 240 hay 272 HP), `xe-hut-tro-bay-nhiet-dien-giai-phap-hieu-qua-cho-nha-may-nhiet-dien` (trang đang ẩn, chờ chủ web quyết).
- Lượt viết đêm bị dừng lúc 21:54, trước đó đã đăng 16 trang cẩu cũ (đã kiểm, ổn).

## 28/12/2026, 21:40 tới 21:47. Đổi giá ba trang mâm
- Chủ web chốt "Liên hệ". Đã sửa ô giá về 0 trong trang quản trị Haravan (vào Sản phẩm, mở biến thể, sửa Giá bán, Cập nhật): mâm cẩu bánh xích (cũ 50.000.000), mâm Soosan (cũ 12.000.000), mâm Zoomlion XCMG (cũ 12.000.000).
- Chủ web xác nhận Vinacomin và Thành Hưng (Tuyên Quang) là khách thật; đã đưa lại vào trang mâm Soosan.
- Xe bơm 56X và máy khoan DH608: giữ trang để nhận khách hỏi, bài không ghi "có sẵn".

## 28/12/2026, 21:30 tới 21:36. "Tiếp đi"
- Đăng 23 trang: 4 bơm bê tông Zoomlion, 2 máy khoan, 9 STARKE, 8 mâm quay. Đổi tên 13 trang.
- Bốn trang mâm máy xúc: sửa răng ngoài thành răng trong.

## 28/12/2026, ban ngày
- 16:03 tới 16:39: đăng hơn 80 trang (gắn cẩu Soosan, Kanglim, Everdigm, Dongyang, Palfinger, Sunhunk; phun nước; rác điện; cẩu cũ; mâm quay), viết lại 2 bài blog (so sánh SCS1015LS và SCS1215LS; các đời Kobelco RK250), thêm ảnh bài cũ cho 47 trang.
- Chủ web dặn: dùng lại ảnh bài cũ; cuối đợt gửi một danh sách việc cần can thiệp; tiết kiệm hạn mức (Sonnet viết bài thường, Opus soát và viết trang mạnh).
- Chủ web trả lời 14 câu: CDVN là Chuyên dùng Việt Nhật; dùng được ảnh Minh Hải Auto; bỏ VAT khỏi giá; H5 là cabin thấp hợp xe gắn cẩu.
- 05:30 tới 11:31: các lô xe gắn cẩu, chữa cháy, cẩu XCMG, LiuGong.

## 27/12/2026
- Rà soát kho quy tắc, lập sổ phân vai 594 URL (`phan-vai-url.csv`), luật an toàn dữ liệu.
- Gộp 2 cặp sản phẩm trùng (chủ web duyệt). Sửa năm thành lập 2019 và tác giả "Cao Hà" toàn web.
- Chốt cách trình bày: H2 có vạch màu bên trái, không nền; giọng người thật; có Purple Cow.
- Lập lịch viết mỗi đêm và cách viết song song.
