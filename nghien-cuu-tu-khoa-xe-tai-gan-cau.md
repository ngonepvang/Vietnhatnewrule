# Nghiên Cứu Từ Khóa Tổng Thể & Ma Trận Phân Vai Cụm Xe Tải Gắn Cẩu (`vietnhatcorp.net`)

> **Nguồn dữ liệu thực tế đã đo:**
> 1. **Google Search Console (`sc-domain:vietnhatcorp.net`)** — dữ liệu 3 tháng tới `14/12/2026` (lượt hiển thị, click, CTR, vị trí thực tế tại Việt Nam).
> 2. **Google Autocomplete / Suggest (`hl=vi&gl=vn`)** — hành vi gõ từ khóa thực của người dùng Việt Nam.
> 3. **Audit cấu trúc 10 tầng & 199 URL** trong [SKILL_Xe_Tai_Gan_Cau_Sitemap.md](file:///h:/My%20Drive/Download/SKILL_Xe_Tai_Gan_Cau_Sitemap.md) và các SERP thực tế trên Google.

---

## 1. Cách đo Lượt tìm kiếm (Search Volume) & Độ khó (Keyword Difficulty)

### Hiện trạng công cụ đang có vs công cụ cần bổ sung
* **Đã đo được trực tiếp ngay lúc này:**
  * **GSC `vietnhatcorp.net`:** cho thấy *lượt hiển thị thực (Impressions)* và *vị trí tự nhiên (Position)* — chỉ số thực chiến nhất để biết từ nào thị trường đang tìm thật và trang nào của anh đang ở vị trí `4–18` chỉ cần tối ưu nhẹ là bứt top.
  * **Google Suggest Việt Nam:** cho biết chính xác cách người mua gõ cụm từ gốc + biến thể đuôi dài.
* **Chưa có sẵn trong MCP/plugin hiện tại (tuyệt đối không bịa số):** con số **Search Volume trung bình/tháng** và **KD %** từ Google Ads Keyword Planner / Ahrefs / Semrush. *(Plugin `adspirer-analytics` đọc dữ liệu quảng cáo/GA4/GSC đã chạy, không phải tool tra cứu Volume Keyword Planner cho từ khóa chưa chạy ads).*

### Quy trình 2 bước lấy đủ Search Volume & Độ khó từ file CSV xuất sẵn
Em đã đóng gói sẵn bảng hạt giống tại [bo_tu_khoa_xe_tai_gan_cau.csv](file:///C:/Users/ADMIN/.gemini/antigravity/brain/254607b7-4959-4ff7-92b6-b8b4dd146c96/scratch/bo_tu_khoa_xe_tai_gan_cau.csv). Để điền 2 cột `Search_Volume_Thang` và `KD_Hoac_Allintitle`:

1. **Đo Search Volume & Mức độ cạnh tranh quảng cáo (Miễn phí, chính xác từ Google):**
   * Vào **Google Ads -> Tools -> Keyword Planner -> Get search volume and forecasts** -> dán cột từ khóa trong CSV, chọn vị trí **Việt Nam**, ngôn ngữ **Tiếng Việt** -> xuất CSV lấy cột *Avg. monthly searches* và *Top of page bid*.
2. **Đo Độ khó SEO thực chiến cho ngách xe chuyên dùng (`KD` + `KGR`):**
   * Dùng **Spineditor** (rẻ, hỗ trợ Google VN rất tốt) hoặc **Ahrefs / Semrush** để lấy Volume + **Allintitle** (số trang web đối thủ có chính xác cụm từ khóa trong thẻ `<title>`).
   * Áp dụng công thức **KGR = Allintitle / Search Volume**:
     * **KGR < 0.25:** Cực dễ lên Top (ưu tiên viết Blog Cluster / Hub model đánh nhanh).
     * **KGR 0.25 – 1.00:** Trung bình (dùng Collection tải trọng/hãng hoặc Cluster chuyên sâu).
     * **KGR > 1.00 hoặc head term rộng:** Cạnh tranh cao (phải gom sức mạnh vào Pillar + Collection tổng + hệ thống internal link).

---

## 2. Phân tích nhóm từ đồng nghĩa & Nhu cầu thực tế trên Google Việt Nam

### 2.1. Bốn cách gọi đồng nghĩa của cùng 1 dòng xe (GSC `vietnhatcorp.net` — top 1.000 queries)

| Nhóm từ khóa | Tổng Impressions GSC (3T) | Clicks | Vị trí TB phổ biến | Nhận xét hành vi tìm kiếm (GSC + Google Suggest VN) |
| :--- | :---: | :---: | :---: | :--- |
| **`xe cẩu tự hành` / `cẩu tự hành`** | **1.084** *(34 queries)* | 13 | 4.9 – 11.1 | **Lượng tìm cực lớn ở nhóm tải trọng & giá:** *"xe cẩu tự hành 3 tấn"* (`173 imp`), *"giá xe cẩu tự hành 3.5 tấn cũ"* (`166 imp`), *"giá xe cẩu tự hành 8 tấn"* (`103 imp`), *"cẩu tự hành 3 tấn"* (`98 imp`). |
| **`xe tải gắn cẩu`** | **752** *(11 queries)* | 0 | 6.0 – 22.8 | Từ khóa **chuẩn kỹ thuật ngành & cấu hình đầy đủ**: *"xe tải gắn cẩu"* (`137 imp`, pos `8.6`), *"đầu kéo gắn cẩu"* (`46 imp`), cấu hình đầy đủ `xe tải [hãng] gắn cẩu [mã]` (`393 imp`). |
| **`xe cẩu thùng` / `cẩu thùng`** | **154** *(11 queries)* | 1 | 2.1 – 11.0 | Ngôn ngữ **dân vận tải / miền Nam & thực địa**: *"cẩu thùng"* (`55 imp`), *"xe cẩu thùng 15 tấn"* (`41 imp`), *"xe cẩu thùng 12 tấn"* (`15 imp`, pos `2.13`). Suggest còn có *"xe cẩu thùng 7 tấn"*, *"xe cẩu thùng cần thơ"*, *"giá thuê xe cẩu thùng"*. |
| **`xe tải cẩu`** | **94** *(6 queries)* | 1 | 4.0 – 17.4 | Cụm gọi tắt: *"xe tải cẩu"* (`51 imp`, pos `8.65`), *"xe tải cẩu 15 tấn"* (`4 imp`), *"xe tải cẩu hino / thaco"* trên Suggest. |

> [!IMPORTANT]
> **Nguyên tắc vàng với từ đồng nghĩa:** Google hiểu rất rõ 4 cụm **`xe tải gắn cẩu` = `xe cẩu tự hành` = `xe cẩu thùng` = `xe tải cẩu`** là cùng 1 thực thể (entity). **TUYỆT ĐỐI KHÔNG** tách riêng 1 URL cho *"xe tải gắn cẩu 8 tấn"* và 1 URL khác cho *"xe cẩu tự hành 8 tấn"* hay *"xe cẩu thùng 8 tấn"* — làm vậy là tự ăn thịt lẫn nhau. Chỉ dùng **1 URL duy nhất** và rải các từ đồng nghĩa vào `Title`, `H2`, đoạn mở bài và mô tả!

### 2.2. Nhu cầu theo từng phân khúc tải trọng (dữ liệu GSC `vietnhatcorp.net`)

* **Nhóm 3 tấn (3–3.5 tấn):** `322 imp` — người dùng tìm bằng *"xe cẩu tự hành 3 tấn"* (`173 imp`, pos `4.95`) và *"giá xe cẩu tự hành 3.5 tấn cũ"* (`166 imp`).
* **Nhóm 5–6 tấn:** `~100+ imp` ở các truy vấn gắn tải + URL `/collections/xe-tai-gan-cau-5-tan` đạt `291 imp` — nhu cầu hỏi nhiều về kích thước thùng & xe cũ (`xe cẩu 5 tấn dài bao nhiêu mét`, `xe cẩu 5 tấn cũ` trên Suggest).
* **Nhóm 7–8 tấn:** `915 imp` — cực nóng ở *"giá xe cẩu tự hành 8 tấn"* (`103 imp`), *"xe cẩu 8 tấn"* (`126 imp`), *"xe cẩu tự hành 8 tấn"* (`91 imp`), *"xe tải Hino 3 chân gắn KS2056T/S 8 tấn"* (`393 imp`). Riêng URL `/blogs/news/bang-gia-xe-cau-8-tan` đang thu **43 clicks / 1.858 imp**!
* **Nhóm 10–13 tấn (chủ lực 12 tấn):** `135+ imp` trên truy vấn + `/blogs/news/gia-cau-12-tan` đạt **51 clicks / 2.266 imp** (vị trí TB `6.11`), còn *"xe cẩu 12 tấn"* / *"xe cẩu thùng 12 tấn"* đang giữ Top `2.1–2.3`.
* **Nhóm 15–22 tấn:** URL `/collections/xe-tai-gan-cau-15-tan` đạt **15 clicks / 723 imp** (pos `7.06`), *"xe cẩu 15 tấn"* (`69 imp`), *"cẩu 15 tấn"* (`54 imp`), *"xe cẩu thùng 15 tấn"* (`41 imp`), *"xe cẩu 20 tấn"* (`16 imp`, pos `5.44`).
* **Nhóm phụ kiện & đầu kéo (tỷ lệ click cao nhất):**
  * **Phụ kiện (`mâm quay toa`, `giỏ nâng người`, `rọ nâng người`, `bơm thủy lực`):** `818 imp`, **20 clicks** (CTR cao vượt trội).
  * **Đầu kéo gắn cẩu:** `46 + 36 imp` ở vị trí `2.58 – 3.96` (đặc biệt *"đầu kéo gắn cẩu Palfinger"* trên Suggest).

---

## 3. Ma trận phân vai tổng thể: Pillar – Collection – Blog/Cluster – Product

Để chấm dứt tình trạng ăn thịt từ khóa (như sự cố `xe tải gắn cẩu 15 tấn` vừa gặp giữa Page và Collection), mỗi loại trang trên Haravan chỉ được phép giữ **đúng 1 loại Intent**:

| Tầng | URL mẫu | Làm từ khóa gì? (Intent & Cú pháp) | CẤM làm từ khóa gì? | Vai trò trong hệ thống |
| :--- | :--- | :--- | :--- | :--- |
| **T1. Pillar Tổng** (`/pages/...`) | `/pages/xe-tai-gan-cau` | **Định nghĩa & Kiến thức nền:**<br>• `xe tải gắn cẩu là gì`<br>• `xe cẩu tự hành là gì`<br>• `xe cẩu thùng là gì`<br>• `cấu tạo`, `phân loại xe tải gắn cẩu` | Từ khóa trần để bán hàng (`xe tải gắn cẩu`), `mua`, `bảng giá`, `cách chọn` | Tổng hành dinh kiến thức, giải thích mọi khái niệm đồng nghĩa và tỏa link sang Collection + Pillar hãng + Cluster. |
| **T1b. Pillar Phân Khúc** (`/pages/...`) | `/pages/xe-tai-gan-cau-15-22-tan` | **Kiến thức kỹ thuật dải nặng:**<br>• `xe tải gắn cẩu 15–22 tấn`<br>• `chọn xe nền 8x4 10x4 gắn cẩu nặng`<br>• `cẩu siêu tải 20–22 tấn` | **KHÔNG tranh** từ khóa mua `"xe tải gắn cẩu 15 tấn"` với Collection | Trung tâm giải thích kỹ thuật & xe nền cho dải nặng 15–22T, hút link từ các xe tải nặng nhưng nhường từ `"15 tấn"` thương mại cho Collection. |
| **T2. Pillar Con Hãng** (`/pages/...`) | `/pages/cau-{hãng}` *(Kanglim, Soosan, Dongyang, Everdigm, Unic, Tadano, Palfinger, XCMG)* | **Thương hiệu & Kỹ thuật hãng:**<br>• `cẩu {hãng} là gì`<br>• `cẩu {hãng} của nước nào` *(xuất xứ)*<br>• `cách đọc mã {KS/SCS/SS/HLC...}`<br>• `các dòng cẩu {hãng}` | `mua`, `báo giá`, tên xe nền cụ thể, *"có tốt không"* *(trừ Kanglim tạm giữ)* | Xây EEAT cho từng hãng cẩu và chia link về Collection hãng + các Blog hub model. |
| **T3. Collection Tổng** (`/collections/...`) | `/collections/xe-tai-gan-cau` | **Thương mại trần (Intent mua toàn ngành):**<br>• `xe tải gắn cẩu`<br>• `mua / bán xe tải gắn cẩu`<br>• `xe cẩu tự hành` · `xe cẩu thùng` · `xe tải cẩu` | `"là gì"`, `"cấu tạo"`, `"bảng giá"` *(chỉ dùng nút/CTA báo giá, không ôm chữ "bảng giá")* | Đón khách có nhu cầu mua chung chưa chốt tải trọng hay hãng; lọc nhanh xuống Collection tải & hãng. |
| **T4. Collection Tải Trọng** (`/collections/...`) | `/collections/xe-tai-gan-cau-{N}-tan` *(3, 5, 7-8, 10-13, 15)* | **Thương mại theo sức nâng (gom đủ 4 từ đồng nghĩa):**<br>• `xe tải gắn cẩu {N} tấn`<br>• `xe cẩu tự hành {N} tấn`<br>• `cẩu tự hành {N} tấn`<br>• `xe cẩu thùng {N} tấn` · `xe cẩu {N} tấn` | Tên hãng (`Kanglim`, `Soosan`...), mã model (`KS5206`...), `"bảng giá"` | **Trang chủ lực kiếm khách mua theo tấn** (ví dụ `/collections/xe-tai-gan-cau-15-tan` phải là URL duy nhất giữ `"xe tải gắn cẩu 15 tấn"`). |
| **T5. Collection Hãng & Chuyên Đề** (`/collections/...`) | `/collections/{hãng}`<br>`/collections/dau-keo-gan-cau`<br>`/collections/phu-kien-xe-tai-gan-cau` | **Thương mại theo thương hiệu / kết cấu đặc biệt:**<br>• `xe tải gắn cẩu {hãng}` · `xe cẩu {hãng}`<br>• `đầu kéo gắn cẩu`<br>• `phụ kiện xe tải gắn cẩu` *(mâm quay toa, giỏ nâng)* | Mức tải cụ thể (`5–15 tấn` không nên kẹp vào Title nếu gây tranh với Collection tải), mã đơn lẻ, `"là gì"` | Đón khách đã chọn sẵn hãng cẩu hoặc loại xe chuyên biệt (đầu kéo / phụ kiện). |
| **T6. Blog Cluster** (`/blogs/news/...`) | `/blogs/news/...` | **1 bài = Đúng 1 câu hỏi / intent phụ:**<br>1. **Bảng giá:** `bảng giá xe cẩu {3\|5\|8\|12\|15} tấn`, `giá xe cẩu cũ`<br>2. **So sánh:** `so sánh cẩu 15 tấn`, `Soosan vs Kanglim`<br>3. **Tư vấn:** `kinh nghiệm chọn`, `chọn theo số chân 6x2 6x4 8x4`<br>4. **Pháp lý:** `đăng kiểm xe tải gắn cẩu`, `QCVN 09:2024`, `kiểm định rổ nâng` | Từ khóa thương mại trần của Collection (`xe tải gắn cẩu N tấn`), định nghĩa của Pillar | Bắt toàn bộ traffic tìm hiểu giá, so sánh, thủ tục đăng kiểm rồi dẫn phễu về Collection/Product. |
| **T7 & T7b. Blog Hub Model & EEAT** (`/blogs/news/...`) | `/blogs/news/cau-{hãng}-{mã}-{N}-tan`<br>`/blogs/news/cau-{hãng}-co-tot-khong` | • **Hub model:** `cẩu {hãng} {mã}`, thông số, biểu đồ tải (ví dụ `KS5206`, `SS3506`, `HLC-8016`)<br>• **EEAT:** `cẩu {hãng} có tốt không`, ưu nhược điểm, độ bền | Không lấy tên 1 xe nền cụ thể làm tiêu đề chính | Gom sức mạnh cho những model lắp trên nhiều xe nền (3–6 xe), tránh các trang Product tự ăn thịt nhau. |
| **T8. Product** (`/products/...`) | `/products/{xe-nen-gan-cau-ma}` | **Giao dịch cấu hình cụ thể:**<br>• `{xe nền + mã xe} gắn cẩu {hãng} {mã cẩu} {N tấn}` *(VD: `Chenglong LZ1310 gắn cẩu XCMG SQS350-5 15 tấn`)* | **CẤM** mở Title bằng `Xe cẩu N tấn` trần hoặc `Cẩu {hãng}` trần; cấm bảng so sánh đa hãng | Chốt đơn đúng cấu hình xe + cẩu khách đã chọn; đẩy link ngược lên Blog Hub model và Collection tải/hãng. |

---

## 4. Điểm mù & Cơ hội "Quick Wins" rút ra từ dữ liệu hiện tại

Dựa trên đối chiếu GSC ngày `14/12/2026` và audit [SKILL_Xe_Tai_Gan_Cau_Sitemap.md](file:///h:/My%20Drive/Download/SKILL_Xe_Tai_Gan_Cau_Sitemap.md), có **5 cơ hội bứt top nhanh nhất** anh nên ưu tiên làm ngay:

1. **Đánh mạnh biến thể `"xe cẩu tự hành"` & `"xe cẩu thùng"` vào Collection tải trọng:**
   * Riêng nhóm `"xe cẩu tự hành 3 tấn"` (`173 imp`, pos `4.95`) + `"cẩu tự hành 3 tấn"` (`98 imp`, pos `7.53`) + `"giá xe cẩu tự hành 3 tấn"` (`49 imp`) có lượng hiển thị cao hơn hẳn từ khóa `"xe tải gắn cẩu 3 tấn"`, nhưng nhiều URL lại đang đặt tên thuần `"xe tải gắn cẩu..."` và còn thiếu bài Blog Cluster **`bang-gia-xe-cau-3-tan`**.
2. **Cứu Collection `xe-tai-gan-cau-7-8-tan` (`483 imp`, pos `16.09`) & Collection Tổng (`pos 8.6`):**
   * Nhóm 8 tấn có nhu cầu cực lớn (`bang-gia-xe-cau-8-tan` đang kéo 43 clicks/1.858 imp), nhưng Collection `7-8-tan` lại bị kẹt ở trang 2 (`16.09`) vì Title chứa chữ `"chọn theo hãng cẩu & chassis"` (intent tư vấn). Đổi về đúng vai thương mại + ghép `"xe cẩu tự hành 8 tấn / xe cẩu 8 tấn"` sẽ kéo thứ hạng rất nhanh.
3. **Phân ranh dứt điểm cụm 15 tấn tránh ăn thịt Collection vs Pillar vs Hãng:**
   * Giữ `/collections/xe-tai-gan-cau-15-tan` sở hữu `"xe tải gắn cẩu 15 tấn"`; gỡ `"5–15 tấn"` khỏi đầu Title của `/collections/kanglim` và `/collections/xe-tai-gan-cau-hyundai-everdigm`; giữ `/pages/xe-tai-gan-cau-15-22-tan` ở vai Pillar kiến thức dải nặng `15–22 tấn`.
4. **Mở cụm `xe cẩu tự hành cũ` rõ ràng (đặc biệt 3.5 tấn cũ & 15 tấn cũ):**
   * GSC ghi nhận `giá xe cẩu tự hành 3.5 tấn cũ` (`166 imp`, pos `5.95`) và `xe cẩu tự hành 15 tấn cũ` (`3 clicks/14 imp`, pos `4.43`) — cần chốt quy hoạch giữa SKILL tổng và cụm cẩu cũ `6.6` để đón trọn nhu cầu này mà không loãng cẩu bánh lốp/xích cũ.
5. **Tối ưu nhóm Phụ kiện & Đầu kéo gắn cẩu (CTR cao, dễ lên Top 1–3):**
   * Các từ `đầu kéo gắn cẩu` / `xe đầu kéo gắn cẩu` đã đứng Top `2.58–3.96` nhưng bài Collection hiện dài kiểu Pillar (`2.859 từ`) — rút gọn lại đúng chuẩn Collection + tách phần kiến thức sang Blog sẽ rất dễ lên Top 1. Tương tự với cụm **giỏ/rọ nâng người & mâm quay toa**.
