---
name: mrtu-xe-cuu-hoa-sitemap
description: Skill chuẩn SEO, Sitemap, Thông số kỹ thuật và Khung pháp lý bán hàng PCCC (QCVN 10:2025/BCA & Nghị định 347/2026/NĐ-CP) cho cụm sản phẩm & bài viết Xe chữa cháy cứu hỏa trên website VietNhatCorp (vietnhatcorp.net).
version: 7.3.0
updated: 2026-12-27
domain: https://vietnhatcorp.net
canonical_collection: /collections/xe-chua-chay-cuu-hoa
---

# SKILL & SITEMAP CỤM XE CHỮA CHÁY CỨU HỎA (PCCC) — VIETNHATCORP

Tài liệu chuẩn hóa toàn bộ cấu trúc điều hướng, danh mục sản phẩm, khung pháp lý PCCC mới nhất và quy tắc tối ưu SEO (Slug, Title, Alt ảnh, Internal Link) cho cụm **Xe chữa cháy cứu hỏa** trên `vietnhatcorp.net` (`vietnhatauto.myharavan.com`).

---

## 1. ĐỊNH VỊ THƯƠNG HIỆU & CẤU TRÚC ĐIỀU HƯỚNG

- **Định vị duy nhất:** **XE CHỮA CHÁY CỨU HỎA** (loại bỏ hoàn toàn cách gọi phân tách *"xe chữa cháy lắp ráp"* và *"xe chữa cháy nhập khẩu"* trên Menu, Collection, Title, Blog). Nòng cốt sản phẩm là các dòng xe chuyên dùng đồng bộ trên nền sát-xi **ISUZU Qingling**, **DONGFENG** và **HINO**.
- **Menu Header:** `SẢN PHẨM` -> Cột `CHUYÊN DỤNG` -> `XE CHỮA CHÁY CỨU HỎA` trỏ về `/collections/xe-chua-chay-cuu-hoa`.

```mermaid
graph TD
    Home["Trang chủ (vietnhatcorp.net)"] --> Pillar["Pillar Kiến thức PCCC: /pages/xe-cuu-hoa-chua-chay"]
    
    Pillar --> ColMain["🎯 COLLECTION DUY NHẤT: /collections/xe-chua-chay-cuu-hoa<br>(Xe Chữa Cháy Cứu Hỏa 1,5–8 Khối – Phân Loại & Báo Giá)"]
    
    subgraph ISUZU_CHUYEN_DUNG["DÒNG XE CƠ SỞ ISUZU"]
        ColMain --> P_IS1["ISUZU 1.5 khối (1500L+150L): /products/xe-chua-chay-isuzu-1-5-khoi"]
        ColMain --> P_IS2["ISUZU KV100 2.8 khối (2500L+300L): /products/xe-chua-chay-isuzu-2800l"]
        ColMain --> P_IS3["ISUZU 700P 4.4 khối (4000L+400L): /products/xe-chua-chay-isuzu-4-khoi"]
        ColMain --> P_IS4["ISUZU FVR34 6 khối (6000L+600L): /products/xe-chua-chay-isuzu-fvr34-6-khoi"]
    end

    subgraph DONGFENG_CHUYEN_DUNG["DÒNG XE CƠ SỞ DONGFENG"]
        ColMain --> P_DF1["Dongfeng 2.5 khối (2000L+500L): /products/xe-chua-chay-dongfeng-2-5-khoi"]
        ColMain --> P_DF2["Dongfeng 5 khối (4000L+1000L): /products/xe-chua-chay-dongfeng-5-khoi"]
        ColMain --> P_DF3["Dongfeng 6.5 khối (6000L+500L): /products/xe-cuu-hoa-6-khoi-dongfeng"]
        ColMain --> P_DF4["Dongfeng 8000 lít 6x4 (7000L+1000L): /products/xe-chua-chay-dongfeng-8000-lit"]
    end

    subgraph HINO_CHUYEN_DUNG["DÒNG XE CƠ SỞ HINO"]
        ColMain --> P_HN1["Hino 5.5 khối FG8JJ (5000L+500L): /products/xe-chua-chay-hino-5-5-khoi"]
    end

    subgraph BLOG_VE_TINH["BLOG CHUYÊN ĐỀ & BÁO GIÁ PCCC (7 BÀI ĐỀU TRỎ LINK VỀ PILLAR)"]
        Pillar --> B1["Bảng giá Dongfeng 2–8 khối: /blogs/news/bang-gia-xe-chua-chay-dongfeng-2-8-khoi"]
        Pillar --> B2["Quy định QCVN 10 & NĐ 347: /blogs/news/quy-dinh-trang-bi-xe-chua-chay-qcvn-10-2025"]
        Pillar --> B3["Xe chữa cháy KCN Dongfeng: /blogs/news/xe-cuu-hoa-khu-cong-nghiep-dongfeng"]
        Pillar --> B4["Xe cứu hỏa chữa cháy đô thị: /blogs/news/xe-cuu-hoa-chua-chay-do-thi"]
        Pillar --> B5["Hướng dẫn chọn xe Dongfeng: /blogs/news/xe-chua-chay-dongfeng"]
        Pillar --> B6["Xe chữa cháy khu công nghiệp: /blogs/news/xe-chua-chay-danh-cho-khu-cong-nghiep"]
        Pillar --> B7["Dongfeng 2,5–5–6,5 khối giao trọn gói: /blogs/news/xe-chua-chay-dongfeng-2-5-6-khoi-giao-toan-quoc-tron-goi"]
    end
```

