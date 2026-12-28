#!/usr/bin/env python3
"""Dựng HTML Haravan từ file nội dung JSON, đúng mẫu đã duyệt.
  python cong-cu/dung_bai.py noi-dung/slug.json   → bai-dang/slug.html, in ra sha256
Khối hỗ trợ: xem cong-cu/HUONG_DAN.md"""
import hashlib, html, json, pathlib, re, sys
G = pathlib.Path(__file__).resolve().parent.parent
N, Y = "#1a3c6e", "#ffc107"
HALF = "flex:1 1 calc(50% - 8px);min-width:min(100%,260px);box-sizing:border-box;"
MAU = [("#e3f2fd", "#1976d2"), ("#e8f5e9", "#388e3c"), ("#fff8e1", "#f9a825"), ("#fce4ec", "#c2185b")]
BAR = ["#1a3c6e", "#3a70a9", "#5f94c9", "#f9a825", "#8fb4da", "#c9a227"]

def p(t, m="0 0 12px", c="#333"): return f'<p style="font-size:16px;line-height:1.7;color:{c};margin:{m};">{t}</p>'
def ps(x, c="#333", cuoi="0"):
    x = [x] if isinstance(x, str) else (x or [])
    return "\n".join(p(t, "0 0 12px" if i < len(x) - 1 else f"0 0 {cuoi}", c) for i, t in enumerate(x))
def h2(t, c=N, g=Y): return f'<h2 style="font-size:22px;line-height:1.35;font-weight:bold;color:{c};border-left:5px solid {g};padding:2px 0 2px 12px;margin:0 0 16px;">{t}</h2>'
def cap(t, c="#666"): return f'<p style="font-size:13px;line-height:1.5;color:{c};margin:8px 0 0;">{t}</p>' if t else ""
def ul(x): return '<ul style="margin:0;padding-left:20px;color:#333;line-height:1.75;font-size:16px;">' + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
def img(a, st): return f'<img src="{a["src"]}" alt="{html.escape(a["alt"])}" style="width:100%;display:block;object-fit:cover;{st}">'
def nut(pad, z, g):
    s = f"display:inline-block;color:#fff;text-decoration:none;padding:{pad};border-radius:8px;font-weight:bold;min-height:44px;line-height:24px;box-sizing:border-box;"
    return f'<div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;">\n<a href="https://zalo.me/0918666480" style="background:#0068ff;{s}">{z}</a>\n<a href="tel:0918666480" style="background:#28a745;{s}">{g}</a>\n</div>'
def sec(*x): return '<div style="margin-bottom:40px;">\n' + "\n".join(i for i in x if i) + "\n</div>"
def thanh(ds, mau=BAR):
    m = max(d["so"] for d in ds)
    return "\n".join(f'<div style="margin-bottom:14px;">\n<p style="margin:0 0 6px;font-size:15px;line-height:1.5;color:#333;"><strong style="color:{N};">{d["nhan"]}</strong> · {d["chu"]}</p>\n<div style="width:{max(d["so"]/m*100,1.5):.1f}%;height:24px;background:{d.get("mau") or mau[i%len(mau)]};border-radius:4px;"></div>\n</div>' for i, d in enumerate(ds))

def k_hero(b):
    so = "\n".join(f'<div style="flex:1 1 120px;min-width:120px;box-sizing:border-box;padding:4px 0 4px 14px;border-left:3px solid {Y};"><p style="margin:0;color:#fff;font-size:28px;line-height:1.1;font-weight:bold;">{v}<span style="font-size:15px;font-weight:bold;color:{Y};"> {u}</span></p><p style="margin:6px 0 0;color:#d5dfec;font-size:14px;line-height:1.4;">{l}</p></div>' for v, u, l in b["so"])
    anh = (img(b["anh"], "aspect-ratio:16/10;") + f'\n<div style="height:6px;background:{Y};"></div>') if b.get("anh") else f'<div style="height:6px;background:{Y};"></div>'
    if b.get("chu_thich"): anh += f'\n<p style="font-size:13px;line-height:1.5;color:#d5dfec;margin:10px 22px 0;">{b["chu_thich"]}</p>'
    return f'<div style="background:{N};border-radius:16px;overflow:hidden;margin-bottom:28px;">\n{anh}\n<div style="padding:24px 22px 26px;">\n<p style="margin:0 0 20px;color:#fff;font-size:22px;line-height:1.4;font-weight:bold;">{b["cau"]}</p>\n<div style="display:flex;flex-wrap:wrap;gap:20px 16px;">\n{so}\n</div>\n</div>\n</div>'
