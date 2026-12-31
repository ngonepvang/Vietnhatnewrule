---
name: mrtu-sunhunk-dau-keo-gan-cau
description: Instruction & Sitemap tinh giản cho cụm Sunhunk, Palfinger và Sany Palfinger (đầu kéo gắn cẩu & cẩu gập) trên vietnhatcorp.net — chỉ loại bỏ thương hiệu Trường Thịnh (giữ Shacman, Ritavõ), nâng cấp ảnh cho 14 SP đã có, viết mới vừa phải (9 SP + 4 Blog có ảnh 4:3), và giãn cách lịch đăng blog 7 ngày/bài.
version: 1.0.0
updated: 2026-12-31
domain: https://vietnhatcorp.net
source_reference: https://truongthinhmotors.com/san-pham/dau-keo-gan-cau-766
---

# INSTRUCTION — CỤM SUNHUNK, PALFINGER & SANY PALFINGER (TINH GIẢN)

> **Vai trò file này:** Bộ quy tắc bắt buộc đọc và tuân theo **trước khi** sửa ảnh, tạo sản phẩm, tạo Pillar/Collection hoặc viết bài Blog thuộc cụm **Sunhunk & Đầu kéo gắn cẩu (Palfinger / Sany Palfinger)** trên `vietnhatcorp.net`.  
> **Thứ tự ưu tiên:** Trình bày HTML tuân theo `Haravan.md` (v6.H) → Content/luật khuyết dữ liệu tuân theo `mrtu-v6.0-core.md` → Phân vai tổng ngành theo `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` & `phan-vai-url.csv` → Phạm vi, thương hiệu, ảnh và lịch đăng cụm này theo **file này**.

---

## 1. Quy tắc thương hiệu & dữ liệu nguồn (KHÓA CỨNG)

| Nhóm | Quy định |
| --- | --- |
| **Thương hiệu trong phạm vi** | **3 hãng:** **Sunhunk**, **Palfinger**, **Sany Palfinger** (chỉ chọn lọc số lượng vừa phải, KHÔNG bê dàn trải). |
| **CHỈ tránh thương hiệu `Trường Thịnh`** | Cấm tuyệt đối xuất hiện trong chữ, alt text, ảnh, metadata hoặc liên kết: `Trường Thịnh`, `Trường Thịnh Motors`, `TTM`, `truongthinhmotors.com`, `0908 06 16 88`, `info@truongthinhmotors.com`, địa chỉ `Đồng Nai` / `Phước Tân` / `Villa K04-03 Pegasus`, và mục tiêu chiến lược `"210 bộ năm 2028"`. |
| **GIỮ bình thường các hãng lớn** | **`SHACMAN`**, **`RITAVÕ`**, `HOWO`, `FAW`, `UD`, `Isuzu`, `Hyundai`, `Daewoo`, `Sunhunk`, `Palfinger`, `Sany Palfinger` — **không cần xóa/che logo `RITAVÕ` hay `SHACMAN`** trên thân/kính xe. |
| **Thông tin liên hệ chuẩn VietNhatCorp** | Hotline/Zalo: `0918 666 480` · Web: `vietnhatcorp.net` · Blog `author`: `"Cao Hà"` · Blog `tags`: `""` (luôn rỗng). |
| **Chính sách giá Haravan** | Mặc định **`price: 0`** (web hiển thị *"Liên hệ"*), `inventory_management: null` (sẵn bán). Cấm chép cứng giá từ web nguồn nếu chưa có xác nhận nội bộ; cấm viết `"0đ"` trong bài. |
| **Cấm bịa & cấm copy** | Bài của TTM chỉ dùng để **tham khảo cấu trúc/thông số**. Phải viết lại hoàn toàn bằng giọng Mr Tú, súc tích, đúng dữ liệu thật; chỗ thiếu số liệu thì **bỏ dòng đó**, tuyệt đối cấm viết `"đang cập nhật"` / `"N/A"`. |

---

## 2. Quy chuẩn hình ảnh (ưu tiên số 1)

