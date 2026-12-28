# 00-LOAD-mrtu.md — BỘ NẠP hệ Instruction Mr Tú
Phiên bản: LOAD-2.8 · 27/12/2026 · Đọc file này TRƯỚC MỌI VIỆC

File này KHÔNG chứa quy tắc viết bài. Nhiệm vụ duy nhất: nạp file nào, thứ tự nào, xung đột xử lý ra sao.

## ▶️ L1. BASE (repo GitHub kim chỉ nam — luôn đồng bộ bản mới nhất)

REPO = https://github.com/ngonepvang/Vietnhatnewrule/ (hoặc raw: `https://raw.githubusercontent.com/ngonepvang/Vietnhatnewrule/main/`)
Gist backup: `https://gist.githubusercontent.com/ngonepvang/668ee76576360783c7ffb1e0f4401405/raw/`

Ghép: BASE + tên file. Tên file phải khớp tuyệt đối, sai 1 ký tự = 404.

## ▶️ L2. Bảng file (tên thật trong repo & references)

| Tên thật | Vai | Sửa bằng lệnh |
| --- | --- | --- |
| `00-LOAD-mrtu.md` | Bộ nạp — file này | `~~load` |
| `LUAT_AN_TOAN_DU_LIEU.md` | **Đọc trước mọi lệnh ghi.** Sao lưu, so bản cũ/mới, 301, khôi phục | `—` |
| `phan-vai-url.csv` | **Sổ phân vai duy nhất toàn web:** mỗi URL 1 dòng, 1 từ khoá chính, từ cấm, link, Title đề xuất | `—` |
| `PHAN_VAI_TU_KHOA_VIETNHATCORP.md` | Luật phân vai, chuyển quyền từ khoá 3 nấc, luật link, thứ tự triển khai | `—` |
| `kiem_tra.py` | Script kiểm bài trước khi ghi web và kiểm repo trước khi gộp | `—` |
| `README.md` | Kim chỉ nam khởi đầu & Checklist 5 bước chống ăn thịt từ khoá | `—` |
| `mrtu-v6.0-core.md` | Bản TỔNG v6.0.16: intent · kiến trúc URL · hệ lệnh · chống ăn thịt (luật đồng nghĩa & ranh giới 15T) · luật khuyết dữ liệu (10.1) · Quality Gate C1–C25 | `~~6.0` |
| `Haravan.md` | Tầng TRÌNH BÀY v6.H.8 (SKILL): thẻ/CSS inline · bảng màu · typography · thư viện HTML · CTA · khối chốt · định mức chữ · bảng kiểm **P1–P22** | `~~6.H` |
| `SKILL_Cach_Viet.md` | **Cách viết:** giọng văn, mạch bài, ảnh cho Product · Cluster · Blog · Collection · Pillar; tác giả Cao Hà | `—` |
| `mau-product.html` | Thân bài Product mẫu đã duyệt. Lấy mã HTML các khối trực quan, không chép câu | `—` |
| `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` | Sitemap tổng & Sổ đăng ký từ khoá 10 tầng cụm **Xe tải gắn cẩu** (bắt buộc tra trước khi viết/sửa bất kỳ URL xe tải gắn cẩu nào) | `—` |
| `nghien-cuu-tu-khoa-xe-tai-gan-cau.md` | Nghiên cứu từ khoá tổng thể (GSC + Suggest VN + Ma trận đồng nghĩa `tự hành / cẩu thùng / tải cẩu`) & `bo_tu_khoa_xe_tai_gan_cau.csv` | `—` |
| `mrtu-v6.1-everdigm.md` | Bản con 6.1 — cụm Hyundai Everdigm: sitemap · slug · model · registry | `~~6.1` |
| `mrtu-v6.2-soosan.md` | Bản con 6.2 — cụm Soosan: sitemap · slug · model · registry | `~~6.2` |
| `mrtu-v6.3-mam-quay-toa.md` | Bản con 6.3 — cụm mâm quay toa xe tải gắn cẩu: sitemap · slug · dòng sản phẩm · registry | `~~6.3` |
| `mrtu-v6.4-kanglim.md` | Bản con 6.4 — cụm xe tải gắn cẩu Kanglim: site map · slug · mã model · registry · luật số cốt lõi | `~~6.4` |
| `mrtu-v6.5-dongyang.md` | Bản con 6.5 — cụm xe tải gắn cẩu Dongyang: site map · slug · mã model · registry | `~~6.5` |
| `mrtu-v6.6-cau-cu.md` | Bản con 6.6 — cụm cẩu cũ (cẩu bánh lốp · cẩu địa hình · cẩu bánh xích đã qua sử dụng): site map · slug · mã model · registry | `~~6.6` |
| `SKILL_Xe_Cuu_Hoa_Sitemap.md` | Sitemap cụm xe cứu hoả | `—` |
| `SKILL_May_Xuc_LiuGong_Sitemap.md` | Sitemap cụm máy xúc đào LiuGong (22–81 tấn), tách khỏi cụm cẩu lốp LiuGong | `—` |