def k_mo(b):
    def o(t, x, n, c): return f'<div style="{HALF}background:{n};border-radius:12px;padding:18px 20px;">\n<p style="margin:0 0 8px;font-weight:bold;font-size:17px;color:{c};">{t}</p>\n{ul(x)}\n</div>'
    d = f'<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:stretch;">\n{o(b.get("ten_hop","Hợp với"), b["hop"], "#e8f5e9", "#1b5e20")}\n{o(b.get("ten_khong","Không hợp khi"), b["khong"], "#fdecea", "#b3261e")}\n</div>' if b.get("hop") else ""
    return sec(ps(b["doan"], cuoi="20px"), d)
def k_tim(b):
    t = [h2(b["h2"], "#5b21b6", "#7c3aed"), ps(b["doan"], "#3b0764", "18px")]
    if b.get("thanh"): t.append(thanh(b["thanh"], ["#7c3aed", "#b9a3dd", "#d6c8ee"]))
    if b.get("sau"): t.append(ps(b["sau"], "#3b0764"))
    t.append(cap(b.get("nguon"), "#6b5a86"))
    return '<div style="background:#f3e8ff;border-radius:14px;overflow:hidden;margin-bottom:40px;">\n' + (img(b["anh"], "aspect-ratio:16/10;") + "\n" if b.get("anh") else "") + '<div style="padding:22px 20px;">\n' + (f'<p style="font-size:13px;line-height:1.5;color:#6b5a86;margin:0 0 14px;">{b["chu_thich"]}</p>\n' if b.get("chu_thich") else "") + "\n".join(i for i in t if i) + "\n</div>\n</div>"
def k_thanh(b): return sec(h2(b["h2"]), ps(b.get("doan"), cuoi="16px"), f'<div style="background:#f5f7fa;border-radius:14px;padding:20px 20px 8px;margin-bottom:14px;">\n{thanh(b["thanh"])}\n</div>', ps(b.get("sau")), cap(b.get("nguon")))
def k_chu(b): return sec(h2(b["h2"]), ps(b["doan"]))
def k_anh(b):
    o = []
    for i, x in enumerate(b["muc"]):
        o.append(f'<div style="display:flex;flex-wrap:wrap;{"flex-direction:row-reverse;" if i % 2 else ""}gap:16px 24px;align-items:center;margin-bottom:{0 if i == len(b["muc"])-1 else 28}px;">\n<div style="flex:1 1 300px;min-width:min(100%,280px);box-sizing:border-box;">{img(x, "aspect-ratio:4/3;border-radius:14px;")}</div>\n<div style="flex:1 1 260px;min-width:min(100%,260px);box-sizing:border-box;">\n<h3 style="font-size:19px;line-height:1.4;font-weight:bold;color:{N};margin:0 0 8px;">{x["h3"]}</h3>\n{ps(x["doan"])}{cap(x.get("chu_thich"))}\n</div>\n</div>')
    return sec(h2(b["h2"]), ps(b.get("doan"), cuoi="18px"), *o)
def k_bang(b):
    r = []
    for gi, (g, hang) in enumerate(b["nhom"]):
        r.append(f'<tr><td colspan="2" style="padding:12px 16px;background:#e9eff6;color:{N};font-size:14px;{"border-top:2px solid "+N+";" if gi else ""}"><strong>{g}</strong></td></tr>')
        for i, (k, v) in enumerate(hang):
            e = "" if gi == len(b["nhom"]) - 1 and i == len(hang) - 1 else "border-bottom:1px solid #eee;"
            r.append(f'<tr style="background:{"#fafbfc" if i % 2 else "#fff"};"><td style="padding:11px 16px;{e}width:44%;color:#555;">{k}</td><td style="padding:11px 16px;{e}color:#222;font-weight:bold;">{v}</td></tr>')
    return sec(h2(b["h2"]), f'<div style="border:1px solid #dfe6ee;border-radius:14px;overflow-x:auto;">\n<div style="background:{N};color:#fff;padding:14px 16px;font-weight:bold;font-size:17px;">{b["ten"]}</div>\n<table style="width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;">\n' + "\n".join(r) + f'\n</table>\n<p style="font-size:12px;color:#777;padding:10px 16px;margin:0;">{b["nguon"]}</p>\n</div>', ps(b.get("sau")))