---

## 2. KHUNG PHÁP LÝ PCCC MỚI NHẤT & CHIẾN LƯỢC BÁN HÀNG

Khi viết mới hoặc cập nhật nội dung bán hàng, tuyệt đối không dùng các văn bản đã hết hiệu lực (như NĐ 136/2020, NĐ 50/2024) hoặc cam kết chung chung kiểu cũ ("tem kiểm định Cục C07"). Bắt buộc phối hợp 2 văn bản hiện hành theo đúng vai trò chốt sale:

1. **QCVN 10:2025/BCA** (*Quy chuẩn kỹ thuật quốc gia về trang bị, bố trí phương tiện PCCC cho nhà và công trình*):
   - **Vai trò:** Tạo nhu cầu bắt buộc. Phụ lục D quy định **số lượng xe** theo quy mô (KCN 75–300 ha: 1 xe; trên 300 ha: 2 xe), **không thấy quy định dung tích bồn tối thiểu**. CẤM viết "mức tối thiểu 2,5 khối của QCVN 10" hoặc "đúng dung tích để đủ định mức". Dung tích chọn theo nguy cơ cháy, nguồn nước và đường tiếp cận.
2. **Nghị định 347/2026/NĐ-CP** (*Ban hành 08/9/2026, hiệu lực từ 15/9/2026 — sửa đổi, bổ sung NĐ 105/2025/NĐ-CP & NĐ 106/2025/NĐ-CP*):
   - **Vai trò:** Đòn bẩy uy tín & xử lý từ chối. Chứng minh hồ sơ của VietNhatCorp hợp chuẩn tuyệt đối theo quy định mới nhất:
     - **Điều 13 (sửa Điều 7 NĐ 105):** Cơ quan đăng kiểm thực hiện **thẩm định thiết kế về PCCC** đối với phương tiện giao thông chuyên dùng.
     - **Điều 21 (sửa Điều 23 NĐ 105):** Bãi bỏ thủ tục cấp Giấy phép lưu thông cũ (Mẫu PC15–PC21); thay bằng **kết quả đánh giá sự phù hợp (hợp quy)** và **kê khai thông tin lưu thông Mẫu PC24** trên hệ thống CSDL PCCC. ⚠️ **CHƯA CHỐT MỐC ÁP DỤNG:** có nguồn dẫn khoản 2 Điều 41 nói phần này áp dụng từ 01/3/2027, có nguồn ghi 15/9/2026. Trước khi người dùng đối chiếu văn bản gốc: không viết PC24 như thủ tục đang áp dụng, không viết thêm nội dung PC24 mới. Phương tiện nhập khẩu đủ điều kiện kê khai được miễn kiểm tra chất lượng hàng hóa khi nhập khẩu.
     - **Điều 16 (sửa Điều 12 NĐ 105):** Chủ phương tiện tổ chức nghiệm thu PCCC phương tiện và thông báo bằng văn bản cho cơ quan chuyên ngành trước khi đưa vào hoạt động.
     - **Điều 20 (sửa Điều 20 NĐ 105):** KCN, cụm công nghiệp có tổng diện tích **từ 75 ha trở lên** bắt buộc bố trí người điều khiển xe chữa cháy trực tại địa điểm bố trí xe.
     - **Điều 32 (sửa Điều 18 NĐ 106):** Cảnh báo rủi ro xử phạt từ **30.000.000 – 50.000.000 đồng** nếu đưa phương tiện vào sử dụng khi chưa hoàn thành tổ chức nghiệm thu PCCC, hoặc phạt **40.000.000 – 50.000.000 đồng** nếu chưa có văn bản thẩm định thiết kế PCCC. Hai mức phạt này gắn với **nghiệm thu và thẩm định**, CẤM gắn với việc kê khai PC24.