1. **Tỷ lệ & kích thước chuẩn:** Mọi ảnh đại diện SP và ảnh minh họa Blog đều xuất chuẩn **`4:3` (`1200×900` px)**, dung lượng mục tiêu **`~120–180 KB`** (JPG sắc nét).
2. **Bảo toàn khung xe:** Giữ **trọn đầu, đuôi, cần cẩu và chân chống** khi crop 4:3; **cấm blur padding** (làm mờ 2 bên). Nền thiếu thì vẽ bù/mở nền sạch tự nhiên hoặc chọn góc khác.
3. **Sàng lọc watermark:**
   - **Ưu tiên XÓA SẠCH** chữ/biển hiệu/số điện thoại/khung thương hiệu `Trường Thịnh` / `TMM` / `0908 06 16 88` (bằng AI editing hoặc tái tạo nền tôn/màu cục bộ) để **giữ lại các ảnh gốc đẹp, độ phân giải cao** thay vì loại bỏ ảnh. Chỉ loại ảnh khi hỏng/mờ/sai model hoặc không thể xử lý sạch.
   - **Chấp nhận** ảnh rõ nét có logo `RITAVÕ`, `SHACMAN`, `HOWO`, `SUNHUNK`, `PALFINGER`, `SANY PALFINGER`.
4. **Cấm ảnh trùng lặp:** Trong cùng 1 bài (Product / Blog / Pillar), mỗi `<img src="...">` là **1 ảnh gốc độc lập** — cấm chèn lặp 2 URL khác nhau hoặc ảnh lật ngang (mirror).
5. **Blog bắt buộc có ảnh:** Mỗi bài Blog phải có **2–4 ảnh thực tế chất lượng 4:3** (bìa + minh họa các mục chính), có `alt` tiếng Việt mô tả đúng model/tính năng (không dính chữ Trường Thịnh).
6. **Xóa ảnh cũ hỏng/sai:** Khi thay bộ ảnh mới cho SP đã có, **xóa ảnh cũ sai model / ảnh AI / ảnh mờ** khỏi media Haravan của SP đó để host gọn và hiển thị đúng.

---

## 3. Thông số cốt lõi Sunhunk đã đối chiếu nguồn hãng (`sunhunk.com`)

> Dùng bảng này làm mốc kiểm chứng — **không** chép mù các con số mâu thuẫn trên web tham khảo.

| Model | Mô-men nâng | Sức nâng định mức | Cấu hình cần | Tầm với tối đa | Chiều cao nâng | Tự trọng cẩu |
| --- | --- | --- | --- | --- | --- | --- |
| **K268** | 23,8 t·m (238 kN·m) | 9,4–11 tấn @ 2 m *(tùy bản 4/6 đốt)* | 4 hoặc 6 đốt, góc âm 15°, xoay 360° liên tục | 12,5 m (4 đốt) / 16,8 m (6 đốt) | 16,35 m / 20,6 m | ~3.472–3.833 kg |
| **K328** | 30 t·m | 15 tấn | Cần gập liên kết kép, góc âm 15°, xoay 360° | ~12,3 m | ~15,9 m | *(chỉ ghi khi có catalogue đúng bản)* |
| **K628** | 56,8 t·m *(brochure ghi ~60 t·m)* | **28,4 tấn @ 2 m** *(gọi thương mại 28 tấn; một số cấu hình xe nền giới hạn khai thác ~23 tấn tùy tải trục)* | Cần gập hạng nặng, xoay 360° liên tục | *(đối chiếu catalogue gốc khi viết)* | *(đối chiếu catalogue gốc khi viết)* | *(đối chiếu catalogue gốc khi viết)* |
| **K828** | 70 t·m | 35 tấn @ 2 m | 8 đốt thủy lực, chân chống xoay 180° | 20,4 m | 23,1 m | ≤ 8.400 kg |
| **K1080** | 108 t·m | 40–50 tấn @ 2 m *(bản chuẩn 40T @ 2m)* | 8 đốt thủy lực, van tỷ lệ CAN-bus, tùy chọn Fly Jib FJ20 | 20,1 m *(chưa Jib; có Jib tới ~32 m)* | 23,8 m | ≤ 9.800 kg |

---

