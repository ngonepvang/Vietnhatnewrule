---
name: mrtu-xe-tai-gan-cau-sitemap
description: Skill tổng (Pillar tổng) cụm xe tải gắn cẩu trên vietnhatcorp.net — kiến trúc 10 tầng, phân vai lại từ khoá giữa Pillar tổng, Pillar con thương hiệu, Collection, Cluster, Blog và Product; audit 199 URL; danh sách cần tạo, gộp, 301 và quyết định cần chốt. Kế thừa mrtu-v6.0-core.md và Haravan.md; điều phối các bản con 6.1, 6.2, 6.4, 6.5.
version: 1.1.0
updated: 2026-12-14
domain: https://vietnhatcorp.net
canonical_pillar: /pages/xe-tai-gan-cau
data_source: AUDI_XETAIGANCAU.zip (199 URL) + GSC 3 tháng tới 14/12/2026 + nghien-cuu-tu-khoa-xe-tai-gan-cau.md
---

# SKILL TỔNG — CỤM XE TẢI GẮN CẨU (VIETNHATCORP)

> Bản này **không thay** bản con. Nó chỉ làm 3 việc: (1) khoá kiến trúc và luật phân vai giữa các tầng; (2) ghi lại kết quả audit 199 URL; (3) liệt kê chỗ bản con đang mâu thuẫn nhau để sửa. Slug, mã model, trạng thái Product vẫn do bản con 6.x quyết định (LOAD L6 điểm 3).
> Số liệu GSC là export rút gọn 3 tháng (1.000 trang / 1.000 truy vấn), định dạng `click/impr/vị trí`. Zip chỉ có HTML trang đầu của mỗi Collection nên **không** kết luận danh sách Product đầy đủ trong Collection.
> File đi kèm: `Audit_Xe_Tai_Gan_Cau.xlsx` (11 sheet, đọc theo dõi).

---

## 0. Vai của file và ranh giới

| Việc | Do ai quyết |
| --- | --- |
| Quy tắc viết, Quality Gate | `mrtu-v6.0-core.md` |
| Trình bày HTML Haravan | `Haravan.md` |
| Slug, mã model, Product của từng hãng | Bản con 6.1 Everdigm · 6.2 Soosan · 6.4 Kanglim · 6.5 Dongyang |
| Ranh giới giữa các tầng, từ khoá đầu ngành, cụm chưa có bản con | **File này** |
| Cẩu cũ / cẩu bánh lốp–xích | 6.6 |
| Mâm quay toa, phụ tùng | 6.3 |

Cụm **chưa có bản con**: Tadano (đề xuất 6.7) · Unic (6.8) · Palfinger/Sany Palfinger (6.9) · XCMG gắn xe (6.10) · đầu kéo gắn cẩu · phụ kiện · giỏ nâng người. Trong lúc chờ, các cụm này dùng v6.0 + Haravan + file này.

---

## 1. Kiến trúc 10 tầng

```mermaid
graph TD
    P[T1 Pillar tổng: /pages/xe-tai-gan-cau] --> C[T3 Collection tổng: /collections/xe-tai-gan-cau]
    P --> PC[T2 Pillar con hãng: /pages/cau-soosan · everdigm · kanglim · dongyang · tadano · unic · gap-palfinger · tu-hanh-xcmg]
    C --> CT[T4 Collection tải trọng: 3 · 5 · 7-8 · 10-13 · 15 tấn]
    C --> CH[T5 Collection hãng]
    C --> CE[T5b Chuyên đề: đầu kéo · catalogue · phụ kiện]
    PC --> CH
    CH --> H[T7 Blog hub model cẩu]
    PC --> E[T7b Blog EEAT hãng]
    CT --> CL[T6 Cluster: giá · so sánh · tư vấn · pháp lý]
    H --> PR[T8 Product: xe nền + mã cẩu]
    CH --> PR
```

---

## 2. Ma trận phân vai từ khoá (khoá cứng)

| Tầng | URL | Được nhắm | CẤM nhắm |
| --- | --- | --- | --- |
| T1 Pillar tổng | `/pages/xe-tai-gan-cau` | xe tải gắn cẩu là gì · phân loại · cấu tạo · xe cẩu tự hành là gì | mua/giá/báo giá · tên hãng · mã model · "cách chọn" |
| T1b Pillar phân khúc nặng | `/pages/xe-tai-gan-cau-15-22-tan` | xe tải gắn cẩu 15–22 tấn · chọn xe nền 8×4 và 10×4 · phân tầng cẩu 15–16–20–22 tấn | **"xe tải gắn cẩu 15 tấn" trần** (thuộc T4 Collection) · mua/báo giá |
| T2 Pillar con hãng | `/pages/cau-<hãng>` | cẩu `<hãng>` là gì · xuất xứ / của nước nào · cách đọc mã · các dòng | mua/báo giá · tên xe nền |
| T3 Collection tổng | `/collections/xe-tai-gan-cau` | xe tải gắn cẩu (trần) · mua/bán/báo giá · xe cẩu · cẩu thùng | là gì/phân loại/cấu tạo · "bảng giá" |
| T4 Collection tải trọng | `/collections/xe-tai-gan-cau-{N}-tan` | xe tải gắn cẩu N tấn · xe cẩu (tự hành) N tấn | tên hãng · mã model · bảng giá |
| T5 Collection hãng | `/collections/<hãng>` | xe tải gắn cẩu `<hãng>` · xe cẩu `<hãng>` | mã đơn lẻ · mức tải · "là gì" |
| T6 Cluster | `/blogs/news/…` | **một** intent: giá · so sánh · tư vấn · pháp lý | từ khoá của T1–T5 |
| T7 Blog hub model | `/blogs/news/cau-<hãng>-<mã>-<N>-tan` | cẩu `<hãng>` `<mã>` · thông số · biểu đồ tải | tên xe nền làm tiêu đề chính |
| T7b Blog EEAT | `/blogs/news/cau-<hãng>-…-co-tot-khong` | có tốt không · ưu nhược điểm · độ bền | là gì · xuất xứ |
| T8 Product | `/products/…` | `{xe nền + mã}` gắn cẩu `{hãng} {mã cẩu}` | "xe cẩu N tấn" trần · "cẩu {hãng}" trần · so sánh đa hãng · pháp lý |

**Sáu luật khoá cứng chống ăn thịt (kế thừa & cập nhật 14/12/2026):**
1. **A1 — Pillar con thắng "là gì / xuất xứ".** Blog EEAT chỉ giữ "có tốt không". Sửa 6.2 (B5), 6.5 mục 5.1 (D-B1); 6.1 bỏ E5 vì blog `cau-hyundai-everdigm` đổi vai. Ngoại lệ có chủ đích: Kanglim — 6.4 giao cả "có tốt không" cho Pillar con vì chưa có blog EEAT.
2. **A2 — Từ khoá trần "xe tải gắn cẩu" thuộc Collection tổng**, không thuộc Pillar. Một số bản con (6.2 mục 7) ghi nhầm "xe tải gắn cẩu" cho Pillar.
3. **A3 — "Bảng giá" là Cluster, "báo giá" là CTA của Collection.** Collection không đặt "bảng giá/giá" trong Title/H1.
4. **A4 — Ranh giới 15 tấn vs 15–22 tấn (rút kinh nghiệm mất top 14/12/2026):** `/collections/xe-tai-gan-cau-15-tan` là **URL DUY NHẤT** sở hữu từ khoá thương mại `"xe tải gắn cẩu 15 tấn"` (giữ Title/H1 tập trung `"Xe Tải Gắn Cẩu 15 Tấn"`, không kẹp `(15–22 Tấn)` làm loãng exact-match; các Collection hãng `kanglim`, `xe-tai-gan-cau-hyundai-everdigm` không kẹp `5–15 tấn` tranh top và phải link về Collection 15T). `/pages/xe-tai-gan-cau-15-22-tan` chỉ giữ vai **T1b Pillar phân khúc nặng** (kiến thức nền 15–22T & xe nền 8×4/10×4).
5. **A5 — Luật gom 4 từ đồng nghĩa:** `xe tải gắn cẩu` = `xe cẩu tự hành` = `xe cẩu thùng` = `xe tải cẩu` là **1 thực thể duy nhất**. Cấm tạo 2 URL riêng cho 2 cách gọi cùng một tải trọng/hãng — gom hết biến thể vào Title/H2/mở bài của 1 URL chủ sở hữu.
6. **A6 — Luật anchor text sạch:** Cấm tuyệt đối đưa thuật ngữ nội bộ (`"Pillar ..."`, `"Cluster ..."`, `"Hub ..."`) vào anchor text hiển thị trên web. Anchor trỏ về URL nào phải khớp đúng vai URL đó (`xe tải gắn cẩu 15 tấn` -> Collection `/collections/xe-tai-gan-cau-15-tan`; `cẩm nang xe tải gắn cẩu 15–22 tấn` -> Pillar `/pages/xe-tai-gan-cau-15-22-tan`).

**Từ khoá thực tế khác tên trang (GSC):** người dùng gõ "xe cẩu / cẩu tự hành / cẩu thùng N tấn" nhiều hơn "xe tải gắn cẩu N tấn". Đưa các biến thể này vào Title/H2/mở bài Collection tải trọng, **không** tạo URL mới. Ví dụ: "xe cẩu tự hành 3 tấn" 153 impr (vị trí 5.6) · "xe cẩu 8 tấn" 134 · "xe cẩu tự hành 8 tấn" 101 (vị trí 10.5) · "xe cẩu 12 tấn" vị trí 2.25.

---

## 3. Tầng Pillar (T1–T2) — audit

