---
name: mrtu-may-xuc-liugong-sitemap
description: Skill chuẩn SEO, Sitemap, phân vai từ khóa và thông số kỹ thuật gốc từ catalogue PDF cho cụm Máy xúc đào bánh xích LiuGong (22–81 tấn) trên vietnhatcorp.net, tách biệt hoàn toàn với cụm Cẩu lốp LiuGong để chống ăn thịt từ khóa.
version: 1.0.0
updated: 2026-12-28
domain: https://vietnhatcorp.net
canonical_pillar: /pages/may-xuc-dao-liugong
canonical_collection: /collections/may-xuc-dao-liugong
---

# SKILL & SITEMAP CỤM MÁY XÚC ĐÀO LIUGONG — VIETNHATCORP

Tài liệu chuẩn hóa cấu trúc điều hướng, ma trận phân vai từ khóa, danh mục 7 mẫu máy xúc đào bánh xích LiuGong (đợt 1: `922E`, `925E`, `933EHD`, `939E`, `952EHD`, `965F`, `975F`) và nguyên tắc tách biệt khỏi cụm **Cẩu lốp LiuGong** hiện hữu (`/collections/liugong`, `/pages/cau-lop-liugong`).

> **Nguyên tắc an toàn & chống ăn thịt:** Mọi URL dưới đây đều đã được khai báo trong `phan-vai-url.csv`. Khi thay đổi vai trang hoặc từ khóa chính, `phan-vai-url.csv` luôn là nguồn thắng.

---

## 1. Sơ đồ kiến trúc Hub & Spoke

```mermaid
graph TD
    Home["Trang chủ (vietnhatcorp.net)"] --> Pillar["Pillar kiến thức: /pages/may-xuc-dao-liugong"]
    Home --> Col["Collection thương mại: /collections/may-xuc-dao-liugong"]
    Pillar <--> Col
    Pillar -.->|Liên kết chéo cùng hãng| CranePillar["Pillar cẩu lốp LiuGong: /pages/cau-lop-liugong"]
    Col -.->|Liên kết chéo cùng hãng| CraneCol["Collection cẩu lốp LiuGong: /collections/liugong"]

    subgraph DONG_E["DÒNG E (22–49,5 TẤN — XÂY DỰNG & HẠ TẦNG)"]
        Col --> P922["922E (22T, 1,0 m³): /products/may-xuc-dao-liugong-922e"]
        Col --> P925["925E (25,5T, 1,3 m³): /products/may-xuc-dao-liugong-925e"]
        Col --> P933["933EHD (33,6T, 1,6 m³): /products/may-xuc-dao-liugong-933ehd"]
        Col --> P939["939E (37T, 1,9 m³): /products/may-xuc-dao-liugong-939e"]
        Col --> P952["952EHD (49,5T, 2,6 m³): /products/may-xuc-dao-liugong-952ehd"]
    end

    subgraph DONG_F["DÒNG F (66–81 TẤN — MỎ & KHAI THÁC ĐÁ)"]
        Col --> P965["965F (66T, 4,1 m³): /products/may-xuc-dao-liugong-965f"]
        Col --> P975["975F (81T, 4,6–5,6 m³): /products/may-xuc-dao-liugong-975f"]
    end

    subgraph CLUSTER_BLOG["CLUSTER GIẢI QUYẾT 1 CÂU HỎI (author: Cao Hà, tags: rỗng)"]
        Pillar --> B1["Báo giá & cách đọc cấu hình: /blogs/news/bang-gia-may-xuc-dao-liugong"]
        Pillar --> B2["Chọn cỡ máy & gầu: /blogs/news/cach-chon-may-xuc-dao-liugong-theo-co-gau"]
        Pillar --> B3["So sánh dòng E và F: /blogs/news/so-sanh-may-xuc-dao-liugong-dong-e-va-f"]
        Pillar --> B4["Bảo dưỡng Cummins & thủy lực: /blogs/news/bao-duong-may-xuc-dao-liugong-dong-co-cummins"]
    end
```

---

## 2. Ranh giới tách biệt với cụm Cẩu lốp LiuGong