## 4. Phạm vi Sitemap TINH GIẢN (tổng: 1 Pillar + 1 Collection mới + 14 SP cũ nâng ảnh + 9 SP mới + 4 Blog)

### 4.1. Pillar & Collection

| Hành động | Tầng | URL | Vai trò / Từ khóa chính | Cấm nhắm / Lưu ý |
| :---: | --- | --- | --- | --- |
| **TẠO MỚI** | T2 Pillar con | `/pages/cau-sunhunk` | `cẩu sunhunk là gì`, `xuất xứ sunhunk`, `cách đọc mã K/S/H` *(kèm khối thẻ SP `H4.17`)* | Không nhắm `"cẩu gập siêu trọng"` trần, không ghi số đếm cứng |
| **✅ ĐÃ TẠO (31/12/2026)** | T5 Collection hãng | `/collections/sunhunk` (`id=1004924542`) | `cẩu sunhunk`, `xe tải gắn cẩu sunhunk` *(393 từ, gắn đủ 12/12 SP Sunhunk, đã lên Mega Menu + Mobile Drawer + Sidebar trang chủ)* | Không tranh `"cẩu gập siêu trọng"` với `cau-gap-sieu-trong` |
| **GIỮ + RÀ** | T5b Chuyên đề | `/collections/dau-keo-gan-cau` | `đầu kéo gắn cẩu` *(Palfinger, Sany Palfinger & Sunhunk)* | **Giữ 300–600 từ** — cấm dán bài 2.600 từ vào chân trang |
| **GIỮ** | T5b Chuyên đề | `/collections/cau-gap` | `cẩu gập robot` | Gắn thêm các SP xe cẩu gập Sunhunk mới |
| **GIỮ** | T5b Chuyên đề | `/collections/cau-gap-sieu-trong` | `cẩu gập siêu trọng` (60–185T) | Đang `pos 4,6` — giữ nguyên slug & title! |

---

### 4.2. Giai đoạn A — Nâng cấp ảnh 4:3 cho **14 SP ĐÃ CÓ** ✅ ĐÃ HOÀN TẤT (31/12/2026)

> **Kết quả live 31/12/2026:** `64/64` ảnh gallery HTTP 200 · `0` ảnh `body_html` hỏng · `0` ảnh trùng · `0` ảnh `>295 KB` (giảm tổng dung lượng từ >24 MB xuống **9,57 MB**) · `0` dấu vết `Trường Thịnh`.