def k_luoi(b):
    n = len(b["cot"]); td = "padding:10px 12px;border-bottom:1px solid #eee;text-align:center;"
    h = f'<tr style="background:#e9eff6;color:{N};">' + "".join(f'<td style="{td}"><strong>{c}</strong></td>' for c in b["cot"]) + "</tr>"
    r = "\n".join(f'<tr style="background:{"#fafbfc" if i % 2 else "#fff"};">' + "".join(f'<td style="{td}{"color:#555;" if j == 0 else "color:#222;font-weight:bold;"}">{c}</td>' for j, c in enumerate(x)) + "</tr>" for i, x in enumerate(b["hang"]))
    return sec(h2(b["h2"]), ps(b.get("doan"), cuoi="16px"), f'<div style="border:1px solid #dfe6ee;border-radius:14px;overflow-x:auto;margin-bottom:14px;">\n<div style="background:{N};color:#fff;padding:14px 16px;font-weight:bold;font-size:17px;">{b["ten"]}</div>\n<table style="width:100%;min-width:{max(320, n*84)}px;border-collapse:collapse;font-size:15px;line-height:1.5;">\n{h}\n{r}\n</table>\n<p style="font-size:12px;color:#777;padding:10px 16px;margin:0;">{b["nguon"]}</p>\n</div>', ps(b.get("sau")))
def k_the(b): return sec(h2(b["h2"]), ps(b.get("doan"), cuoi="16px"), '<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:stretch;">\n' + "\n".join(f'<div style="{HALF}background:{MAU[i%4][0]};border-top:4px solid {MAU[i%4][1]};border-radius:12px;padding:20px;">\n<h3 style="margin:0 0 6px;font-size:18px;line-height:1.4;font-weight:bold;color:{N};">{t}</h3>\n{p(x,"0")}\n</div>' for i, (t, x) in enumerate(b["the"])) + "\n</div>")
def k_so(b):
    k = len(b["cau"]) - 1
    return sec(h2(b["h2"]), ps(b.get("doan"), cuoi="16px"), '<div style="background:#f5f7fa;border-radius:14px;padding:8px 20px;">\n' + "\n".join(f'<div style="display:flex;flex-wrap:nowrap;gap:14px;align-items:center;padding:14px 0;{"border-bottom:1px solid #dfe6ee;" if i < k else ""}"><span style="flex:0 0 36px;width:36px;height:36px;border-radius:50%;background:{N};color:#fff;font-weight:bold;font-size:17px;line-height:36px;text-align:center;">{i+1}</span><span style="font-size:16px;line-height:1.6;color:#333;">{q}</span></div>' for i, q in enumerate(b["cau"])) + "\n</div>")
def k_do(b): return f'<div style="background:#fef3f2;border-radius:12px;padding:20px 22px;margin-bottom:40px;">\n{h2(b["h2"], "#b3261e", "#dc3545")}\n{ul(b["muc"])}\n</div>'
def k_goi(b): return f'<div style="background:#fff3cd;border:1px solid {Y};border-radius:14px;padding:22px 20px;margin-bottom:40px;text-align:center;">\n<p style="margin:0 0 14px;font-weight:bold;color:#333;font-size:18px;line-height:1.45;">{b["cau"]}</p>\n{nut("12px 22px", b.get("zalo","Hỏi qua Zalo"), "Gọi 0918 666 480")}\n</div>'
def k_link(b): return sec(h2(b["h2"]), '<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:stretch;">\n' + "\n".join(f'<a href="{u}" style="flex:1 1 calc(50% - 6px);min-width:min(100%,240px);box-sizing:border-box;display:block;border:1px solid #cfdae6;border-radius:12px;padding:14px 16px;text-decoration:none;background:#fff;"><span style="display:block;font-size:14px;color:#666;margin-bottom:4px;">{s}</span><span style="display:block;font-size:16px;line-height:1.45;font-weight:bold;color:{N};">{t}</span></a>' for u, s, t in b["link"]) + "\n</div>")
def k_faq(b):
    k = len(b["cau"]) - 1
    return sec(h2(b["h2"]), "\n".join(f'<div style="{"border-bottom:1px solid #e3e8ee;" if i < k else ""}padding:16px 0;">\n<h3 style="font-weight:bold;color:{N};margin:0 0 6px;font-size:17px;line-height:1.45;">{q}</h3>\n{p(t,"0","#555")}\n</div>' for i, (q, t) in enumerate(b["cau"])))