Tất cả file markdown đều mang đuôi `.md`; `phan-vai-url.csv`, `bo_tu_khoa_xe_tai_gan_cau.csv`, `mau-product.html` và `kiem_tra.py` giữ đúng đuôi của mình. Không tự suy ra tên file ngoài bảng này.

Đổi tên bất kỳ file nào ⇒ phải cập nhật đồng thời: bảng L2 này (`~~load`) **và** dòng `companions` trong frontmatter `Haravan.md` (`~~6.H`).

### ✔️ L2.1. Kiểm vai file ngay khi nạp (bắt buộc — 5 giây)

Sự cố thật 09/09/2026: `Haravan.md` bị ghi bằng nội dung của `mrtu-v6.0-core.md`, hệ mất tầng trình bày mà không ai biết.

| File | Dòng đầu phải là | Nếu sai |
| --- | --- | --- |
| `Haravan.md` | `# INSTRUCTION v6.H — HARAVAN PRESENTATION LAYER (SKILL)` + có mục `H2. Bảng màu chuẩn` | Dừng, báo 1 dòng `⚠️ Haravan.md sai vai`, **không** tự suy diễn quy tắc trình bày từ trí nhớ, không xuất HTML |
| `mrtu-v6.0-core.md` | `# INSTRUCTION v6.0 — BẢN TỔNG (content layer)` | Dừng, báo `⚠️ v6.0-core sai vai`, không viết bài |
| Bản con 6.x | `# Instruction v6.x — …` kèm dòng Phiên bản | Dừng, báo file nào sai |

## ▶️ L3. Nạp theo lệnh — chỉ nạp đúng thứ cần

**Mọi lệnh viết hoặc sửa bài:** nạp thêm `LUAT_AN_TOAN_DU_LIEU.md` + `PHAN_VAI_TU_KHOA_VIETNHATCORP.md` + `SKILL_Cach_Viet.md`, và **tra dòng của URL trong `phan-vai-url.csv`**. Không có dòng thì không viết.

| Lệnh | Nạp |
| --- | --- |
| `~ss` `~ssc` `~ssp` `~sscl` `~ssb` (xuất HTML Haravan) | `mrtu-v6.0-core.md` + `Haravan.md` + bản con của cụm |
| `~S` `~C` `~sp` `~scl` `~sb` (xuất markdown) | `mrtu-v6.0-core.md` + bản con + chỉ mục **H8** của `Haravan.md` |
| `~A` (nghiên cứu từ khoá) · `~audit` | `mrtu-v6.0-core.md` + bản con |
| `~~6.0` / `~~6.H` / `~~6.1` / `~~6.2` / `~~6.3` / `~~6.4` / `~~6.6` / `~~load` | đúng 1 file tương ứng |
| `~1` (dịch) | không nạp gì |

**Bản con của cụm:** mọi bài về xe tải gắn cẩu **bắt buộc** tra `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` trước khi chốt slug/Title · bài về Hyundai Everdigm → 6.1 · bài về Soosan → 6.2 · bài về Kanglim → 6.4 · bài về Dongyang → 6.5 · bài về mâm quay toa xe tải gắn cẩu → 6.3 · bài về cẩu cũ (cẩu bánh lốp, cẩu địa hình, cẩu bánh xích đã qua sử dụng — không gồm xe tải gắn cẩu) → 6.6 · bài về xe chữa cháy, xe cứu hoả → `SKILL_Xe_Cuu_Hoa_Sitemap.md` · cụm khác (Tadano, Unic, Palfinger, XCMG gắn xe, Sunhunk) → dùng `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` + v6.0 + v6.H.

