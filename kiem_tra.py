#!/usr/bin/env python3
"""Kiểm tra an toàn dữ liệu.
  python kiem_tra.py noi-dung cu.html moi.html   so bản cũ và bản mới của một bài
  python kiem_tra.py van-phong moi.html          kiểm tiêu đề và câu văn mẫu của bài mới
  python kiem_tra.py repo                        kiểm các file trong repo này
Mã thoát 1 = có lỗi CHẶN."""
import csv, html, pathlib, re, subprocess, sys

try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
loi = 0
def chan(m):
    global loi; loi = 1; print("CHẶN:", m)
def bao(m): print("CẢNH BÁO:", m)

DV = r"(?:tấn|kg|mm|cm|km|m³|m3|m|lít|l/s|l|hp|ps|kw|kn\.?m|mpa|cc|tỷ|triệu|ha|khối|chỗ|đốt|%)"
def chu(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", s))).strip()
def so(s): return {re.sub(r"\s+", "", x).lower() for x in re.findall(rf"\d[\d.,]*\s*{DV}(?![\w])", chu(s), re.I)}
def attr(s, tag, a): return set(re.findall(rf"<{tag}\b[^>]*?\b{a}\s*=\s*[\"']([^\"']+)", s, re.I))
def ds(x): return "; ".join(sorted(x)[:15]) + (f" … (+{len(x)-15})" if len(x) > 15 else "")

def noi_dung(cu, moi):
    a, b = (pathlib.Path(p).read_text(encoding="utf-8-sig") for p in (cu, moi))
    la, lb = attr(a, "a", "href"), attr(b, "a", "href")
    noi = lambda s: {re.sub(r"^https?://(www\.)?vietnhatcorp\.net", "", x) for x in s if re.match(r"(https?://(www\.)?vietnhatcorp\.net)?/(products|collections|pages|blogs)/", x)}
    anh = lambda s: {re.sub(r"_(master|grande|large|medium|[0-9]+x[0-9]+)(?=\.\w+$)", "", re.sub(r"^(https?:)?//", "", x)) for x in s}
    tl = lambda s: {x for x in s if re.search(r"\.pdf|drive\.google", x, re.I)}
    for ten, mat in (("mất ảnh", anh(attr(a, "img", "src")) - anh(attr(b, "img", "src"))), ("mất video", attr(a, "iframe", "src") - attr(b, "iframe", "src")),
                     ("mất catalogue", tl(la) - tl(lb)), ("mất link nội bộ", noi(la) - noi(lb)), ("mất thông số", so(a) - so(b))):
        if mat: chan(f"{ten} ({len(mat)}): {ds(mat)}")
    n, m = len(chu(a)), len(chu(b))
    if n and m < n * .6: chan(f"chữ hiển thị giảm {100-m*100//n}% ({n} → {m} ký tự)")
    for ten, r in (("<h1>", r"<h1[\s>]"), ("<style>", r"<style[\s>]"), ("<script>", r"<script[\s>]"), ("class=", r"<[^>]+\sclass\s*="),
                   ("chuỗi cấm", r"CẦN BỔ SUNG|CẦN TẠO|Đang cập nhật|chờ catalog|PHẦN DÀNH CHO BIÊN TẬP")):
        if len(re.findall(r, b, re.I)) > len(re.findall(r, a, re.I)): chan(f"bản mới thêm {ten}")
    if so(b) - so(a): bao(f"số mới, cần nguồn: {ds(so(b) - so(a))}")

SAO = ["trong bối cảnh", "trong thời đại", "không thể phủ nhận", "đóng vai trò quan trọng", "giải pháp tối ưu", "giải pháp toàn diện", "nâng tầm", "đột phá",
       "hãy cùng", "bạn đã bao giờ", "tóm lại", "hy vọng bài viết", "đừng ngần ngại", "uy tín số 1", "chất lượng hàng đầu", "giá tốt nhất", "đa dạng mẫu mã", "không chỉ"]
def van_phong(f):
    s = pathlib.Path(f).read_text(encoding="utf-8-sig"); t = chu(s).lower()
    H = re.findall(r"<(h[23])\b([^>]*)>(.*?)</\1>", s, re.I | re.S)
    if not H: chan("bài không có H2/H3")
    for tag, at, x in H:
        if tag.lower() == "h2" and "border-left" not in at + x and "width:10px" not in x: chan(f"H2 thiếu gạch dọc màu: {chu(x)}")
        if re.search(r"[\u2600-\u27BF\u25B6\U0001F300-\U0001FAFF]", x): chan(f"emoji ở tiêu đề: {chu(x)}")
    for m in re.findall(r"antigravity|chatgpt|gemini|\bclaude\b|\bmcp\b", t): chan(f"tên công cụ trong bài: {m}")
    if re.search(r"thành lập (năm )?2013", t): chan("ghi sai năm thành lập, phải là 2019")
    for x in SAO:
        if x in t: bao(f"câu văn mẫu: '{x}'")

DAU = {"Haravan.md": "INSTRUCTION v6.H", "mrtu-v6.0-core.md": "INSTRUCTION v6.0", "00-LOAD-mrtu.md": "00-LOAD-mrtu.md",
       "SKILL_Cach_Viet.md": "SKILL CÁCH VIẾT", "LUAT_AN_TOAN_DU_LIEU.md": "LUẬT AN TOÀN DỮ LIỆU", "PHAN_VAI_TU_KHOA_VIETNHATCORP.md": "KỊCH BẢN PHÂN VAI",
       **{f"mrtu-v6.{k}.md": f"v6.{k[0]}" for k in ("1-everdigm", "2-soosan", "3-mam-quay-toa", "4-kanglim", "6-cau-cu")}, "mrtu-v6.5-dongyang.md": "dongyang"}
def repo():
    g = pathlib.Path(__file__).resolve().parent
    for f, d in DAU.items():
        p = g / f
        if not p.exists(): chan(f"thiếu file {f}"); continue
        if d.lower() not in p.read_text(encoding="utf-8-sig")[:3000].lower(): chan(f"{f} sai vai: phần đầu không có '{d}'")
    for p in list(g.glob("*.md")) + list(g.glob("*.csv")):
        if p.name == "cho-dang.csv": continue  # hàng chờ, đăng xong thì trống là đúng
        r = subprocess.run(["git", "show", f"origin/main:{p.name}"], cwd=g, capture_output=True)
        if r.returncode == 0 and p.stat().st_size < len(r.stdout) * .8: chan(f"{p.name} ngắn hơn bản main trên 20%")
        if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY|\"private_key\"\s*:\s*\"-", p.read_text(encoding="utf-8-sig")): chan(f"{p.name} chứa khoá bí mật")
    p = g / "phan-vai-url.csv"
    if not p.exists(): return chan("thiếu phan-vai-url.csv")
    R = list(csv.DictReader(p.open(encoding="utf-8-sig", newline="")))
    url, tk = {}, {}
    for i, r in enumerate(R, 2):
        if r["url"] in url: chan(f"dòng {i} trùng URL {r['url']}")
        url[r["url"]] = i
        k = r["tu_khoa_chinh"].strip().lower()
        if k and k in tk: chan(f"dòng {i} trùng từ khoá chính '{k}' với {tk[k]}")
        if k: tk[k] = r["url"]
        if len(r["title_de_xuat"]) > 70: chan(f"dòng {i} Title trên 70 ký tự")
    for i, r in enumerate(R, 2):
        for b in r["bien_the"].split(";"):
            b = b.strip().lower()
            if b in tk and tk[b] != r["url"]: chan(f"dòng {i} biến thể '{b}' là từ chính của {tk[b]}")
        for l in r["link_len"].split(" ; "):
            if l and l not in url: chan(f"dòng {i} link tới URL không có trong bảng: {l}")
    print(f"Đã kiểm {len(R)} URL, {len(tk)} từ khoá chính")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "noi-dung": noi_dung(a[1], a[2])
    elif len(a) == 2 and a[0] == "van-phong": van_phong(a[1])
    elif a == ["repo"]: repo()
    else: sys.exit(__doc__)
    print("KẾT QUẢ:", "KHÔNG ĐẠT" if loi else "ĐẠT"); sys.exit(loi)