| STT | URL hiện có | Trạng thái | Việc đã thực hiện |
| :---: | --- | :---: | --- |
| 1 | `/products/cau-gap-sunhunk-k2680-60-tan` | ✅ Xong (`5 ảnh 1200×900`) | Gỡ toàn bộ 6 ảnh cũ (gồm 2 ảnh sai model `H8280`, `H5280` & ảnh showroom AI); thay **5 ảnh gốc `hctm.com.cn` 4K–5K đúng `K2680`** (75–175 KB). |
| 2 | `/products/cau-gap-sunhunk-h3480-80-tan` | ✅ Xong (`5 ảnh 1200×900`) | Gỡ 5 ảnh cũ (có 3 ảnh AI); thay **5 ảnh gốc `hctm.com.cn` đúng `H3480`** (99–163 KB). |
| 3 | `/products/cau-gap-160-tan-sunhunk-h7280` | ✅ Xong (`4 ảnh 1200×900`) | Gỡ 4 ảnh cũ (3 ảnh sai model `H8280` & nặng 300–422 KB); thay **4 ảnh gốc `hctm.com.cn` 6K đúng `H7280`** (105–171 KB). |
| 4 | `/products/cau-gap-sunhunk-h8280` | ✅ Xong (`5 ảnh 1200×900`) | Gỡ 3 ảnh cũ (lệch tỷ lệ 1.54, nhỏ 992px); thay **5 ảnh gốc `hctm.com.cn` đúng `H8280`** (101–160 KB). |
| 5 | `/products/dau-keo-shacman-s6000-gan-cau-gap-sunhunk-k268` | ✅ Xong (`9 ảnh 1200×900`) | Nén 4 ảnh nặng (`#4/#6/#7/#8`: 301–389 KB → 172–184 KB); giữ nguyên logo `RITAVÕ`/`SHACMAN`; **đã gắn vào `/collections/dau-keo-gan-cau` & `/collections/cau-gap`**. |
| 6 | `/products/howo-tx350-8x4-gan-cau-sunhunk-s5506-22-tan` | ✅ Đạt chuẩn (`4 ảnh 1200×900`) | Đã sẵn nét 132–159 KB, giữ nguyên. |
| 7 | `/products/dau-keo-cau-palfinger-12-daewoo` | ✅ Xong (`2 ảnh 1200×900`) | Nén `656/720 KB` → `221/241 KB` (cập nhật đồng bộ `body_html`). |
| 8 | `/products/dau-keo-gan-cau-12-tan-palfinger-pk32080-isuzu-giga-6x4` | ✅ Xong (`3 ảnh`) | Nén `#2/#3` (`397/342 KB` → `172/166 KB`, `1200×900`). |
| 9 | `/products/dau-keo-gan-cau-pk32080` *(FAW JH6)* | ✅ Xong (`3 ảnh 1200×900`) | Nén `684/938/1.076 KB` → `229/198/228 KB`. |
| 10 | `/products/dau-keo-howo-6x4-cau-gap-palfinger-pk32080c` | ✅ Xong (`2 ảnh 1200×900`) | **Gỡ 2 ảnh sai model `PK18500` & dính chữ `TRUONG THINH`** (`#1`, `#4`); nén `#2/#3` xuống `186/188 KB`. |
| 11 | `/products/dau-keo-howo-gan-cau-robot-palfinger-pk23500c` | ✅ Đạt chuẩn (`6 ảnh`) | Đã gọn nhẹ `45–239 KB`, giữ nguyên. |
| 12 | `/products/dau-keo-gan-cau-palfinger-8-tan` *(UD GWE350)* | ✅ Đạt chuẩn (`4 ảnh`) | Đã gọn nhẹ `71–132 KB`, giữ nguyên. |
| 13 | `/products/dau-keo-gan-pk32080` *(UD Quester)* | ✅ Xong (`4 ảnh 1200×900`) | **Đã xóa sạch chữ `M TRUONG THINH` trên kính chắn gió `#1`**; nén 4 ảnh (`611–851 KB` → `170–274 KB`). |
| 14 | `/products/dau-keo-faw-j6p-375hp-cau-sany-palfinger-spk18500` | ✅ Xong (`8 ảnh`) | Nén 4 ảnh thật nặng (`3.392 / 3.327 / 456 / 403 KB` → `205 / 205 / 168 / 171 KB`, **tiết kiệm ~6,9 MB/lượt tải**). |

*(Việc còn lại để làm tiếp sau: **Tạo `/pages/cau-sunhunk` & `/collections/sunhunk` (mục 4.1)** → gắn thêm 6 SP Sunhunk cũ vào `/collections/sunhunk` → **Giai đoạn B (9 SP mới)** → **Giai đoạn C (4 Blog giãn cách 7 ngày/bài)** → cập nhật Menu & Sidebar.)*

---

### 4.3. Giai đoạn B — Tạo mới **9 Product** chọn lọc ✅ ĐÃ HOÀN TẤT (31/12/2026)

> **Kết quả live 31/12/2026 (đã nâng cấp ảnh đẹp xóa chữ `Trường Thịnh`):** `9/9` trang HTTP 200 · `price: 0` (Liên hệ) · `inventory_management: null` · `47/47` ảnh gallery `1200×900` (tổng 6,91 MB, `0` lỗi) · `28/28` ảnh inline độc lập (`0` trùng) · `28/28` link nội bộ HTTP 200 · `0` dấu vết `Trường Thịnh` · `collects.json` khớp 100% cả 9/9 SP *(sẽ gắn thêm vào `/collections/sunhunk` ở bước tạo Collection)*.