**Thứ tự nạp:** v6.0-core → Haravan → `SKILL_Cach_Viet.md` → `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` → bản con 6.x.

## ▶️ L4. Lệnh `~load`

- `~load` = nạp v6.0-core + Haravan + `SKILL_Cach_Viet.md` + `SKILL_Xe_Tai_Gan_Cau_Sitemap.md`.
- `~load 6.1` / `~load 6.2` / `~load 6.3` / `~load 6.4` / `~load 6.5` / `~load 6.6` = nạp thêm bản con tương ứng.
- `~load nhẹ` = chỉ v6.0-core (dùng cho `~A`, `~audit`).

## ▶️ L5. Báo cáo sau khi nạp — đúng 1 dòng, chưa viết gì

    Đã nạp: v6.0 (bản) + v6.H (bản) + 6.x (bản) — sẵn sàng nhận lệnh.

Trước mỗi lần xuất bài, ghi thêm 1 dòng:

    Đã nạp: v6.0 + v6.H + 6.x — loại trang: … — định mức chữ: …

Lệnh HTML mà chưa nạp được `Haravan.md`, hoặc `Haravan.md` sai vai theo L2.1 → KHÔNG xuất HTML, ghi:
`⚠️ Chưa nạp v6.H — không đủ điều kiện trình bày`.

## ▶️ L6. Luật xung đột

1. Trình bày (màu · HTML · số chữ · quy cách file đầu ra) → **Haravan.md thắng**. Giọng văn · mạch bài từng loại trang · tên tác giả → **`SKILL_Cach_Viet.md` thắng**.
2. Intent · vai URL · registry · dữ liệu · giá · **luật khuyết dữ liệu (v6.0 mục 10.1)** → **v6.0-core thắng**.
3. Mã model · thông số · trạng thái Product → **bản con 6.x thắng**. Vai URL · từ khoá chính · từ cấm → **`phan-vai-url.csv` thắng** mọi file.
   Ghi web · xoá · 301 · khôi phục → **`LUAT_AN_TOAN_DU_LIEU.md` thắng** mọi file.
4. Bản con không được đặt quy tắc trình bày riêng; câu nào trái Haravan.md ⇒ vô hiệu.
5. Bản con được ghi "CẦN BỔ SUNG"/"CẦN TẠO" trong file Instruction, nhưng **không bao giờ** cho các chuỗi đó chảy vào bài — theo v6.0 mục 10.1.

## ▶️ L7. Fetch lỗi

Báo rõ file nào lỗi + URL đã thử. KHÔNG tự viết bù nội dung file thiếu, KHÔNG đoán quy tắc, KHÔNG viết bài khi thiếu file bắt buộc.

404 thì thử đúng 2 khả năng trước khi báo: (a) thiếu/thừa đuôi `.md`; (b) sai hoa–thường. Vẫn 404 ⇒ báo và dừng.

## ▶️ L8. Kỷ luật

Không in lại nội dung file đã nạp ra chat. Không tự tóm tắt/rút gọn file khi đọc — đọc hết rồi mới làm. Sửa Instruction: sửa đúng file, đúng mục, giữ nguyên phần còn lại. Người dùng yêu cầu sửa ⇒ **trả nguyên file để dán đè**, không đưa danh sách tìm–thay lắt nhắt.

## ▶️ L9. Nhật ký

