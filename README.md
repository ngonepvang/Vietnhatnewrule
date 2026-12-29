# Vietnhatnewrule — Kim Chỉ Nam Biên Tập & Chống Ăn Thịt Từ Khóa (`vietnhatcorp.net`)

> **LUẬT SỐ 1 — KHÔNG LÀM MẤT DỮ LIỆU:** đọc `LUAT_AN_TOAN_DU_LIEU.md` trước mọi lệnh ghi. Chưa sao lưu thì không ghi.
> **SỔ PHÂN VAI:** vai và từ khoá của từng URL tra ở `phan-vai-url.csv`, luật ở `PHAN_VAI_TU_KHOA_VIETNHATCORP.md`.
>
> **BẮT BUỘC ĐỌC TRƯỚC KHI VIẾT HOẶC SỬA BẤT KỲ BÀI VIẾT NÀO VỀ XE TẢI GẮN CẨU.**
> Mọi tác vụ viết mới, nâng cấp bài cũ, sửa Title/Meta hoặc đặt liên kết nội bộ trên `vietnhatcorp.net` đều phải đi qua quy trình dưới đây để tránh tuyệt đối việc các URL cũ – mới ăn thịt từ khóa lẫn nhau.

---

## 1. Quy trình 5 bước bắt buộc trước khi viết / sửa

1. **Đọc `00-LOAD-mrtu.md`** → nạp đúng bộ 5 file theo thứ tự: `mrtu-v6.0-core.md` → `Haravan.md` → `SKILL_Cach_Viet.md` → `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` → bản con `6.x` của hãng.
2. **Tra `phan-vai-url.csv`** (sổ chính, toàn web), rồi mới xem chi tiết cụm ở `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` mục 2 & 7:
   - Mỗi cụm từ khóa = **đúng 1 URL sở hữu duy nhất**.
   - Nếu cụm từ khóa đã có URL đang sống → **CẤM viết bài mới**, chỉ nâng cấp đúng URL đó.
3. **Kiểm tra Luật gom 4 từ đồng nghĩa:**
   - `xe tải gắn cẩu` = `xe cẩu tự hành` = `xe cẩu thùng` = `xe tải cẩu` là **1 thực thể duy nhất**.
   - Gom tất cả biến thể vào Title/H2/mở bài của **cùng 1 URL**, **CẤM** tách 2 URL riêng cho 2 cách gọi khác nhau của cùng 1 tải trọng hoặc cùng 1 hãng.
4. **Kiểm tra Ranh giới Intent (không giẫm chân giữa 4 tầng):**
   - **T1 Pillar (`/pages/xe-tai-gan-cau`, `/pages/cau-{hãng}`, `/pages/xe-tai-gan-cau-15-22-tan`):** Kiến thức nền (*là gì, phân loại, cấu tạo, xuất xứ, chọn xe nền*). **CẤM** đặt từ khóa thương mại trần (`xe tải gắn cẩu N tấn`) hoặc giá.
   - **T3–T5 Collection (`/collections/...`):** Trang bán hàng theo toàn ngành, theo tải trọng (`3`, `5`, `7-8`, `10-13`, `15` tấn), hoặc theo hãng. Riêng `/collections/xe-tai-gan-cau-15-tan` là **URL DUY NHẤT** sở hữu `"xe tải gắn cẩu 15 tấn"`. Không nhét bảng giá chi tiết hoặc bài kiến thức dài vào Collection.
   - **T6–T7 Blog / Cluster (`/blogs/news/...`):** **1 bài = đúng 1 câu hỏi** (*bảng giá N tấn, so sánh, tư vấn chọn, đăng kiểm/pháp lý, hub thông số model cẩu, đánh giá có tốt không*). Không spam từ khóa thương mại trần của Collection.
   - **T8 Product (`/products/...`):** Chốt cấu hình cụ thể `{xe nền + mã} gắn cẩu {hãng} {mã cẩu} {N tấn}`. **CẤM** mở Title bằng `Xe cẩu N tấn` hoặc `Cẩu {hãng}` trần.