| # | ID Haravan | Hãng cẩu | URL đã xuất bản | Ảnh | Từ | Collection đã gắn |
| :---: | :---: | --- | --- | :---: | :---: | --- |
| 1 | `1078986474` | Sunhunk | `/products/dau-keo-howo-sitrak-440hp-gan-cau-sunhunk-k268` | 5 | 2.075 | `dau-keo-gan-cau`, `cau-gap` |
| 2 | `1078986476` | Sunhunk | `/products/dau-keo-faw-jh6-430hp-gan-cau-sunhunk-k268` | 6 | 1.880 | `dau-keo-gan-cau`, `cau-gap`, `xe-faw` |
| 3 | `1078986477` | Sunhunk | `/products/dau-keo-ud-8x4-350hp-gan-cau-sunhunk-k1080` | 5 | 1.953 | `dau-keo-gan-cau`, `cau-gap` |
| 4 | `1078986479` | Sunhunk | `/products/xe-nang-dau-shacman-x3000-8x4-gan-cau-sunhunk-k328` | 5 | 1.905 | `cau-gap`, `nangdau`, `xe-tai-gan-cau-15-tan` |
| 5 | `1078986480` | Sunhunk | `/products/xe-tai-shacman-8x4-400hp-gan-cau-sunhunk-k628` | 4 | 1.814 | `xe-tai-gan-cau`, `cau-gap` |
| 6 | `1078986482` | Sunhunk | `/products/xe-tai-shacman-x3000-8x4-400hp-gan-cau-sunhunk-k828-35-tan` | 6 | 1.766 | `xe-tai-gan-cau`, `cau-gap` |
| 7 | `1078986483` | Palfinger | `/products/dau-keo-howo-t7h-440hp-gan-cau-palfinger-pk18500c` | 5 | 1.662 | `dau-keo-gan-cau`, `cau-gap`, `palfinger` |
| 8 | `1078986486` | Sany Palfinger | `/products/dau-keo-howo-th7-460hp-gan-cau-sany-palfinger-spk42502d` | 5 | 1.832 | `dau-keo-gan-cau`, `cau-gap`, `sany-palfinger`, `xe-tai-gan-cau-15-tan` |
| 9 | `1078986490` | Sany Palfinger | `/products/dau-keo-hyundai-hd1000-gan-cau-sany-palfinger-spk12000c` | 6 | 1.676 | `dau-keo-gan-cau`, `cau-gap`, `sany-palfinger`, `xe-hyundai` |