def k_chot(b):
    a = lambda u, t: f'<a href="{u}" style="color:#ffd700;">{t}</a>'
    y = b.get("ly_do") or ["Đại lý/đơn vị lắp chính hãng, CO/CQ đầy đủ", "Kho xe đa dạng, sẵn giao theo từng thời điểm", "Tư vấn miễn phí đúng model/cấu hình", "Hỗ trợ vay 70–80% tới 60 tháng", "Đăng ký–đăng kiểm trọn gói 7–15 ngày", "Đào tạo vận hành tận nơi", "Bảo hành, bảo dưỡng chính hãng, hỗ trợ kỹ thuật toàn quốc"]
    lh = [("🌐 Website", a("https://www.vietnhatcorp.net", "www.vietnhatcorp.net")), ("🎯 Zalo", a("https://zalo.me/0918666480", "0918 666 480")), ("📞 Hotline", a("tel:0918666480", "0918 666 480")), ("📧 Email", a("mailto:chuyendungvietnhat@gmail.com", "chuyendungvietnhat@gmail.com")), ("▶️ Youtube", a("https://youtube.com/@chuyendungvietnhat", "youtube.com/@chuyendungvietnhat")), ("🏢 Địa chỉ", a("https://maps.google.com/?q=40+Ngo+Gia+Tu+Long+Bien+Ha+Noi", "40 Ngô Gia Tự, Long Biên, Hà Nội"))]
    v = "border-top:1px solid rgba(255,255,255,0.2);"
    d, m, n = b["ngay"].split("/")
    return f'<div style="background:{N};color:#fff;border-radius:16px;padding:28px 22px;margin-top:32px;">\n<p style="font-weight:bold;font-size:22px;line-height:1.4;margin:0 0 6px 0;">{b["cau"]}</p>\n<p style="margin:0 0 16px 0;opacity:0.9;">{b["phu"]}</p>\n<div style="margin-bottom:20px;">\n{nut("12px 24px","Nhận báo giá qua Zalo","Gọi ngay: 0918 666 480")}\n</div>\n<div style="{v}padding-top:16px;">\n<p style="font-weight:bold;margin:0 0 10px;">Tại sao chọn VietNhatCorp</p>\n<p style="margin:0 0 10px;opacity:0.92;line-height:1.7;">Công ty TNHH Ô tô Chuyên dùng Việt Nhật, thành lập 2019, đội ngũ trên 10 năm kinh nghiệm, 40 Ngô Gia Tự, Long Biên, Hà Nội.</p>\n' + "\n".join(f'<p style="margin:4px 0;">✅ {i}</p>' for i in y) + f'\n</div>\n<div style="{v}margin-top:16px;padding-top:16px;">\n' + "\n".join(f'<p style="margin:6px 0;">{k}: {x}</p>' for k, x in lh) + f'\n</div>\n<div style="{v}margin-top:16px;padding-top:12px;font-size:13px;opacity:0.85;">\n<p style="margin:4px 0;">Tags: {b["tags"]}</p>\n<p style="margin:4px 0;">(Trang cập nhật tháng {m}/{n})</p>\n<p style="margin:4px 0;">📅 Cập nhật lần cuối: {b["ngay"]}</p>\n</div>\n</div>'

def dung(d):
    c = f'color:{N};text-decoration:none;'
    bc = f'<div style="font-size:13px;color:#666;margin-bottom:14px;"><a href="/" style="{c}">Trang chủ</a> › ' + " › ".join(f'<a href="{u}" style="{c}">{t}</a>' for u, t in d["breadcrumb"][:-1]) + f' › <span style="color:#888;">{d["breadcrumb"][-1]}</span></div>'
    s = "\n".join([bc] + [globals()["k_" + b["loai"]](b) for b in d["khoi"]])
    for t in ("div", "p", "ul", "li", "span", "a", "table", "tr", "td", "h2", "h3", "strong"):
        if len(re.findall(f"<{t}[ >]", s)) != s.count(f"</{t}>"): sys.exit(f"LỆCH THẺ {t}")
    a = re.findall(r'<img src="([^"]+)"', s)
    if len(a) != len(set(a)): sys.exit("TRÙNG ẢNH")
    m = re.search(r"\[(?:Hình|Ảnh|Chèn|Tên)|CẦN BỔ|CẦN TẠO|Đang cập nhật", s, re.I)
    if m: sys.exit("CHỮ NHÁP: " + m.group())
    return s
if __name__ == "__main__":
    for f in sys.argv[1:]:
        f = pathlib.Path(f); s = dung(json.loads(f.read_text(encoding="utf-8")))
        o = G / "bai-dang" / (f.stem + ".html"); o.parent.mkdir(exist_ok=True); o.write_bytes(s.encode())
        w = len(re.sub(r"<[^>]+>", " ", s).split())
        print(o.name, "từ:", w, "ảnh:", s.count("<img"), "sha256:", hashlib.sha256(s.encode()).hexdigest())