5. **Kiểm tra Anchor Text & Link Canonical:**
   - Mọi link sản phẩm chỉ dùng `/products/{slug}` (tuyệt đối không dùng `/collections/{col}/products/{slug}`).
   - **Cấm tuyệt đối** lộ thuật ngữ SEO nội bộ (`"Pillar..."`, `"Cluster..."`, `"Hub..."`) trong anchor text hoặc nội dung hiển thị trên web.
6. **Cấm gắn Blog Tags hệ thống trên Haravan:**
   - Khi đăng mới hoặc cập nhật bất kỳ bài viết nào trong `/blogs/news/...`, **luôn để trống trường `Tags` (`""`)** trên Haravan Admin và API (`haravan_create_article` / `haravan_update_article`). Không để Haravan tự sinh các URL rác `/blogs/news/tagged/...` gây thin content và lỗi SEO.
7. **Tác giả bài `/blogs/...` luôn là Cao Hà** (`author: "Cao Hà"`), không để tên công cụ như `Antigravity MCP`.

---

## 2. Danh mục file trong kho quy chuẩn

| File | Vai trò |
| :--- | :--- |
| `LUAT_AN_TOAN_DU_LIEU.md` | Luật sao lưu, so bản cũ/mới, 301, khôi phục |
| `PHAN_VAI_TU_KHOA_VIETNHATCORP.md` | Kịch bản phân vai và chống ăn thịt toàn web |
| `phan-vai-url.csv` | Sổ phân vai: mỗi URL 1 dòng |
| `kiem_tra.py` | Kiểm bài trước khi ghi web, kiểm repo trước khi gộp |
| `00-LOAD-mrtu.md` | Bộ nạp & luật ưu tiên khi xung đột giữa các file |
| `mrtu-v6.0-core.md` | Quy chuẩn nội dung Mr Tú v6.0.16 (intent, chống ăn thịt, luật khuyết dữ liệu 10.1, Quality Gate C1–C25) |
| `Haravan.md` | Quy chuẩn HTML inline CSS Haravan v6.H.8 (bảng màu, khối HTML, định mức chữ, bảng kiểm P1–P22) |
| `SKILL_Cach_Viet.md` | Cách viết riêng cho Product, Cluster, Blog, Collection, Pillar; tác giả Cao Hà |
| `mau-product.html` | Bài Product mẫu đã duyệt (thân bài sạch) |
| `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` | Sitemap 10 tầng, Ma trận phân vai, Sổ đăng ký từ khóa & Danh sách xung đột cụm Xe tải gắn cẩu |
| `nghien-cuu-tu-khoa-xe-tai-gan-cau.md` | Báo cáo nghiên cứu từ khóa tổng thể (GSC + Google Suggest VN + phân vai đồng nghĩa) |
| `bo_tu_khoa_xe_tai_gan_cau.csv` | Bảng hạt giống từ khóa kèm số GSC thực tế để nạp Keyword Planner / Spineditor / Ahrefs |
| `mrtu-v6.1-everdigm.md` | Bản con 6.1 — Cụm cẩu Hyundai Everdigm |
| `mrtu-v6.2-soosan.md` | Bản con 6.2 — Cụm cẩu Soosan |
| `mrtu-v6.3-mam-quay-toa.md` | Bản con 6.3 — Cụm mâm quay toa & phụ tùng |
| `mrtu-v6.4-kanglim.md` | Bản con 6.4 — Cụm cẩu Kanglim |
| `mrtu-v6.5-dongyang.md` | Bản con 6.5 — Cụm cẩu Dongyang |
| `mrtu-v6.6-cau-cu.md` | Bản con 6.6 — Cụm cẩu lốp / cẩu xích cũ |
| `SKILL_Xe_Cuu_Hoa_Sitemap.md` | Sitemap cụm xe cứu hỏa |
| `SKILL_May_Xuc_LiuGong_Sitemap.md` | Sitemap cụm máy xúc đào LiuGong (22–81 tấn), tách khỏi cụm cẩu lốp LiuGong |