| Cụm | URL Collection | URL Pillar | Từ khóa độc quyền | Tuyệt đối cấm nhắm |
| --- | --- | --- | --- | --- |
| **Cẩu lốp LiuGong** (đã live) | `/collections/liugong` | `/pages/cau-lop-liugong` | `"cẩu lốp LiuGong"`, `"cách đọc mã LTC LiuGong"` | `"máy xúc LiuGong"`, `"máy xúc đào LiuGong"` |
| **Máy xúc đào LiuGong** (cụm này) | `/collections/may-xuc-dao-liugong` | `/pages/may-xuc-dao-liugong` | `"máy xúc đào LiuGong"`, `"máy xúc đào LiuGong là gì"` | `"cẩu lốp LiuGong"`, `"máy xúc đào điện XCMG"` |
| **Máy xúc đào điện XCMG** (đã live) | `/collections/xe-tai-dien-viet-nam` | `/pages/xe-tai-dien` | `"máy xúc đào điện xcmg xe215ev"` | `"máy xúc đào LiuGong"` |

> **Lưu ý:** Giữ nguyên slug `/collections/liugong` cho cụm cẩu lốp để không làm mất hạng đang có (vị trí TB 4,4 trên GSC). Không gộp máy xúc vào `/collections/liugong`.

---

## 3. Ma trận phân vai 13 URL đợt 1