---

## 3. MA TRẬN PHÂN VAI & CHỐNG CANNIBALIZATION

| Tầng / Nhóm | URL Canonical | Phân vai & Intent | Từ khóa sở hữu | CẤM nhắm |
| :--- | :--- | :--- | :--- | :--- |
| **Pillar** | `/pages/xe-cuu-hoa-chua-chay` | Cẩm nang cấu tạo, phân loại 1.5–8 khối, QCVN 10 & NĐ 347 | "xe cứu hỏa", "xe chữa cháy", "quy chuẩn xe chữa cháy" | Giá bán lẻ chi tiết từng model |
| **Collection Duy Nhất** | `/collections/xe-chua-chay-cuu-hoa` | Danh mục thương mại tổng hợp toàn bộ 9 model | "xe chữa cháy cứu hỏa", "bán xe chữa cháy", "báo giá xe chữa cháy" | Phân tách lắp ráp / nhập khẩu · "xe chữa cháy", "xe cứu hỏa" trần (thuộc Pillar) |
| **Blog Giá** | `/blogs/news/bang-gia-xe-chua-chay-dongfeng-2-8-khoi` | Bảng giá dự toán trọn gói theo từng phân khúc | "bảng giá xe chữa cháy", "giá xe cứu hỏa dongfeng" | Hướng dẫn vận hành |
| **Blog Quy chuẩn** | `/blogs/news/quy-dinh-trang-bi-xe-chua-chay-qcvn-10-2025` | Pháp lý trang bị, Mẫu PC24, NĐ 347/2026 | "quy định xe chữa cháy KCN", "QCVN 10", "NĐ 347" | Quảng cáo bán hàng lộ liễu |

---

## 4. DANH MỤC 9 SẢN PHẨM CHUẨN HIỆN HỮU

| STT | Slug Sản phẩm (`/products/[slug]`) | Xe cơ sở · Dung tích | Dung tích Bồn Nước / Foam | Bơm & Thiết bị PCCC đồng bộ |
| :-: | :--- | :--- | :--- | :--- |
| **01** | `xe-chua-chay-isuzu-1-5-khoi` | ISUZU QL1070BUHWY (4×2) · 1.5+0.15 khối | 1.500L Nước + 150L Foam | Bơm ly tâm CB10/20 (20 L/s @ 1.0 MPa), lăng phun PL20 phun xa ≥ 45 m · Liên hệ báo giá |
| **02** | `xe-chua-chay-dongfeng-2-5-khoi` | Dongfeng XFX5070GXFSG25/E6 (4×2) · 2.5 khối | 2.000L Nước + 500L Foam | Bơm CB10/30-XZ (30 L/s @ 1.0 MPa), tầm phun nước ≥ 50 m / foam ≥ 40 m · Giá từ 1,30 tỷ VNĐ |
| **03** | `xe-chua-chay-isuzu-2800l` | ISUZU KV100 (4×2) · 2.8 khối | 2.500L Nước + 300L Foam | Bơm CB10/30 (30 L/s), lăng giá Chengdu Weste PL8/32 phun xa 60–70 m · Liên hệ báo giá |
| **04** | `xe-chua-chay-isuzu-4-khoi` | ISUZU 700P SCS5125GXFPM35 (4×2) · 4.4 khối | 4.000L Nước + 400L Foam | Động cơ 4HK1 (205 PS), bơm CB10/40 (4.000 L/ph), lăng PL8/32, GCN 26KOT/344388 · Liên hệ báo giá |
| **05** | `xe-chua-chay-dongfeng-5-khoi` | Dongfeng (4×2) · 5.0 khối | 4.000L Nước + 1.000L Foam | Động cơ YCY30165-60 (121 kW Euro 6), bơm CB10/30-RS (30 L/s), lăng PL24 · Giá ~1,535 tỷ VNĐ |
| **06** | `xe-cuu-hoa-6-khoi-dongfeng` | Dongfeng YZR5170GXFPM70/E6 (4×2) · 6.5 khối | 6.000L Nước + 500L Foam | Động cơ B6.2NS6B230 169 kW (Euro 6), bơm CB10/40 (40 L/s), lăng PL8/32 · Giá ~2,50 tỷ VNĐ |
| **07** | `xe-chua-chay-hino-5-5-khoi` | Hino FG8JJ7A-A (4×2) · 5.5 khối | 5.000L Nước + 500L Foam | Khung gầm Hino 500 (191 kW), bơm Ebara 125x100FSJA, lăng Shilla · Liên hệ báo giá |
| **08** | `xe-chua-chay-isuzu-fvr34-6-khoi` | ISUZU FVR34 (4×2) · 6.0 khối | 6.000L Nước + 600L Foam | Xe 16 tấn, động cơ 6HK1E4NC (177 kW), bơm Darley KSP1000 / lăng Shilla SL-23NB · Liên hệ báo giá |
| **09** | `xe-chua-chay-dongfeng-8000-lit` | Dongfeng EQ1250GD5DJ1 (6×4) · 8.0 khối | 7.000L Nước + 1.000L Foam | Xe 3 chân (310 HP Euro 5), bơm CB10/40-XZ (40 L/s), lăng PL8/32 · Giá 2,10 – 2,60 tỷ VNĐ |