*(Ghi chú nâng cấp ảnh đẹp 31/12/2026: đã xóa sạch biển hiệu `TMM / TRUONG THINH MOTORS` — giữ nguyên logo `SHACMAN`, `RITAVÕ`, `PALFINGER`, `SUNHUNK`, `HYUNDAI` — trên 8 ảnh gốc đẹp nhất và đưa lên làm ảnh đại diện/bản vẽ cho #2 `FAW JH6`, #4 `SHACMAN K328`, #5 `SHACMAN K628` [bản vẽ], #6 `SHACMAN K828`, #7 `HOWO T7H` [2 ảnh], #9 `Hyundai HD1000` [2 ảnh].)*

---

### 4.4. Giai đoạn C — **4 Blog** súc tích, có ảnh 4:3 & **lịch đăng giãn cách 7 ngày/bài**

> **Độ dài chuẩn vừa phải:** **800–1.400 từ/bài** (dễ đọc, đi thẳng vấn đề, **không viết dài 3.000–4.000 từ**).  
> **Mỗi bài BẮT BUỘC có:** `2–4 ảnh thực tế 4:3` (khác nhau, có `alt`), `≥ 2 link /products/...` hợp lệ, link về `/pages/cau-sunhunk` hoặc `/collections/dau-keo-gan-cau`, **`author: "Cao Hà"`**, **`tags: ""`** (rỗng).  
> **Cấm trùng bài đã có:** `su-khac-biet-giua-cau-thuoc-va-cau-gap-khuc`, `huong-dan-chon-xe-tai-gan-cau-palfinger-2026`, `cau-gap-sieu-trong-40-220-tan`, `so-sanh-xe-cau-20-tan-xcmg-gsqs500-6-va-22-tan-sunhunk-s5506`.

| Thứ tự | Ngày đăng (giãn cách) | URL đề xuất | Nguồn tham khảo | Nội dung trọng tâm | Số ảnh |
| :---: | --- | --- | --- | --- | :---: |
| **Bài 1** | **Ngày 0** *(đăng ngay)* | `/blogs/news/dau-keo-gan-cau-khac-gi-xe-tai-gan-cau` | Mục Rigid vs Artic trong `766` + `#173` | Khác biệt triết lý khai thác, tải trục, chốt kéo, GCM & hồ sơ QCVN 09:2024 khi chọn đầu kéo hay xe tải thùng gắn cẩu. | 3 ảnh 4:3 |
| **Bài 2** | **+7 ngày** | `/blogs/news/cau-sunhunk-co-tot-khong` | Chắt lọc `#141`, `#170`, `#180`, `#181` | Đánh giá thực tế công nghệ van tỷ lệ/Danfoss AML, remote, độ bền, bảo dưỡng định kỳ & bài toán chi phí vòng đời. | 3 ảnh 4:3 |
| **Bài 3** | **+14 ngày** | `/blogs/news/cau-gap-sunhunk-k268-11-tan` | `-736` + 3 xe K268 | Hub model giải thích K268 (23,8 t·m, 4/6 đốt, vươn 16,8 m), đối chiếu Shacman S6000 / HOWO Sitrak / FAW JH6. | 3–4 ảnh 4:3 |
| **Bài 4** | **+21 ngày** | `/blogs/news/lich-su-va-cong-nghe-cau-gap-khuc` | Tóm tắt tinh `766` + `786` | Hành trình 1944 (HIAB) → khớp gập (Palfinger) → điều khiển điện tử & remote hiện đại *(ngắn gọn, bỏ quảng cáo TTM)*. | 2–3 ảnh 4:3 |

**Cơ chế giãn cách đăng bài trên Haravan:**
- Tool MCP `haravan_create_article` chỉ có `published: true/false` (không nhận `published_at`).
- **Quy trình bắt buộc:**
  1. Đăng công khai ngay **Bài 1** (`published: true`).
  2. Với **Bài 2, 3, 4**: **tạo ở chế độ nháp (`published: false`)** rồi dùng **Haravan Admin UI / API nội bộ** để đặt `published_at` lần lượt `+7 ngày`, `+14 ngày`, `+21 ngày` *(hoặc xuất bản lần lượt theo lịch — tuyệt đối KHÔNG bấm publish cả 4 bài cùng 1 ngày!)*.

---

## 5. Checklist nghiệm thu bắt buộc (trước khi báo hoàn thành)

- [ ] **0 dấu vết Trường Thịnh** trong toàn bộ HTML, Title, Meta, Alt ảnh và pixel ảnh (`grep`: `truongthinh`, `trường thịnh`, `0908 06 16 88`, `đồng nai`, `phước tân`, `210 bộ`).
- [ ] **Giữ bình thường `Shacman`, `Ritavõ`** ở đúng xe của họ.
- [ ] **100% ảnh sản phẩm & blog chuẩn `4:3 (1200×900)`**, sắc nét, không blur padding, không cắt đầu/đuôi xe, không trùng ảnh trong cùng 1 bài.
- [ ] **14/14 SP cũ** đã kiểm tra/nâng cấp ảnh (xác nhận `K2680` sạch ảnh lẫn `H8280/H5280`, `H3480` hết ảnh AI, `Shacman S6000 K268` đã vào đủ 3 collection).
- [ ] **Blog đủ ảnh 4:3, `author: "Cao Hà"`, `tags: ""`**, độ dài vừa phải (~800–1.400 từ), và **ngày đăng giãn cách đúng 7 ngày/bài** (không đăng dồn 1 ngày).
- [ ] **Cập nhật Menu & Sidebar** sau khi `/collections/sunhunk` và `/pages/cau-sunhunk` live: thêm mục `Cẩu Sunhunk` vào Mega Menu & Sidebar danh mục trang chủ, kiểm tra **HTTP 200** toàn bộ link mới + submit sitemap GSC.
- [ ] **Cập nhật `phan-vai-url.csv` & `NHAT_KY.md`**, commit Git nhánh hiện hành và đồng bộ `G:\My Drive\Claude AGent`.