| Slug | Tầng | Từ khoá sở hữu | CẤM | GSC | Quyết định | Việc cần làm | Ưu tiên |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/pages/xe-tai-gan-cau` | T1 Pillar tổng | xe tải gắn cẩu là gì · phân loại · cấu tạo · xe cẩu tự hành là gì | mua/giá/báo giá · tên hãng · mã model · "cách chọn" | 1/144/7.88 | Giữ + mở rộng | Mở rộng ≥ 4.000 từ (hiện ~3.6k); bỏ "& cách chọn" khỏi Title (thuộc Cluster kinh-nghiem-chon); toả ≥ 6 link xuống 8 Pillar con + Collection tải trọng + Cluster; 100 từ đầu trả lời thẳng "xe tải gắn cẩu là gì"; rà mốc năm cũ. | P1 |
| `/pages/cau-soosan` | T2 Pillar con hãng | cẩu Soosan là gì · cẩu Soosan của nước nào (xuất xứ) · cách đọc mã SCS · các dòng cẩu Soosan | mua/báo giá cẩu Soosan · tên xe nền · "có tốt không" (thuộc Blog EEAT B5) | 0/31/6.87 | Giữ + sửa | Title đang có "Bảng Giá 2026" → bỏ (giá thuộc B4 bang-gia-xe-tai-gan-cau-soosan); meta 320 ký tự (nghi nhân đôi) → viết lại 130–160 + hotline; nhận phần "xuất xứ" từ Blog B5; toả ≥ 6 link xuống toàn cụm. | P2 |
| `/pages/cau-hyundai-everdigm` | T2 Pillar con hãng | cẩu Hyundai Everdigm là gì · nguồn gốc/xuất xứ (HKTC) · các dòng HLC · cách đọc mã HLC | mua/báo giá · tên xe nền · "có tốt không" (chuyển về Blog EEAT) | 0/0/— | Giữ + sửa | Nhận toàn bộ phần "là gì / nguồn gốc / dòng HLC" từ blog cau-hyundai-everdigm (blog đổi vai EEAT). H2 có nhắc Soosan/Kanglim → kiểm tra copy-paste lẫn hãng. Chưa có trong GSC → cần nâng link nội bộ vào. | P2 |
| `/pages/cau-kanglim` | T2 Pillar con hãng | cẩu Kanglim là gì · của nước nào · cách đọc mã KS · (tạm giữ) cẩu Kanglim có tốt không | mua/báo giá cẩu Kanglim · tên xe nền | 0/42/9.6 | Giữ + cắt gọn | 5.469 từ/12 H2 — dài nhất cụm Pillar con; ngoại lệ có chủ đích theo 6.4: Pillar giữ "có tốt không" vì chưa có Blog EEAT (ưu tiên P3 tạo blog riêng rồi cắt khỏi Pillar). Rà phần "Phân nhóm tải trọng" để không trùng Cluster K6 chon-cau-kanglim-theo-tai-trong. | P2 |
| `/pages/cau-dongyang` | T2 Pillar con hãng | cẩu Dongyang là gì · xuất xứ Hàn Quốc · các dòng SS · cách đọc mã SS | mua/báo giá · tên xe nền · "có tốt không" (Blog D-B1) | 0/0/— | Giữ + sửa | Meta 320 ký tự → viết lại. Sửa 6.5 mục 5.1: D-B1 chỉ giữ "có tốt không/ưu nhược điểm"; "là gì/xuất xứ" chuyển về Pillar con này. | P2 |
| `/pages/cau-tadano` | T2 Pillar con hãng | cẩu tự hành Tadano là gì · cách đọc mã TM-ZE · các dòng 3 tấn | "cẩu bánh lốp Tadano" / GR-xxx (thuộc 6.6) · mua/báo giá | 0/21/7.48 | Giữ + giới hạn phạm vi | Khoá phạm vi = cẩu tự hành TM-ZE gắn xe tải. "Cẩu Tadano" trần bị 6.6 chiếm cho cẩu lốp cũ → phải chốt quyết định D2 (xem sheet 10). Meta 320 ký tự → viết lại. Mới 46 link ra → toả thêm xuống 5 Product Tadano. | P2 |
| `/pages/cau-unic` | T2 Pillar con hãng | cẩu Unic là gì · xuất xứ Nhật · cách đọc mã UR-V · các dòng 3–5 tấn | mua/báo giá · tên xe nền | 0/13/19.0 | Giữ + sửa | Vị trí 19.0 (13 impr) — gần như chưa được index tốt. Meta 320 ký tự → viết lại; nâng link nội bộ vào từ Collection unic và 9 Product Unic. | P3 |
| `/pages/cau-gap-palfinger` | T2 Pillar con hãng | cẩu gập Palfinger là gì · Sany Palfinger là gì · phân loại cẩu gập · cẩu thước vs cẩu gập | mua/báo giá · đầu kéo gắn cẩu (thuộc Collection dau-keo-gan-cau) | 0/0/— | Giữ + sửa | Meta 320 ký tự → viết lại. Nhận phần kiến thức dài từ Collection dau-keo-gan-cau (2.859 từ). Link ra sổ Product PK32080 / PK18500 / SPK. | P2 |
| `/pages/cau-tu-hanh-xcmg` | T2 Pillar con hãng | cẩu tự hành XCMG là gì · cách đọc mã GSQS/SQS · các dòng cẩu XCMG gắn xe | "cẩu bánh lốp XCMG" XCA/XCT/QY (ngoài cụm) · mua/báo giá | 0/0/— | Giữ + chốt slug | 3 slug cùng vai trong dữ liệu: /pages/cau-tu-hanh-xcmg (zip) · /pages/can-cau-xcmg-gan-xe-tai (Sitemap XCMG 15/10) · /pages/sieu-pham-xe-tai-gan-cau-xcmg (GSC). Khuyến nghị giữ 1 URL đang có trong zip, 301 các URL còn lại (quyết định D3). Meta 320 ký tự → viết lại. | P1 |
| `/pages/bang-gia-xe-tai-gan-cau-cap-nhat` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe tải gắn cẩu · giá xe tải gắn cẩu · giá xe cẩu tự hành | là gì/phân loại · tên hãng làm từ khoá chính | 2/104/7.4 | Chuyển vai → Cluster giá tổng | Sai vai: bảng giá = Cluster (/blogs/news/), không phải /pages/. 4.298 từ, 99 link ra, chỉ 2 click/104 impr → chi phí 301 thấp. Đề xuất: tạo /blogs/news/bang-gia-xe-tai-gan-cau, chuyển nội dung, 301 từ URL này, cập nhật link nội bộ. Phương án B (nếu không muốn 301): giữ URL nhưng ghi nhận là ngoại lệ vai. | P2 |
| `/pages/bang-gia-xe-cau-cu-cap-nhat` | Ngoài cụm (chuyển bản con khác) | (thuộc 6.6) giá xe cẩu cũ | — | 6/169/5.75 | Chuyển bản con 6.6 | 6.6 chốt Pillar giá = /pages/bang-gia-xe-cau-cu-cap-nhat-2026; zip lại có bản không hậu tố "-2026" và GSC thấy cả hai URL → cặp trùng, xử lý trong audit 6.6 (không làm ở đây). | — |

## 4. Tầng Collection (T3–T5b) — audit

| Slug | Tầng | Từ khoá sở hữu | CẤM | GSC | Quyết định | Việc cần làm | Ưu tiên |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/collections/xe-tai-gan-cau` | T3 Collection tổng | xe tải gắn cẩu (trần) · mua/bán/báo giá xe tải gắn cẩu · xe cẩu · cẩu thùng · xe cẩu công trình | là gì/phân loại/cấu tạo · "bảng giá" (Cluster giá tổng) · tên hãng/mã | 1/85/5.36 | Viết lại | <title> chỉ là "XE TẢI GẮN CẨU" (14 ký tự, chữ hoa) → đặt Title thật ≤ 70 ký tự; H1 đang chứa "Bảng giá mới nhất" → bỏ; thêm biến thể "xe cẩu tự hành", "xe cẩu thùng"; meta 192 → 130–160 + hotline; link ≥ 3 Collection tải trọng + 8 Collection hãng. Head "xe tải gắn cẩu" 166 impr / vị trí 8.2. | P1 |
| `/collections/xe-tai-gan-cau-3-tan` | T4 Collection tải trọng | xe tải gắn cẩu 3 tấn · xe cẩu tự hành 3 tấn · cẩu tự hành 3 tấn | tên hãng · mã model · "bảng giá" (→ bang-gia-xe-cau-3-tan) | 4/127/7.93 | Giữ + rút gọn | 1.338 từ (chuẩn 300–800) → rút, chuyển phần giá/chọn xe sang Cluster. Bỏ "2026" và "giá" khỏi Title (evergreen; giá thuộc Cluster). Meta 120 → 130–160 + hotline. GSC: "xe cẩu tự hành 3 tấn" 153 impr (vị trí 5.6) + "cẩu tự hành 3 tấn" 97 impr → đưa 2 biến thể này vào H2/intro. | P1 |
| `/collections/xe-tai-gan-cau-5-tan` | T4 Collection tải trọng | xe tải gắn cẩu 5 tấn (gồm 5–6 tấn) · xe cẩu tự hành 5 tấn · cẩu tự hành 5 tấn | tên hãng · mã model · "bảng giá" | 5/291/7.24 | Giữ + sửa | Title "Phân khúc phổ thông" mơ hồ → ghi rõ 5–6 tấn; meta 184 → 130–160 + hotline. Xác nhận ranh giới 6 tấn (HLC-7016 6 tấn, SS1416 6 tấn, GSQS157 6 tấn) thuộc Collection này; 7 tấn sang 7–8 tấn. | P2 |
| `/collections/xe-tai-gan-cau-7-8-tan` | T4 Collection tải trọng | xe tải gắn cẩu 8 tấn · xe cẩu 8 tấn · xe cẩu tự hành 8 tấn | tên hãng · mã model · "bảng giá" (→ bang-gia-xe-cau-8-tan) | 5/483/16.09 | Giữ + sửa | Vị trí 16.1 / 483 impr — thấp nhất nhóm. Title "chọn theo hãng cẩu & chassis" kéo intent tư vấn → thay bằng "xe tải gắn cẩu 7–8 tấn" + biến thể "xe cẩu 8 tấn". GSC: "xe cẩu 8 tấn" 134 impr, "xe cẩu tự hành 8 tấn" 101 impr (vị trí 10.5). | P1 |
| `/collections/xe-tai-gan-cau-10-13-tan` | T4 Collection tải trọng | xe tải gắn cẩu 12 tấn (10–13 tấn) · xe cẩu 12 tấn · xe cẩu thùng 12 tấn | tên hãng · mã model | 2/143/8.03 | Giữ + sửa | Title đang liệt kê "Kanglim · Hyundai · Soosan · XCMG · DY" → vi phạm luật cấm tên hãng ở Collection tải trọng, bỏ. Meta 170 → ≤ 160 + hotline. GSC: "xe cẩu 12 tấn" vị trí 2.25, "xe cẩu thùng 12 tấn" vị trí 1.86 → giữ thế mạnh, thêm biến thể "xe cẩu thùng". Có link 404 theo 6.5 (/products/12-tan-dongfeng-ss2725lb) — kiểm tra lại. | P2 |
| `/collections/xe-tai-gan-cau-15-tan` | T4 Collection tải trọng | xe tải gắn cẩu 15 tấn (mở rộng 16–22T trong nội dung) · xe cẩu 15 tấn · xe cẩu tự hành 15 tấn · xe cẩu thùng 15 tấn | tên hãng · mã model · "bảng giá" (→ gia-xe-tai-gan-cau-15-tan) · kẹp "(15–22 Tấn)" lên ngay đầu Title/H1 | 15/723/7.06 | Giữ độc quyền "15 tấn" | URL chủ lực sở hữu "xe tải gắn cẩu 15 tấn". Chứa đủ các xe 15–22T gồm `howo-8x4-cau-xcmg-gsqs500-6-20-tan` (bản 2026) và `howo-tx350-8x4-gan-cau-sunhunk-s5506-22-tan`. | P1 |
| `/collections/cau-soosan` | T5 Collection hãng | xe tải gắn cẩu Soosan · xe cẩu Soosan | mã model đơn lẻ · mức tải cụ thể · "là gì/xuất xứ" (Pillar con) | 8/236/7.25 | Giữ | 938 từ, đã chuẩn 6.2. Cắt nốt khối thương hiệu về Pillar con cau-soosan; link ≥ 3 (Product, Cluster B4, Pillar con). Meta đã có hotline. | P3 |
| `/collections/kanglim` | T5 Collection hãng | cẩu Kanglim · xe cẩu Kanglim · xe tải gắn cẩu Kanglim · cẩu tự hành Kanglim | mã KS đơn lẻ · mức tải · "là gì/xuất xứ" | 3/96/15.07 | Viết lại (theo 6.4) | 1.049 từ; vị trí 15.1 (96 impr) — thấp. Việc 6.4 đã chốt: cắt khối thương hiệu về Pillar con, sửa link sai bảng thân (đợt 0). Meta thiếu hotline. | P1 |
| `/collections/dongyang` | T5 Collection hãng | cẩu Dongyang · xe tải gắn cẩu Dongyang · xe cẩu Dongyang | mã SS đơn lẻ (dongyang ss3506…) làm Title chính | 5/365/6.04 | Giữ + sửa (theo 6.5) | Theo 6.5 mục 3/7: còn link 301 cũ và chỉ link 3/14 Product trong thân — kiểm tra lại sau khi rà. Meta thiếu hotline. Không nhắm "là gì/xuất xứ" (đã chuyển Pillar con). | P2 |
| `/collections/xe-tai-gan-cau-hyundai-everdigm` | T5 Collection hãng | xe tải gắn cẩu Hyundai Everdigm · cẩu Everdigm | mức tải cụ thể · mã HLC đơn lẻ | 8/737/6.19 | Giữ + sửa (theo 6.1 mục 3.1) | Thân không có H1 hiển thị trong vùng nội dung; bỏ số đếm cứng; thêm HLC-15026 vào bảng model. | P2 |
| `/collections/tadano` | T5 Collection hãng | (chờ chốt D2) cẩu tự hành Tadano 3 tấn  HOẶC  cẩu bánh lốp Tadano cũ | — | 1/102/11.46 | CẦN CHỐT D2 | 6.6 đã gán /collections/tadano cho "cẩu Tadano (cũ)"; nhưng Collection này đang lẫn 5 Product cẩu tự hành 3 tấn (TM-ZE) với Product cẩu bánh lốp GR-xxx. Khuyến nghị: tách — /collections/tadano giữ cho cẩu lốp cũ (6.6), tạo /collections/xe-tai-gan-cau-tadano cho TM-ZE. Title hiện "Cẩu TADANO" (10 ký tự), 253 từ, 0 link, meta 285. | P1 |
| `/collections/unic` | T5 Collection hãng | xe tải gắn cẩu Unic · cẩu Unic 3 tấn | mã UR-V đơn lẻ | 0/64/11.45 | Viết lại | 198 từ, 0 link, meta 316 ký tự, Title chỉ "UNIC". Viết lại đạt chuẩn Collection hãng (300–800 từ, ≥ 3 link): 9 Product + Pillar con cau-unic. | P2 |
| `/collections/palfinger` | T5 Collection hãng | xe tải gắn cẩu Palfinger · xe cẩu Palfinger · cẩu gập Palfinger (thương mại) | "là gì/phân loại" (Pillar con) · "đầu kéo gắn cẩu" trần (dau-keo-gan-cau) | 0/69/11.45 | Viết lại | 0 từ nội dung, meta rỗng, H1 rỗng, Title "PALFINGER" — trang rỗng nhưng có 69 impr/vị trí 11.5. Viết mới 300–800 từ. 7/10 Product trùng với dau-keo-gan-cau → phân vai: palfinger = hãng cẩu; dau-keo = loại xe nền. | P1 |
| `/collections/sany-palfinger` | T5 Collection hãng | cẩu Sany Palfinger (thương mại) | thông số/kiến thức dài (Pillar con cau-gap-palfinger) | 2/191/7.5 | Giữ + rút gọn hoặc gộp | Chỉ 2 Product (SPK32080C Dongfeng, SPK8500B JAC) nhưng 9 H2 / 742 từ kiểu bài kiến thức, 0 link, meta 169. Phương án: gộp về /collections/palfinger (301) hoặc giữ nhưng viết lại đúng vai Collection. Khuyến nghị gộp — quyết định D4. | P2 |
| `/collections/cau-tu-hanh-xcmg` | T5 Collection hãng | xe tải gắn cẩu XCMG · cẩu tự hành XCMG gắn xe | "cẩu bánh lốp XCMG" · mã XCA/XCT/QY | 0/0/— | Viết lại | 306 từ, meta 320 ký tự, Title 16 ký tự. Đối chiếu Sitemap XCMG: trước đây dự kiến /collections/xcmg (lẫn máy công trình) — nên giữ Collection này làm Collection hãng cẩu gắn xe, tách khỏi XCMG cẩu bánh lốp. | P1 |
| `/collections/dau-keo-gan-cau` | T5b Collection chuyên đề | đầu kéo gắn cẩu · xe đầu kéo gắn cẩu | "là gì/cách chọn đầu kéo" (→ Cluster huong-dan-chon…palfinger) · tên hãng cẩu | 1/53/5.26 | Viết lại (rút gọn) | 2.859 từ / 11 H2 — hoạt động như Pillar. Rút về 300–800 từ; chuyển phần kiến thức sang Cluster huong-dan-chon-xe-tai-gan-cau-palfinger-2026 / Pillar con Palfinger. Title chỉ "ĐẦU KÉO GẮN CẨU"; meta 317. GSC: "đầu kéo gắn cẩu" vị trí 4.2; "xe đầu kéo gắn cẩu" vị trí 2.4. | P1 |
| `/collections/hyva` | Ngoài cụm (chuyển bản con khác) | (không thuộc xe tải gắn cẩu) PTO / bơm ben Hyva | — | 0/47/9.89 | Chuyển nhóm Phụ kiện | Collection 1 Product (PTO Hyva Isuzu), 625 từ, Title "HYVA", meta 312. Hyva là hãng thuỷ lực → gộp vào Collection phụ kiện (D5) hoặc chuyển 6.3. | P3 |
| `/collections/catalogue-xe-chuyen-dung-xe-cau` | T5b Collection chuyên đề | catalogue xe cẩu · catalogue xe chuyên dụng | thông số model cụ thể | 66/956/6.1 | Giữ | 66 click / 956 impr (vị trí 6.1) — giữ. Meta 161 + chưa có hotline. Trùng ý với /pages/catalog-san-pham (24 click, thấy trong GSC, ngoài zip) → phân vai hoặc 301 (D6). | P3 |

