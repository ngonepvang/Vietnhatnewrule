"""Tạo bộ hồ sơ bàn giao. Dùng: python cong-cu/ban_giao.py <thư mục ra>"""
import csv,sys,os,shutil,datetime,re
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));ra=sys.argv[1];os.makedirs(ra+'/quy-tac',exist_ok=True)
d=lambda *p:os.path.join(G,*p)
xong={}
for r in csv.reader(open(d('da-lam.csv'),encoding='utf-8-sig')):
    if r and r[0].startswith('/'): xong[r[0]]=(r[1] if len(r)>1 else '',r[2] if len(r)>2 else '')
R=list(csv.DictReader(open(d('phan-vai-url.csv'),encoding='utf-8-sig')))
def bo(x): return any(k in x['viec_can_lam'] for k in('CẤM','ĐÃ XONG','đã gộp','Đang ẩn','đã ẩn'))
def tt(x):
    u=x['url'];g=xong.get(u)
    if g and 'đang viết' in g[1]: return 'ĐANG SOẠN'
    if g and 'chờ chủ web' in g[1]: return 'ĐÃ SOẠN, CHỜ CHỦ WEB'
    if g: return 'XONG'
    if bo(x): return 'BỎ QUA'
    return 'CÒN LẠI (trang mạnh, làm kỹ)' if x['trang_manh'].startswith('C') else 'CÒN LẠI'
D={}
rows=[]
for x in R:
    s=tt(x);D.setdefault((x['loai'],s),0);D[(x['loai'],s)]+=1
    if s not in('XONG','BỎ QUA'): rows.append([s,x['loai'],x['cum'],'https://vietnhatcorp.net'+x['url'],x['tu_khoa_chinh'],x['hien_thi_90n'],x['viec_can_lam'],xong.get(x['url'],('',''))[1]])
thu={'ĐANG SOẠN':0,'ĐÃ SOẠN, CHỜ CHỦ WEB':1,'CÒN LẠI':2}
loai={'Product':0,'Blog':1,'Collection':2,'Page':3}
rows.sort(key=lambda r:(loai.get(r[1],9),thu.get(r[0],3),-int(r[5] or 0)))
def ghi(p,h,L):
    with open(os.path.join(ra,p),'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(L)
ghi('02-VIEC-CON-LAI.csv',['trang_thai','loai','cum','link','tu_khoa_chinh','hien_thi_90_ngay','viec_can_lam','ghi_chu'],rows)
ghi('04-DA-LAM.csv',['link','ngay','ghi_chu'],[['https://vietnhatcorp.net'+u,*g] for u,g in xong.items()])
shutil.copy(d('cho-xu-ly.md'),ra+'/03-CHO-CHU-WEB.md');shutil.copy(d('title-seo-can-dan.csv'),ra+'/05-TITLE-SEO-CAN-DAN.csv');shutil.copy(d('cong-cu','NHAT_KY.md'),ra+'/01-NHAT-KY.md')
for f in('SKILL_Cach_Viet.md','LUAT_AN_TOAN_DU_LIEU.md','PHAN_VAI_TU_KHOA_VIETNHATCORP.md','AGENTS.md','kiem_tra.py'): shutil.copy(d(f),ra+'/quy-tac/')
for f in('HUONG_DAN.md','GIAO_VIEC_TRO_LY.md','anh-chon.md','dung_bai.py','ban_giao.py'): shutil.copy(d('cong-cu',f),ra+'/quy-tac/')
with open(ra+'/quy-tac/phan-vai-url.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=[k for k in R[0] if k!='truy_van_dang_len'],extrasaction='ignore');w.writeheader();w.writerows(R)
bang='\n'.join(f'| {l} | {s} | {n} |' for (l,s),n in sorted(D.items(),key=lambda k:(loai.get(k[0][0],9),k[0][1])))
shutil.copy(d('cong-cu','KIEM_KE.md'),ra+'/06-KIEM-KE-HAI-MAY.md')
gio=(datetime.datetime.utcnow()+datetime.timedelta(hours=7)).strftime('%d/%m/%Y %H:%M')
t=open(d('cong-cu','BAN_GIAO_MAU.md'),encoding='utf-8').read().replace('{{GIO}}',gio).replace('{{BANG}}',bang)
open(ra+'/00-DOC-TRUOC.md','w',encoding='utf-8').write(t)
print(bang)