| Loại | URL | Vai | Từ khóa chính | Biến thể gom chung | Link lên bắt buộc |
| --- | --- | --- | --- | --- | --- |
| Page | `/pages/may-xuc-dao-liugong` | Pillar | cách đọc mã máy xúc đào liugong | máy xúc đào liugong là gì; phân loại máy xúc đào liugong | `/collections/may-xuc-dao-liugong` |
| Collection | `/collections/may-xuc-dao-liugong` | Collection | máy xúc đào liugong | máy xúc liugong; máy đào bánh xích liugong; mua máy xúc liugong | `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-922e` | Product | máy xúc đào liugong 922e | máy xúc liugong 922e 22 tấn; clg922e | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-925e` | Product | máy xúc đào liugong 925e | máy xúc liugong 925e 25 tấn; clg925e | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-933ehd` | Product | máy xúc đào liugong 933ehd | máy xúc liugong 933ehd 33 tấn; clg933ehd | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-939e` | Product | máy xúc đào liugong 939e | máy xúc liugong 939e 37 tấn; clg939e | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-952ehd` | Product | máy xúc đào liugong 952ehd | máy xúc liugong 952ehd 50 tấn; clg952ehd | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-965f` | Product | máy xúc đào liugong 965f | máy xúc liugong 965f 66 tấn; clg965f | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Product | `/products/may-xuc-dao-liugong-975f` | Product | máy xúc đào liugong 975f | máy xúc liugong 975f 81 tấn; clg975f | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Blog | `/blogs/news/bang-gia-may-xuc-dao-liugong` | Cluster giá | giá máy xúc đào liugong | bảng giá máy xúc đào liugong; báo giá máy xúc liugong | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Blog | `/blogs/news/cach-chon-may-xuc-dao-liugong-theo-co-gau` | Cluster tư vấn | cách chọn máy xúc đào liugong | chọn máy xúc theo cỡ gầu; chọn máy đào 22 đến 81 tấn | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Blog | `/blogs/news/so-sanh-may-xuc-dao-liugong-dong-e-va-f` | Cluster so sánh | so sánh máy xúc liugong dòng e và f | máy xúc liugong e khác f chỗ nào | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |
| Blog | `/blogs/news/bao-duong-may-xuc-dao-liugong-dong-co-cummins` | Cluster kỹ thuật | bảo dưỡng máy xúc đào liugong | bảo dưỡng động cơ cummins máy xúc; thay dầu thủy lực liugong | `/collections/may-xuc-dao-liugong` ; `/pages/may-xuc-dao-liugong` |

---

## 4. Bảng số cốt lõi 7 mẫu đợt 1 (trích catalogue PDF)

| Model | Trọng lượng (kg) | Gầu chuẩn (m³) | Động cơ & công suất định mức | Sâu đào tối đa (mm) | Tầm với tối đa (mm) | Lưu lượng bơm chính (L/phút) | Lực đào gầu ISO (kN) |
| --- | ---: | :---: | --- | ---: | ---: | :---: | ---: |
| **922E** | 22.000 | 1,0 | Cummins QSB7 · 124 kW (166 hp) @ 2.050 rpm | 6.562 | 9.880 | 2 × 224 | 152,5 |
| **925E** | 25.500 | 1,3 | Cummins QSB7 · 140 kW (188 hp) @ 2.050 rpm | 6.925 | 10.270 | 2 × 240 | 165 |
| **933EHD** | 33.600 | 1,6 | Cummins QSB7 · 169 kW (227 hp) @ 2.050 rpm | 7.300 | 10.653 | 2 × 266 | 203 |
| **939E** | 37.000 | 1,9 | Cummins L9PLUST3 · 214 kW (287 hp) @ 2.100 rpm | 6.730 | 10.800 | 2 × 300 | 232 |
| **952EHD** | 49.500 | 2,6 | Cummins QSM11 · 280 kW (375 hp) @ 2.000 rpm | 6.521 | 10.625 | 2 × 380 | 290 |
| **965F** | 66.000 | 4,1 | Cummins QSM15 · 563 kW (755 hp) @ 2.100 rpm | 7.677 | 11.823 | 2 × 510 | 360 |
| **975F** | 81.000 | 4,6–5,6 | Cummins QSM15 77C · 563 kW @ 2.100 rpm | 7.400 | 12.220 | 2 × 540 | 384 |

### Lưu ý lỗi in trong catalogue PDF nguồn (KHÔNG chép vào bài)
- **925E:** Dòng `"B Chiều rộng vận chuyển = 3.200 mm"` trong PDF có nhãn dễ nhầm với chiều cao vận chuyển (trong khi `D Chiều rộng gầm = 3.190 mm` và `J Chiều cao cabin = 3.190 mm`). Đã bỏ dòng `B` khỏi bảng thông số bài viết.
- **975F:** Dòng `"B Chiều cao vận chuyển = 13.086 mm"` trong PDF bị in lặp đúng số chiều dài vận chuyển (`A = 13.086 mm`). Đã bỏ dòng `B` khỏi bảng thông số bài viết.

---

## 5. Lộ trình mở rộng đợt 2 (đã khảo sát danh mục, chưa tạo URL)
- **Máy xúc đào bánh lốp & mini:** `906FW`, `W915E` (khi có catalogue chuẩn).
- **Máy xúc đào cỡ siêu lớn & gắp vật liệu:** `990F`, `943EMH`, `973FMH`.
- **Máy xúc đào điện:** `922FE` (pin / 3 pha), `939FE` (3 pha), `960FE`, `953FEMH` (lưu ý tách rõ khỏi `/products/may-xuc-dao-dien-xcmg-xe215ev`).
- **Máy xúc lật LiuGong:** tách cụm riêng `/pages/may-xuc-lat-liugong` và `/collections/may-xuc-lat-liugong` (không gộp chung máy xúc đào).
- **Thiết bị làm đường có sẵn PDF trong thư mục Drive:** Máy lu `6614E` (14 tấn) và Máy ủi `B160C` (17 tấn) — tách cụm riêng khi triển khai.

---

## 6. Quy chuẩn kỹ thuật & hình ảnh
- **Giá sản phẩm:** Ô Price trên Haravan để `0` (web hiện *"Liên hệ"*); cấm viết `"0đ"` và cấm đặt giá giả khi chưa có báo giá chốt.
- **Blog/Cluster:** Luôn truyền `author: "Cao Hà"`, `tags: ""` (để trống).
- **Ảnh sản phẩm:** Chuẩn **4:3 (`1200×900` px)**, **không bù mờ điểm ảnh (no blur padding)**, nén JPG khoảng **~160 KB**, không dính logo/watermark đơn vị khác (`ecocar`, `ecoauto`, `Hải Âu`...), giữ nguyên logo chính hãng `LIUGONG` trên thân máy. Mỗi ảnh dùng tối đa 1 lần trong cùng một bài.
- **Liên kết canonical:** Mọi link sản phẩm dùng `/products/{slug}`, không lồng `/collections/.../products/...`. Không dùng chữ `"Pillar"`, `"Cluster"`, `"Hub"` làm anchor hiển thị.