---

## 5. QUY CHUẨN TỐI ƯU SEO & REDIRECTS (BẮT BUỘC)

1. **Title (Thẻ tiêu đề):** Tuyệt đối không gắn năm `2025`, `2026` vào tiêu đề danh mục hoặc sản phẩm để giữ tính evergreen. Tiêu đề Pillar chuẩn: `Xe Chữa Cháy (Xe Cứu Hỏa): Cấu Tạo, Phân Loại & Chuẩn PCCC NĐ 347`; tiêu đề Collection chuẩn: `Xe Chữa Cháy Cứu Hỏa (1,5–8 Khối) – Phân Loại & Báo Giá`.
2. **Chính sách hiển thị giá (Bắt buộc):**
   - **Dongfeng (4 mẫu):** Giữ hiển thị giá tham khảo công khai (`2,5 khối` từ 1,30 tỷ; `5 khối` 1,535 tỷ; `6,5 khối` 2,50 tỷ; `8000 lít` 2,10–2,60 tỷ) trên biến thể Haravan, thân bài, bảng Collection, thẻ `H4.17` của Pillar và bài Bảng giá. Riêng Dongfeng 6,5 khối giữ nguyên handle `/products/xe-cuu-hoa-6-khoi-dongfeng` để bảo toàn lực SEO, đồng thời tách bạch hoàn toàn khỏi `Isuzu FVR34 6 khối`.
   - **Isuzu & Hino (5 mẫu còn lại):** Ẩn giá toàn bộ (`price = 0`, `"Liên hệ báo giá theo cấu hình thực tế"`), tuyệt đối không chèn giá tiền bằng số vào thân bài, bảng Collection hoặc thẻ `H4.17` trên Pillar.
3. **Alt ảnh (Media Gallery & Trong bài):** 100% ảnh phải có thuộc tính `alt` mô tả rõ nội dung ảnh, kết hợp tự nhiên cặp từ khóa **"xe cứu hỏa"** và **"xe chữa cháy"** (không nhét số năm `2026`, không để `alt` trống).
4. **Tags sản phẩm:** Bắt buộc chứa 2 tag gốc `xe cứu hỏa`, `xe chữa cháy` kèm hãng xe, dung tích (ví dụ `6.5 khối` cho Dongfeng 6,5 khối) và `PCCC`.
5. **Internal Link (Hub & Spoke):** Mọi Product, Collection và toàn bộ 7 bài Blog phải trỏ link nội bộ về Pillar `/pages/xe-cuu-hoa-chua-chay` và dùng link canonical `/products/[slug]` (không lồng `/collections/.../products/...`). Pillar tối thiểu `4.000` chữ (kèm khối thẻ ảnh nhỏ `H4.17` đủ 9 mẫu xe); Collection tối ưu `300–800` chữ dạng Flexbox.
6. **301 Redirects đang hoạt động:**
   - `/collections/xe-chua-chay-nhap-khau` -> `/collections/xe-chua-chay-cuu-hoa`
   - `/collections/xe-cuu-hoa-lap-rap` -> `/collections/xe-chua-chay-cuu-hoa`
   - Các sản phẩm đã xóa (`xe-chua-chay-mini-isuzu-1-khoi`, `xe-chua-chay-ban-tai`, `xe-chua-chay-isuzu-4-2-khoi`) điều hướng về model tương ứng (`xe-chua-chay-isuzu-1-5-khoi`, `xe-chua-chay-isuzu-4-khoi`).