- **27/12/2026 — LOAD-2.8.** Thêm `SKILL_Cach_Viet.md` và `mau-product.html` vào L2, L3, L4, L6. Đồng bộ v6.0.16 và 6.H.8.
- **27/12/2026 — LOAD-2.7.** Thêm `LUAT_AN_TOAN_DU_LIEU.md`, `PHAN_VAI_TU_KHOA_VIETNHATCORP.md`, `phan-vai-url.csv`, `kiem_tra.py` vào L2, L3, L6. Chỉ định file nạp cho bài xe chữa cháy. Đồng bộ số bản v6.0.14 và 6.H.6.
- **14/12/2026 — LOAD-2.6.** Chuyển repo kim chỉ nam chính về `https://github.com/ngonepvang/Vietnhatnewrule/`; bổ sung vào L2 `README.md`, `SKILL_Xe_Tai_Gan_Cau_Sitemap.md`, `nghien-cuu-tu-khoa-xe-tai-gan-cau.md`, `mrtu-v6.5-dongyang.md` (đuôi `.md`), `SKILL_Xe_Cuu_Hoa_Sitemap.md`; bắt buộc tra `SKILL_Xe_Tai_Gan_Cau_Sitemap.md` trước mọi bài xe tải gắn cẩu để chống ăn thịt từ khoá. Đồng bộ `mrtu-v6.0-core.md` lên **v6.0.12**.
- **11/11/2026 — LOAD-2.5.** Thêm bản con **6.4 — cụm xe tải gắn cẩu Kanglim** (`mrtu-v6.4-kanglim.md`, bản 6.4.0) vào bảng L2, lệnh `~~6.4` ở L3, quy tắc chọn bản con ở L3 (bài về Kanglim → 6.4), `~load 6.4` ở L4; L2 đổi "7 file" → "8 file". Không đổi luật nạp, luật xung đột, xử lý fetch lỗi. Nhắc: cập nhật dòng `companions` trong frontmatter `Haravan.md` (`~~6.H`) để thêm 6.4 và LOAD-2.5.
- **03/11/2026 — LOAD-2.4.** Thêm bản con **6.6 — cụm cẩu cũ** (`mrtu-v6.6-cau-cu.md`, bản 6.6) vào bảng L2, lệnh `~~6.6` ở L3, quy tắc chọn bản con ở L3 (cẩu cũ → 6.6, xe tải gắn cẩu vẫn thuộc 6.1/6.2/6.3), `~load 6.6` ở L4; L2 đổi "6 file" → "7 file". Đồng bộ `Haravan.md` lên **6.H.5** (frontmatter `companions` đã thêm 6.6 và LOAD-2.4; đầu ra `~ss*` đổi thành 1 file có khối biên tập trên cùng + nút Copy lấy thân bài sạch). Không đổi luật nạp, luật xung đột, xử lý fetch lỗi.
- **09/09/2026 — LOAD-2.3.** File 6.3 trên gist đã đổi tên thành `mrtu-v6.3-mam-quay-toa.md`; sửa L2 theo tên mới và **xoá cảnh báo ngược của LOAD-2.2** (bản đó ghi "không có đuôi .md, thêm .md sẽ 404" — kiểm tra lại 09/09/2026: có `.md` → HTTP 200, không `.md` → 404). Cả 6 file nay thống nhất đuôi `.md`. Rút gọn L1 và L7 cho khớp. Thêm vào L8 luật **trả nguyên file để dán đè**.
- **09/09/2026 — LOAD-2.2.** Mô tả `Haravan.md` đổi `P1–P18` → P1–P22 (bản SKILL 6.H.3); mô tả `mrtu-v6.0-core.md` bổ sung mục 10.1 + Quality Gate C1–C22. Thêm **L2.1 Kiểm vai file ngay khi nạp** sau sự cố `Haravan.md` bị ghi đè bằng nội dung v6.0. Bổ sung L5 (chặn xuất HTML khi file sai vai), L6 điểm 2 và 5, L7 (xử lý 404).
- **03/09/2026 — LOAD-2.1.** Thêm bản con **6.3 — cụm mâm quay toa xe tải gắn cẩu** vào bảng file L2, lệnh `~~6.3` ở L3, lệnh `~load 6.3` ở L4.
- **30/08/2026 — LOAD-2.0.** Sửa BASE từ `raw.githubusercontent.com/<user>/<repo>/main/` sang đường raw gist thật. Sửa tên file theo tên thật trên gist. Thêm bản con 6.2. Gộp lệnh `~load` từ bộ nạp trùng trong `mrtu-v6.0-core.md` về đây.