## 5. Tầng Blog / Cluster (T6–T7b) — audit

| Slug | Tầng | Từ khoá sở hữu | Bản con | GSC | Quyết định | Việc cần làm | Ưu tiên |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/blogs/news/ban-xe-cau-banh-lop-cu-25-4000-tan-toan-quoc` | Ngoài cụm (chuyển bản con khác) | (6.6) chọn cẩu lốp cũ theo tải trọng | 6.6 | 4/210/7.1 | Chuyển bản con 6.6 | Slug "25-4000" lệch Title "25 đến 500". Theo 6.6: đổi vai thành Cluster, bỏ "Bán" khỏi Title. Không xử lý ở SKILL này. | — |
| `/blogs/news/bang-gia-xe-cau-5-tan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe cẩu 5 tấn · giá xe cẩu 5 tấn | SKILL tổng | 0/0/— | Giữ + sửa | Title 73 ký tự (>70) và đang ôm "So sánh HLC-5014, SCS524, KS1056" → bỏ phần so sánh (intent khác). Meta 319 ký tự → 130–160 + hotline. Chưa có dữ liệu GSC. | P2 |
| `/blogs/news/bang-gia-xe-cau-8-tan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe cẩu 8 tấn · giá xe cẩu tự hành 8 tấn | SKILL tổng | 43/1858/7.82 | Giữ | 43 click / 1.858 impr (vị trí 7.8, CTR 2.3%) — nâng CTR bằng Title/Meta. GSC: "giá xe cẩu tự hành 8 tấn" 103 impr (vị trí 5.5), "giá xe cẩu 8 tấn" 64 impr. | P3 |
| `/blogs/news/bang-gia-xe-cau-dongyang-2026` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | giá xe cẩu Dongyang · bảng giá xe tải gắn cẩu Dongyang | 6.5 (D-B2) | 0/0/— | Giữ + sửa | Slug có năm (hợp lệ cho bài giá) nhưng không để năm trong Title. Rà lỗi cũ theo 6.5: H2/tag lẫn Soosan–Kanglim, link xuống 14 Product Dongyang. | P3 |
| `/blogs/news/bang-gia-xe-tai-gan-cau-hyundai-everdigm` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | giá xe tải gắn cẩu Everdigm | 6.1 | 7/96/4.74 | Giữ | 7 click / 96 impr (vị trí 4.7, CTR 7.3%) — hiệu quả tốt trên lượng nhỏ. | P3 |
| `/blogs/news/bang-gia-xe-tai-gan-cau-kanglim` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | giá cẩu Kanglim · bảng giá xe tải gắn cẩu Kanglim | 6.4 (K3) | 0/0/— | Giữ + sửa | Meta 320 ký tự → viết lại. Chưa có dữ liệu GSC → cần theo dõi sau khi sửa. | P2 |
| `/blogs/news/bang-gia-xe-tai-gan-cau-soosan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | giá xe cẩu Soosan · bảng giá xe tải gắn cẩu Soosan | 6.2 (B4) | 0/0/— | Giữ | Chưa có dữ liệu GSC (bài mới). | P3 |
| `/blogs/news/bieu-do-tai-cau-dongyang` | T7 Blog hub model | biểu đồ tải cẩu Dongyang · cách đọc bảng tải | 6.5 (D-B3) | 0/0/— | Giữ | Bổ sung bảng tải thực SS1416/SS1926/SS2036/SS2037/SS2725LB/SS3506 theo 6.5. | P3 |
| `/blogs/news/cau-8-tan-7-dot-hyundai-everdigm-hlc-8027` | T7 Blog hub model | cẩu Everdigm HLC-8027 · cẩu 8 tấn 7 đốt | 6.1 | 10/97/4.05 | Giữ | CTR 10.3% (10 click / 97 impr, vị trí 4.05) — chất lượng tốt. Chưa có Product nào dùng HLC-8027 → bài đang đứng riêng. | P3 |
| `/blogs/news/cau-dongyang-co-tot-khong` | T7b Blog EEAT hãng | cẩu Dongyang có tốt không · ưu nhược điểm · độ bền | 6.5 (D-B1) | 7/212/4.43 | Giữ + thu hẹp vai | Bỏ "là gì / xuất xứ" (chuyển Pillar con). H2 nhắc Soosan/Kanglim → kiểm tra có lẫn copy-paste không. 7 click / 212 impr (vị trí 4.4). | P2 |
| `/blogs/news/cau-dongyang-ss3506-15-tan` | T7 Blog hub model | cẩu Dongyang SS3506 · SS3506 15 tấn | 6.5 (D-B5) | 1/4/3.5 | Giữ | Đã live (D-B5). Theo 6.5 cần 301 từ trai-nghiem-dongyang-15-tan về đây. Mới 4 impr — nâng link nội bộ từ 4 Product SS3506. | P3 |
| `/blogs/news/cau-hyundai-everdigm-5-tan-hlc-5014` | T7 Blog hub model | cẩu Everdigm HLC-5014 · so sánh xe nền HLC-5014 | 6.1 | 0/10/19.7 | Giữ | 3.387 từ. Title ghi "So sánh xe nền" — đúng vai hub model; 6 Product HLC-5014 phải link về đây. | P3 |
| `/blogs/news/cau-hyundai-everdigm` | T7b Blog EEAT hãng | cẩu Everdigm có tốt không · ưu nhược điểm | 6.1 | 2/91/11.81 | Đổi vai → EEAT (thay E5) | Đang trùng Pillar con (cùng "là gì / nguồn gốc / dòng HLC"). Đổi vai thay vì tạo E5 mới: retitle "cẩu Hyundai Everdigm có tốt không", chuyển phần giới thiệu sang Pillar con. Chỉ 1 link vào. | P2 |
| `/blogs/news/cau-kanglim-15-tan-ks5206` | T7 Blog hub model | cẩu Kanglim KS5206 · cẩu Kanglim 15 tấn | 6.4 (K2) | 19/610/6.1 | Giữ (chốt slug) | 19 click / 610 impr (vị trí 6.1) — blog Kanglim mạnh nhất. Slug live = cau-kanglim-15-tan-ks5206, Map 6.4 ghi cau-kanglim-ks5206-15-tan → sửa Map, KHÔNG đổi URL live. | P1 |
| `/blogs/news/cau-kanglim-ks2056t-s-8-tan` | T7 Blog hub model | cẩu Kanglim KS2056T-S · cẩu Kanglim 8 tấn | 6.4 (K7) | 0/35/5.46 | Giữ | 4 Product dùng KS2056T-S. Đã live — cập nhật Map 6.4 (K7 hết trạng thái "cần tạo"). | P3 |
| `/blogs/news/cau-kanglim-ks2825-12-tan` | T7 Blog hub model | cẩu Kanglim KS2825 · cẩu Kanglim 12 tấn | 6.4 (K1) | 1/11/6.27 | Giữ | 4 Product dùng KS2825. Đã live — cập nhật Map 6.4. | P3 |
| `/blogs/news/cau-kanglim-ks3105-13-tan` | T7 Blog hub model | cẩu Kanglim KS3105 · 13 tấn | 6.4 | 4/18/3.83 | Giữ (cập nhật Map) | Map 6.4 ghi "chưa mở hub KS3105 vì chỉ 1 Product" — nay đã có hub live và 2 Product (dongfeng-4-chan, howo-tx350) → cập nhật Map. Meta 319 ký tự → viết lại. | P3 |
| `/blogs/news/cau-soosan-cua-nuoc-nao-co-tot-khong` | T7b Blog EEAT hãng | cẩu Soosan có tốt không · ưu nhược điểm · độ bền | 6.2 (B5) | 0/0/— | Giữ + retitle | Title đang "của nước nào" → chuyển "xuất xứ" về Pillar con cau-soosan; giữ slug live. Chưa có GSC. Chỉ 2 link vào. | P2 |
| `/blogs/news/cau-soosan-scs1516s-15-tan` | T7 Blog hub model | cẩu Soosan SCS1516S · 15 tấn | 6.2 (B3) | 0/0/— | Giữ | 4 Product dùng SCS1516S. | P3 |
| `/blogs/news/cau-soosan-scs746l-8-tan` | T7 Blog hub model | cẩu Soosan SCS746L · 8 tấn 6 đốt | 6.2 (B1) | 0/0/— | Giữ + sửa | Title 71 ký tự (>70). 5 Product dùng SCS746L. | P3 |
| `/blogs/news/chon-cau-kanglim-theo-tai-trong` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | chọn cẩu Kanglim theo tải trọng | 6.4 (K6) | 0/47/6.02 | Giữ | 3.023 từ; không nhắm "kinh nghiệm chọn xe tải gắn cẩu" trần (thuộc kinh-nghiem-chon-xe-tai-gan-cau). | P3 |
| `/blogs/news/chon-xe-nen-gan-cau-kanglim` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | chọn xe nền gắn cẩu Kanglim | 6.4 (K9) | 0/0/— | Giữ + đối chiếu B6 | 6.4 yêu cầu đối chiếu với B6 (chọn theo số chân). Nếu trùng trục xe nền → gộp thành 1 bài dùng chung. | P3 |
| `/blogs/news/chon-xe-tai-gan-cau-theo-so-chan-6x2-6x4-8x4` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | chọn xe tải gắn cẩu theo số chân 6x2 6x4 8x4 | 6.2 (B6) | 0/0/— | Giữ | Chưa có GSC. Đã live. | P3 |
| `/blogs/news/danh-sach-xe-cau-banh-lop-banh-xich-vietnhatcorp` | Ngoài cụm (chuyển bản con khác) | (6.6) Pillar đa hãng cẩu lốp + xích | 6.6 | 46/3440/7.18 | Chuyển bản con 6.6 | 3.440 impr / vị trí 7.2 nhưng 0 link vào từ nội dung → cơ hội lớn, xử lý ở 6.6. | — |
| `/blogs/news/gia-xe-tai-gan-cau-15-tan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe tải gắn cẩu 15 tấn · giá xe cẩu 15 tấn | SKILL tổng | 4/121/10.45 | Giữ + sửa | Meta 106 ký tự (<130) và thiếu hotline. Vị trí 10.5 / 121 impr. Chỉ 4 link vào. | P2 |
| `/blogs/news/huong-dan-chon-xe-tai-gan-cau-palfinger-2026` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | chọn xe tải và đầu kéo gắn cẩu gập Palfinger | SKILL tổng | 2/55/5.67 | Giữ + mở vai | Slug có năm nhưng nội dung evergreen → giữ slug (đã index, vị trí 5.7). Nhận phần kiến thức đầu kéo cắt từ Collection dau-keo-gan-cau. | P2 |
| `/blogs/news/huong-dan-mua-gio-nang-nguoi-lap-xe-tai-cau` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | giỏ nâng người gắn xe cẩu · hướng dẫn mua giỏ nâng người | SKILL tổng | 51/1207/5.49 | Giữ | 51 click / 1.207 impr (vị trí 5.5) — Cluster ngoài hãng mạnh nhất. Meta chưa có hotline. Chỉ 3 link vào → nâng. Link tới /blogs/news/phap-ly-dang-kiem-ro-nang-nguoi-qcvn chưa thấy trong zip. | P1 |
| `/blogs/news/kanglim-ks1256g-ii-6-tan` | T7 Blog hub model | cẩu Kanglim KS1256G-II · thông số | 6.4 | 2/70/6.03 | Giữ + chuẩn hoá số | Tải nâng ghi lệch: bài nói 6,6 tấn nhưng Product ghi 7 tấn → cần chốt 1 nhãn theo catalogue (xem conflict C12). | P2 |
| `/blogs/news/kinh-nghiem-chon-xe-tai-gan-cau` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | kinh nghiệm chọn xe tải gắn cẩu · cách chọn xe tải gắn cẩu | SKILL tổng | 4/38/4.68 | Giữ | 12 H2 / 2.159 từ. Trở thành chủ sở hữu duy nhất của "cách chọn" sau khi Pillar bỏ cụm này. | P3 |
| `/blogs/news/phap-ly-dang-kiem-xe-cau-2026` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | đăng kiểm xe tải gắn cẩu · QCVN 09:2024 · pháp lý xe gắn cẩu | 6.0 / dùng chung | 63/1380/4.16 | Giữ (retitle phân ranh) | 63 click / 1.380 impr (vị trí 4.2); 92 link nội bộ trỏ vào. Thêm cụm "xe tải gắn cẩu" vào Title để phân ranh với bài cẩu chuyên dùng. Meta chưa có hotline. | P1 |
| `/blogs/news/phap-ly-dang-kiem-xe-cau-chuyen-dung` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | đăng kiểm cẩu bánh lốp/xe máy chuyên dùng · hồ sơ · chu kỳ | 6.6 | 69/2261/4.31 | Retitle phân ranh (6.6) | 69 click / 2.261 impr (vị trí 4.3) — cao nhất cụm. Title "xe cẩu chuyên dùng" quá giống bài -2026 → đổi sang "cẩu bánh lốp / xe máy chuyên dùng". Hai bài KHÔNG gộp: khác đối tượng pháp lý (6.6 mục 2). | P1 |
| `/blogs/news/so-sanh-cau-15-tan-everdigm-kanglim-dy-soosan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh cẩu 15 tấn (HLC-15026, KS5206, SS3506, SCS1516S) | dùng chung | 0/15/8.0 | Giữ | 13 link vào — tốt. Chỉ 15 impr. | P3 |
| `/blogs/news/so-sanh-cau-kanglim-ks2825-va-ks5206` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh KS2825 và KS5206 | 6.4 (K4) | 0/8/11.38 | Giữ | Đã live. | P3 |
| `/blogs/news/so-sanh-cau-soosan-scs1015ls-va-scs1215ls` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh SCS1015LS và SCS1215LS | 6.2 (B2) | 0/0/— | Giữ | Meta không có hotline. | P3 |
| `/blogs/news/so-sanh-cau-tu-hanh` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh cẩu tự hành Everdigm–Kanglim–Soosan–Dongyang | dùng chung | 0/11/8.09 | Giữ | 30 link vào. Là bài master so sánh hãng; bài 15 tấn so sánh theo model. | P3 |
| `/blogs/news/tong-quan-cac-doi-xe-cau-kato-25-tan` | Ngoài cụm (chuyển bản con khác) | (6.6) các đời Kato 25 tấn | 6.6 | 16/1394/7.23 | Chuyển bản con 6.6 | 1.394 impr / vị trí 7.2; meta 237 ký tự. Xử lý ở 6.6. | — |
| `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | xe tải gắn cẩu có khoan · Everdigm HLC-7016 & HLC-8026 | 6.1 | 3/165/4.69 | Giữ | Vị trí 4.7 / 165 impr. | P3 |
| `/blogs/news/xe-tai-gan-cau-cu-co-nen-dau-tu` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | xe tải gắn cẩu cũ có nên đầu tư · thuê hay mua | SKILL tổng / 6.6 (ranh giới) | 0/12/7.42 | Giữ + sửa (chờ D1) | Title 73 ký tự; 0 link vào; chỉ 12 impr. Ranh giới "xe tải gắn cẩu cũ" giữa LOAD và 6.6 chưa thống nhất (quyết định D1). | P2 |

## 6. Tầng Product (T8)

**Phạm vi:** 132 Product trong zip → **101** xe tải gắn cẩu (thuộc cụm này) · 6 phụ kiện/phụ tùng · 24 cẩu bánh lốp/xích · 1 xe nâng người. 25 Product cuối chuyển bản con khác.

| Hãng cẩu | Số Product trong zip | Bản con |
| --- | --- | --- |
| Kanglim | 17 | 6.4 |
| Soosan | 15 | 6.2 |
| Dongyang | 14 | 6.5 |
| Everdigm | 14 | 6.1 |
| Palfinger | 13 | chưa có (6.9) |
| Unic | 8 | chưa có (6.8) |
| Khác | 7 | — |
| XCMG xe tải | 5 | chưa có (6.10) |
| Tadano | 4 | chưa có (6.7) |
| Z-Ton | 2 | chưa có |
| Taekang | 2 | chưa có |

**Luật Product (áp cho mọi hãng):**
- **Giữ 100% URL đang live** (đã có index/thứ hạng). Không đổi slug để cho đẹp.
- Title theo mẫu `{xe nền} gắn cẩu {hãng} {mã cẩu} {N tấn}`. Không mở Title bằng "Xe cẩu N tấn" (từ khoá của Collection tải trọng).
- Khi ≥ 3 Product dùng chung một mã cẩu: tách góc kể theo xe nền (≥ 4 điểm khác theo v6.0 mục 6.2) và link về Blog hub của mã đó.
- Giá phải là số thật. Sheet `4_Product` ghi từng dòng.

**Lỗi kỹ thuật toàn cụm (đếm từ 199 URL):**

| Lỗi | Số lượng |
| --- | --- |
| Product xe tải gắn cẩu có giá = 0 | 48 / 101 |
| Meta thiếu hotline `0918 666 480` | 83 / 199 |
| Meta > 160 ký tự (nhiều trang 319–320 ký tự, nghi nhân đôi) | 78 / 199 |
| Meta < 130 ký tự | 8 / 199 |
| Title > 70 ký tự | 11 / 199 |
| Orphan (0 link vào trong zip) | 16 / 199 |
| Product mở Title bằng "Xe cẩu N tấn" | 4 |
| HTML > 250 KB | 3 (cao nhất `xe-cau-6-tan-xcmg-gsqs157`, 601 KB) |

---

## 7. Registry từ khoá — mỗi cụm một URL sở hữu

Bản đầy đủ có GSC và cột "CẤM nhắm" ở sheet `2_Registry_TuKhoa`. Rút gọn các dòng quan trọng:

| Từ khoá | Tầng | URL sở hữu | Trạng thái |
| --- | --- | --- | --- |
| xe tải gắn cẩu là gì | T1 Pillar tổng | `/pages/xe-tai-gan-cau` | Giữ + mở rộng |
| phân loại xe tải gắn cẩu | T1 Pillar tổng | `/pages/xe-tai-gan-cau` | Giữ |
| cấu tạo xe tải gắn cẩu | T1 Pillar tổng | `/pages/xe-tai-gan-cau` | Giữ |
| xe tải gắn cẩu (trần) | T3 Collection tổng | `/collections/xe-tai-gan-cau` | Viết lại |
| mua xe tải gắn cẩu | T3 Collection tổng | `/collections/xe-tai-gan-cau` | Viết lại |
| bảng giá xe tải gắn cẩu | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/bang-gia-xe-tai-gan-cau` | Chuyển vai (CẦN TẠO ← 301 từ /pages/bang-gia-xe-tai-gan-cau-cap-nhat) |
| kinh nghiệm chọn xe tải gắn cẩu | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/kinh-nghiem-chon-xe-tai-gan-cau` | Giữ |
| chọn xe tải gắn cẩu theo số chân | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/chon-xe-tai-gan-cau-theo-so-chan-6x2-6x4-8x4` | Giữ |
| đăng kiểm xe tải gắn cẩu | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/phap-ly-dang-kiem-xe-cau-2026` | Giữ (retitle phân ranh) |
| đăng kiểm cẩu bánh lốp / xe máy chuyên dùng | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/phap-ly-dang-kiem-xe-cau-chuyen-dung` | Retitle (6.6) |
| so sánh cẩu tự hành các hãng | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/so-sanh-cau-tu-hanh` | Giữ |
| so sánh cẩu 15 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/so-sanh-cau-15-tan-everdigm-kanglim-dy-soosan` | Giữ |
| xe tải gắn cẩu cũ | CẦN CHỐT (D1) | `CẦN CHỐT: /collections/cau-cu (6.6) hoặc hub mới` | CẦN CHỐT |
| xe tải gắn cẩu cũ có nên đầu tư | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/xe-tai-gan-cau-cu-co-nen-dau-tu` | Giữ + sửa |
| đầu kéo gắn cẩu | T5b Collection chuyên đề | `/collections/dau-keo-gan-cau` | Viết lại (rút gọn) |
| chọn đầu kéo / xe tải gắn cẩu gập Palfinger | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/huong-dan-chon-xe-tai-gan-cau-palfinger-2026` | Giữ + mở vai |
| giỏ nâng người gắn xe cẩu | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/huong-dan-mua-gio-nang-nguoi-lap-xe-tai-cau` | Giữ |
| pháp lý / đăng kiểm rổ nâng người (QCVN) | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/phap-ly-dang-kiem-ro-nang-nguoi-qcvn` | KIỂM TRA live (link 5 nơi trỏ tới, chưa thấy trong zip) |
| xe tải gắn cẩu có khoan | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/xe-tai-gan-cau-co-khoan-hyundai-everdigm` | Giữ |
| xe bán tải gắn cẩu robot | T8 Product | `/products/xe-ban-tai-gan-cau-robot` | Giữ |
| catalogue xe cẩu / xe chuyên dụng | T5b Collection chuyên đề | `/collections/catalogue-xe-chuyen-dung-xe-cau` | Giữ |
| phụ kiện xe tải gắn cẩu | T5b Collection chuyên đề | `/collections/phu-kien-xe-tai-gan-cau` | CẦN TẠO / KIỂM TRA (D5) |
| xe tải gắn cẩu 3 tấn | T4 Collection tải trọng | `/collections/xe-tai-gan-cau-3-tan` | Giữ + rút gọn |
| xe tải gắn cẩu 5–6 tấn | T4 Collection tải trọng | `/collections/xe-tai-gan-cau-5-tan` | Giữ + sửa |
| xe tải gắn cẩu 7–8 tấn | T4 Collection tải trọng | `/collections/xe-tai-gan-cau-7-8-tan` | Giữ + sửa |
| xe tải gắn cẩu 10–13 tấn (12 tấn) | T4 Collection tải trọng | `/collections/xe-tai-gan-cau-10-13-tan` | Giữ + sửa |
| xe tải gắn cẩu 15–20 tấn | T4 Collection tải trọng | `/collections/xe-tai-gan-cau-15-tan` | Giữ + sửa |
| bảng giá xe cẩu 3 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/bang-gia-xe-cau-3-tan` | CẦN TẠO |
| bảng giá xe cẩu 5–6 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/bang-gia-xe-cau-5-tan` | Giữ + sửa |
| bảng giá xe cẩu 8 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/bang-gia-xe-cau-8-tan` | Giữ |
| bảng giá xe cẩu 12 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/gia-cau-12-tan` | KIỂM TRA (live, ngoài zip: 56 click / 2.567 impr) |
| bảng giá xe cẩu 15 tấn | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/gia-xe-tai-gan-cau-15-tan` | Giữ + sửa |
| so sánh cẩu Soosan và Kanglim | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/so-sanh-cau-soosan-va-kanglim` | CẦN TẠO (6.4 K8) |
| so sánh cẩu Soosan và Hyundai Everdigm | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | `/blogs/news/so-sanh-cau-soosan-va-hyundai-everdigm` | CẦN TẠO (6.1 E4) |
| cẩu Soosan SCS524 / SCS525 5 tấn | T7 Blog hub model | `/blogs/news/cau-soosan-scs524-scs525-5-tan` | CẦN TẠO (đề xuất mới) |
| cẩu Everdigm HLC-8016 8 tấn | T7 Blog hub model | `/blogs/news/cau-hyundai-everdigm-hlc-8016-8-tan` | CẦN TẠO (6.1 E2) |
| cẩu Everdigm HLC-12015 12 tấn | T7 Blog hub model | `/blogs/news/cau-hyundai-everdigm-hlc-12015-12-tan` | CẦN TẠO (6.1 E3) |
| cẩu Everdigm HLC-12015 ACE vs HLC-15026 | T7 Blog hub model | `/blogs/news/cau-everdigm-15-tan-hlc-12015-ace-va-hlc-15026` | CẦN TẠO (6.1 E1 — chờ tầm với/chiều cao nâng HLC-15026) |
| cẩu Dongyang SS2036 & SS2037 8 tấn | T7 Blog hub model | `/blogs/news/cau-dongyang-ss2036-va-ss2037-8-tan` | CẦN TẠO (6.5 D-B6) — đã có 6 link nội bộ trỏ tới |
| cẩu Dongyang SS2725LB 12 tấn | T7 Blog hub model | `/blogs/news/cau-dongyang-ss2725lb-12-tan` | CẦN TẠO (6.5 D-B7) — đã có 4 link trỏ tới |
| cẩu Dongyang SS1416 & SS1926 | T7 Blog hub model | `/blogs/news/cau-dongyang-tam-trung-ss1416-ss1926` | CẦN TẠO (6.5 D-B8) — đã có 3 link trỏ tới |
| cẩu Palfinger PK32080 / PK32080C 12 tấn | T7 Blog hub model | `/blogs/news/cau-palfinger-pk32080-12-tan` | CẦN TẠO (đề xuất mới) |
| cẩu Palfinger PK18500 / SPK18500 8 tấn | T7 Blog hub model | `/blogs/news/cau-palfinger-pk18500-8-tan` | CẦN TẠO (đề xuất mới) |
| cẩu Unic UR-V343/344/345/375 3 tấn | T7 Blog hub model | `/blogs/news/cau-unic-ur-v344-v345-v375-3-tan` | CẦN TẠO (đề xuất mới) |
| cẩu Tadano TM-ZE304 / TM-ZE306 3 tấn | T7 Blog hub model | `/blogs/news/cau-tadano-tm-ze304-3-tan` | CẦN TẠO (đề xuất mới) |
| cẩu XCMG GSQS/SQS gắn xe tải | T7 Blog hub model | `/blogs/news/cau-xcmg-gsqs-sqs-gan-xe-tai` | CẦN TẠO (đối chiếu Sitemap XCMG) |

---

## 8. Xung đột đang ăn thịt từ khoá

| Mã | Từ khoá | Mức | URL tranh nhau | Cách xử lý |
| --- | --- | --- | --- | --- |
| C01 | "cẩu <hãng> là gì / xuất xứ / của nước nào" | Cao | Pillar con /pages/cau-<hãng> ↔ Blog EEAT: cau-soosan-cua-nuoc-nao-co-tot-khong (B5) · cau-dongyang-co-tot-khong (D-B1) · cau-hyundai-everdigm | Pillar con sở hữu "là gì / xuất xứ / mã / dòng". Blog EEAT chỉ sở hữu "có tốt không / ưu nhược điểm / độ bền". Retitle 3 blog; blog cau-hyundai-everdigm đổi vai EEAT (thay E5). Sửa 6.2 (B5), 6.5 mục 5.1 (D-B1), 6.1 (E5). |
| C02 | "xe tải gắn cẩu" (từ khoá trần) | Cao | Collection tổng ↔ Pillar tổng (Title "…Phân loại & cách chọn") | Collection tổng sở hữu từ khoá trần (thương mại); Pillar chỉ "là gì / phân loại / cấu tạo". Đặt Title thật cho Collection (hiện chỉ "XE TẢI GẮN CẨU"). |
| C03 | "cách chọn xe tải gắn cẩu" | Trung bình | Pillar tổng (Title) ↔ Cluster kinh-nghiem-chon-xe-tai-gan-cau ↔ Collection 7–8 tấn (Title "chọn theo hãng cẩu & chassis") ↔ Collection 3 tấn ("Chọn xe, giá & model") | Chỉ Cluster kinh-nghiem-chon giữ "cách chọn". Gỡ cụm này khỏi Title Pillar + Collection. |
| C04 | "bảng giá xe tải gắn cẩu" | Cao | /pages/bang-gia-xe-tai-gan-cau-cap-nhat (sai vai) ↔ Collection tổng (H1 "Bảng giá mới nhất") ↔ Collection 3 tấn / 15 tấn (Title có "giá", "báo giá 2026") | "Bảng giá / giá …" → Cluster giá (/blogs/news/). Collection chỉ "mua / báo giá" dạng CTA. Chuyển /pages/ → /blogs/news/bang-gia-xe-tai-gan-cau + 301. |
| C05 | "đăng kiểm xe cẩu" | Cao | phap-ly-dang-kiem-xe-cau-2026 (63 click) ↔ phap-ly-dang-kiem-xe-cau-chuyen-dung (69 click) — cả hai vị trí ~4.2 | Không gộp (đối tượng pháp lý khác: xe cơ giới QCVN 09:2024 vs xe máy chuyên dùng — 6.6). Retitle phân ranh + link chéo "bạn đang tìm bài nào". |
| C06 | "bảng giá xe cẩu 5 tấn" vs "so sánh HLC-5014, SCS524, KS1056" | Trung bình | bang-gia-xe-cau-5-tan (Title ôm cả giá lẫn so sánh) ↔ Collection 5 tấn ↔ blog hub HLC-5014 | Bài giá chỉ giá; so sánh model thuộc hub model. Rút Title ≤ 70. |
| C07 | "so sánh cẩu tự hành" / "so sánh cẩu 15 tấn" | Thấp | so-sanh-cau-tu-hanh ↔ so-sanh-cau-15-tan-everdigm-kanglim-dy-soosan (cùng 4 hãng) | Bài master = so sánh HÃNG; bài 15 tấn = so sánh MODEL (HLC-15026/KS5206/SS3506/SCS1516S). Không lặp bảng. |
| C08 | Palfinger: hãng cẩu vs đầu kéo | Cao | Collection palfinger (0 từ) ↔ dau-keo-gan-cau (2.859 từ; 7/10 Product trùng) ↔ sany-palfinger ↔ Pillar con cau-gap-palfinger ↔ Cluster huong-dan-chon…palfinger-2026 | palfinger = hãng cẩu (thương mại); dau-keo = loại xe nền (thương mại, ngắn); kiến thức → Pillar con + Cluster. Gộp sany-palfinger vào palfinger (D4). |
| C09 | "cẩu Tadano" | Cao | /collections/tadano (6.6: cẩu Tadano cũ) ↔ cẩu tự hành Tadano 3 tấn ↔ Pillar con cau-tadano ↔ Product cẩu lốp GR-xxx | Tách theo loại: /collections/tadano = cẩu lốp cũ (6.6); tạo /collections/xe-tai-gan-cau-tadano cho TM-ZE; Pillar con khoá phạm vi "cẩu tự hành". |
| C10 | XCMG: 3 slug Pillar | Cao | /pages/cau-tu-hanh-xcmg (zip) · /pages/can-cau-xcmg-gan-xe-tai (Sitemap XCMG 15/10) · /pages/sieu-pham-xe-tai-gan-cau-xcmg (GSC) · /blogs/news/bang-gia-cau-xcmg (419 click, ngoài zip) · /collections/xcmg | Chọn 1 Pillar con, 301 phần còn lại. Kiểm tra bang-gia-cau-xcmg nói về cẩu lốp hay cẩu gắn xe để gán đúng cụm. |
| C11 | "catalogue xe cẩu" | Thấp | /collections/catalogue-xe-chuyen-dung-xe-cau (66 click) ↔ /pages/catalog-san-pham (24 click, ngoài zip) | Giữ Collection catalogue cho xe cẩu; phân vai/301 trang catalog-san-pham (D6). |
| C12 | Nhãn tải KS1256G-II | Trung bình | kanglim-ks1256g-ii-6-tan (6,6 tấn) ↔ danh-gia-xe-cau-dongfeng-b180-kanglim-ks1256g-ii-2026 (7 tấn) ↔ xe-tai-chenglong-m3-gan-cau-kanglim-7-tan-ks1256g (7 tấn) ↔ Collection 5 tấn / 7–8 tấn | Chốt 1 nhãn theo catalogue (6.4 mục 8.1) rồi đồng bộ; quyết định Product thuộc Collection 5–6 hay 7–8. |
| C13 | Nhiều Product chung 1 mã cẩu | Trung bình | SCS746L ×5 · HLC-5014 ×6 · SS3506 ×4 · KS2825 ×4 · KS5206 ×4 · PK32080 ×6–7 … | Hub model giữ "cẩu {hãng} {mã}"; Product giữ "{xe nền} gắn cẩu {mã}" và khác nhau ≥ 4 điểm (xe nền, Hero, ứng dụng, FAQ, CTA). |
| C14 | Product mở Title bằng "Xe cẩu N tấn" | Trung bình | 4 Product SS3506/SS2725LB (chenglong-5-chan…, chenglong-lz1310…, dongfeng-kl-340hp…, dongfeng-l315-cau-dongyang-ss2725lb…) | Từ khoá "xe cẩu N tấn" thuộc Collection tải trọng. Đổi Title theo mẫu "{xe nền} gắn cẩu {hãng} {mã} {N tấn}". |
| C15 | Nhiều URL cùng nhắm "xe cẩu 12/8/15 tấn" | Trung bình | Collection tải trọng ↔ Cluster giá theo tải ↔ ~17 Product 8 tấn | Phân bằng từ bổ nghĩa: "xe tải gắn cẩu N tấn" (Collection) · "bảng giá xe cẩu N tấn" (Cluster) · "{xe nền} gắn cẩu {mã} N tấn" (Product). |
| C16 | "giỏ nâng người" | Thấp | Cluster huong-dan-mua-gio-nang-nguoi… ↔ Product xe-tai-isuzu-gan-cau-ro-nang-nguoi-3-tan-14m ↔ Product xe-o-to-nang-nguoi-28m-xcmg-gks28 | Cluster = tư vấn/giá giỏ; Product Isuzu = xe cụ thể; xe nâng người 28m = ngoài cụm. |
| C17 | Tadano 3 tấn: 2 Product nghi trùng cấu hình | Trung bình | 3-tan-hyundai-tadano-tm-ze304 (Hyundai EX8L) ↔ hyundai-ex8-3-tan-tadano (Hyundai EX8) | Kiểm tra cùng xe nền → gộp Product mỏng (870 từ) về Product dày (1.070 từ), 301. |
| C18 | Xe tải gắn cẩu cũ | Trung bình | LOAD-2.5 loại xe tải gắn cẩu khỏi 6.6; 6.4/6.6 vẫn xếp HD320 + KS5206 cũ vào 6.6; GSC có nhu cầu "giá xe cẩu tự hành 3.5 tấn cũ" (194 impr), "bán xe cẩu tự hành 15 tấn cũ" | Chốt ranh giới (D1). Khuyến nghị: Product xe tải gắn cẩu cũ ở lại cụm hãng + Cluster giá cũ thuộc SKILL tổng; cẩu lốp/xích cũ ở 6.6. |

---

## 9. Danh sách URL cần tạo

Chỉ tạo khi bản con tương ứng có đủ 3 số cốt lõi của model (luật số cốt lõi). Không viết bài rỗng.

| Ưu tiên | URL | Tầng | Từ khoá | Nguồn / điều kiện |
| --- | --- | --- | --- | --- |
| P1 | `/blogs/news/bang-gia-xe-cau-3-tan` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe cẩu 3 tấn | CẦN TẠO |
| P1 | `/blogs/news/cau-dongyang-ss2036-va-ss2037-8-tan` | T7 Blog hub model | cẩu Dongyang SS2036 & SS2037 8 tấn | CẦN TẠO (6.5 D-B6) — đã có 6 link nội bộ trỏ tới |
| P1 | `/blogs/news/cau-everdigm-15-tan-hlc-12015-ace-va-hlc-15026` | T7 Blog hub model | cẩu Everdigm HLC-12015 ACE vs HLC-15026 | CẦN TẠO (6.1 E1 — chờ tầm với/chiều cao nâng HLC-15026) |
| P1 | `/blogs/news/cau-hyundai-everdigm-hlc-12015-12-tan` | T7 Blog hub model | cẩu Everdigm HLC-12015 12 tấn | CẦN TẠO (6.1 E3) |
| P1 | `/blogs/news/cau-hyundai-everdigm-hlc-8016-8-tan` | T7 Blog hub model | cẩu Everdigm HLC-8016 8 tấn | CẦN TẠO (6.1 E2) |
| P1 | `/blogs/news/cau-palfinger-pk32080-12-tan` | T7 Blog hub model | cẩu Palfinger PK32080 / PK32080C 12 tấn | CẦN TẠO (đề xuất mới) |
| P2 | `/blogs/news/bang-gia-xe-tai-gan-cau` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | bảng giá xe tải gắn cẩu | Chuyển vai (CẦN TẠO ← 301 từ /pages/bang-gia-xe-tai-gan-cau-cap-nhat) |
| P2 | `/blogs/news/cau-dongyang-ss2725lb-12-tan` | T7 Blog hub model | cẩu Dongyang SS2725LB 12 tấn | CẦN TẠO (6.5 D-B7) — đã có 4 link trỏ tới |
| P2 | `/blogs/news/cau-palfinger-pk18500-8-tan` | T7 Blog hub model | cẩu Palfinger PK18500 / SPK18500 8 tấn | CẦN TẠO (đề xuất mới) |
| P2 | `/blogs/news/cau-tadano-tm-ze304-3-tan` | T7 Blog hub model | cẩu Tadano TM-ZE304 / TM-ZE306 3 tấn | CẦN TẠO (đề xuất mới) |
| P2 | `/blogs/news/cau-unic-ur-v344-v345-v375-3-tan` | T7 Blog hub model | cẩu Unic UR-V343/344/345/375 3 tấn | CẦN TẠO (đề xuất mới) |
| P2 | `/blogs/news/so-sanh-cau-soosan-va-hyundai-everdigm` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh cẩu Soosan và Hyundai Everdigm | CẦN TẠO (6.1 E4) |
| P2 | `/blogs/news/so-sanh-cau-soosan-va-kanglim` | T6 Cluster (giá/so sánh/tư vấn/pháp lý) | so sánh cẩu Soosan và Kanglim | CẦN TẠO (6.4 K8) |
| P2 | `/collections/phu-kien-xe-tai-gan-cau` | T5b Collection chuyên đề | phụ kiện xe tải gắn cẩu | CẦN TẠO / KIỂM TRA (D5) |
| P2 | `/collections/xe-tai-gan-cau-tadano` | T5 Collection hãng | xe tải gắn cẩu Tadano 3 tấn | Tách khỏi /collections/tadano (D2) |
| P3 | `/blogs/news/cau-dongyang-tam-trung-ss1416-ss1926` | T7 Blog hub model | cẩu Dongyang SS1416 & SS1926 | CẦN TẠO (6.5 D-B8) — đã có 3 link trỏ tới |
| P3 | `/blogs/news/cau-soosan-scs524-scs525-5-tan` | T7 Blog hub model | cẩu Soosan SCS524 / SCS525 5 tấn | CẦN TẠO (đề xuất mới) |
| P3 | `/blogs/news/cau-xcmg-gsqs-sqs-gan-xe-tai` | T7 Blog hub model | cẩu XCMG GSQS/SQS gắn xe tải | CẦN TẠO (đối chiếu Sitemap XCMG) |

**Link đã trỏ tới URL chưa có trong zip** (sheet `8_Link_la`, 160 URL): `cau-dongyang-ss2036-va-ss2037-8-tan` (6 trang trỏ), `cau-dongyang-ss2725lb-12-tan` (4), `cau-dongyang-tam-trung-ss1416-ss1926` (3). Theo luật "bám sát Map" link được giữ, nhưng ba bài này nên tạo sớm để link không chết.

---

## 10. 301 / gộp / giữ nguyên

| URL cũ | URL đích | Hành động | Mã |
| --- | --- | --- | --- |
| `/pages/bang-gia-xe-tai-gan-cau-cap-nhat` | `/blogs/news/bang-gia-xe-tai-gan-cau` | 301 sau khi chuyển nội dung | D7 |
| `/blogs/news/trai-nghiem-dongyang-15-tan` | `/blogs/news/cau-dongyang-ss3506-15-tan` | 301 (đã chốt 6.5) | 6.5 |
| `/collections/sany-palfinger` | `/collections/palfinger` | 301 (khuyến nghị) | D4 |
| `/pages/sieu-pham-xe-tai-gan-cau-xcmg` | `/pages/cau-tu-hanh-xcmg` | 301 nếu đã live | D3 |
| `/pages/can-cau-xcmg-gan-xe-tai` | `/pages/cau-tu-hanh-xcmg` | không tạo / 301 nếu đã live | D3 |
| `/pages/catalog-san-pham` | `/collections/catalogue-xe-chuyen-dung-xe-cau` | phân vai hoặc 301 | D6 |
| `/products/hyundai-ex8-3-tan-tadano` | `/products/3-tan-hyundai-tadano-tm-ze304` | kiểm tra rồi 301 | C17 |
| `cau-kanglim-15-tan-ks5206` | — | **không 301**: sửa Map 6.4 theo URL live | 6.4 |

---

## 11. Chỗ các bản con đang lệch — cần sửa file

| File | Dòng lệch | Sửa thành |
| --- | --- | --- |
| `mrtu-v6.4-kanglim.md` | K2 ghi `cau-kanglim-ks5206-15-tan` | `cau-kanglim-15-tan-ks5206` (URL live, 19 click) |
| `mrtu-v6.4-kanglim.md` | K1, K7 "cần tạo"; KS3105 "chưa mở hub" | K1, K7 đã live; KS3105 có hub live + 2 Product |
| `mrtu-v6.5-dongyang` | thiếu đuôi `.md`; D-B1 giữ "là gì/xuất xứ" | đổi tên `mrtu-v6.5-dongyang.md`; D-B1 chỉ "có tốt không" |
| `00-LOAD-mrtu.md` | bảng L2 không có 6.5 | thêm dòng 6.5 + `~~6.5` + `~load 6.5` |
| `mrtu-v6.6-cau-cu.md` | nhắc "v6.3 LiuGong" | LOAD ghi 6.3 = mâm quay toa → sửa tham chiếu |
| `mrtu-v6.6-cau-cu.md` ↔ LOAD | ranh giới xe tải gắn cẩu cũ | chốt D1 |
| `mrtu-v6.2-soosan.md` mục 7 | Pillar nhắm "xe tải gắn cẩu" | A2: từ khoá trần thuộc Collection tổng |
| `mrtu-v6.2-soosan.md` B5 | "của nước nào" | A1: chuyển "xuất xứ" về Pillar con |

---

## 12. Quyết định cần Mr Tú chốt

| Mã | Câu hỏi | Bối cảnh | Khuyến nghị |
| --- | --- | --- | --- |
| D1 | Ranh giới "xe tải gắn cẩu cũ": thuộc 6.6 hay thuộc SKILL tổng? | LOAD-2.5 ghi 6.6 không gồm xe tải gắn cẩu; nhưng 6.4/6.6 vẫn xếp HD320 cũ + KS5206 vào 6.6. GSC có nhu cầu "giá xe cẩu tự hành … cũ". | Xe tải gắn cẩu cũ ở lại SKILL tổng (Cluster giá cũ + Product cũ ở cụm hãng); 6.6 chỉ giữ cẩu lốp/địa hình/xích cũ. Sửa dòng 6.4 và 6.6 tương ứng. |
| D2 | /collections/tadano: giữ cho cẩu lốp cũ (6.6) hay cho cẩu tự hành 3 tấn? | Collection đang lẫn cả hai loại Product. | Tách đôi: /collections/tadano ← cẩu lốp cũ (6.6); tạo /collections/xe-tai-gan-cau-tadano ← 5 Product TM-ZE. Pillar con cau-tadano khoá phạm vi cẩu tự hành. |
| D3 | Chốt 1 slug Pillar con XCMG | 3 slug cùng vai (xem C10). | Giữ /pages/cau-tu-hanh-xcmg (đang trong zip, đúng mẫu cau-<hãng>); 301 các slug còn lại nếu đã live. |
| D4 | Gộp /collections/sany-palfinger vào /collections/palfinger? | Chỉ 2 Product, nội dung kiểu bài kiến thức, 0 link. | Gộp (301) → palfinger là Collection hãng duy nhất; Pillar con đã gộp "Palfinger & Sany Palfinger". |
| D5 | Tạo /collections/phu-kien-xe-tai-gan-cau? | 6 Product phụ kiện/phụ tùng đang nằm rải rác; Collection hyva chỉ 1 Product. GSC thấy các Product phụ tùng khác (bom-thuy-luc, toi-phu…) ngoài zip. | Kiểm tra Collection phụ tùng đang có trên live; nếu chưa có thì tạo và đưa hyva vào đó. |
| D6 | /pages/catalog-san-pham vs /collections/catalogue-xe-chuyen-dung-xe-cau | Hai URL cùng nhắm "catalogue". | Phân vai (Collection = catalogue xe cẩu; page = catalogue tổng toàn hãng) hoặc 301 về Collection. |
| D7 | Chuyển /pages/bang-gia-xe-tai-gan-cau-cap-nhat sang /blogs/news/bang-gia-xe-tai-gan-cau (301)? | Sai vai (bảng giá = Cluster), traffic thấp (2 click) nên rủi ro 301 thấp. | Chuyển + 301 (khuyến nghị) — hoặc giữ URL nhưng ghi ngoại lệ vai. |
| D8 | Đánh số bản con mới: 6.7 Tadano · 6.8 Unic · 6.9 Palfinger · 6.10 XCMG? | LOAD hiện chỉ có 6.1–6.4, 6.6 (6.5 Dongyang có file nhưng thiếu đuôi .md & chưa vào bảng L2). | Đồng ý đánh số; thêm 6.5 vào LOAD (đổi tên mrtu-v6.5-dongyang.md). |

---

## 13. Thứ tự thực hiện

1. **Chốt D1–D8** (không tốn công sửa nội dung, nhưng chặn mọi bước sau).
2. **Sửa Title/Meta hàng loạt** (nhanh, rủi ro thấp): bỏ cụm tranh vai (C02, C03, C04, C14), meta 320 ký tự, hotline, title > 70.
3. **Viết lại Collection rỗng/mỏng:** `palfinger`, `unic`, `tadano`, `cau-tu-hanh-xcmg`, `dau-keo-gan-cau`, `xe-tai-gan-cau`.
4. **Retitle phân ranh:** hai bài pháp lý (C05), ba blog EEAT (C01).
5. **Tạo hub P1:** Dongyang SS2036/2037 (link đã trỏ tới), Everdigm HLC-8016 và HLC-12015, Palfinger PK32080, bảng giá 3 tấn.
6. **Nhập giá thật** cho 48 Product giá = 0 (có thể làm song song với bước 2).
7. **Chuyển bảng giá tổng + 301** (D7); các 301 khác sau cùng.
8. **Cập nhật bản con và LOAD** theo mục 11.

---

## 14. Nhật ký

- **14/12/2026 — v1.1.0.** Bổ sung từ nghiên cứu từ khoá tổng thể (`nghien-cuu-tu-khoa-xe-tai-gan-cau.md`, GSC tới 14/12/2026): thêm tầng `T1b Pillar phân khúc nặng` (`/pages/xe-tai-gan-cau-15-22-tan`), 3 luật chống ăn thịt mới **A4–A6** (khoá ranh giới `15 tấn` thương mại thuộc Collection vs `15–22 tấn` kiến thức thuộc Pillar; luật gom 4 từ đồng nghĩa; cấm chữ `"Pillar..."` trong anchor text), và cập nhật nhóm 20–22 tấn (`howo-8x4-cau-xcmg-gsqs500-6-20-tan` 2026, `howo-tx350-8x4-gan-cau-sunhunk-s5506-22-tan`, `so-sanh-xe-cau-20-tan-xcmg-gsqs500-6-va-22-tan-sunhunk-s5506`, `nang-cap-cau-xcmg-20-tan-gsqs500-6-2026`). Đồng bộ lên GitHub `ngonepvang/Vietnhatnewrule`.
- **04/12/2026 — v1.0.0.** Tạo mới từ audit 199 URL (zip AUDI_XETAIGANCAU) + GSC 3 tháng; đối chiếu repo Instruction (v6.0-core, 6.1–6.6). Chốt 10 tầng, 3 luật sửa A1–A3, 18 xung đột, 8 quyết định chờ chốt.
