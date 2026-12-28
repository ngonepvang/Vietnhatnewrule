import json,subprocess,re,sys
exec(open('/tmp/doc.py').read().split("if __name__")[0])
G='/home/claude/repo-rule/'
def A_(src,alt):return dict(src=src,alt=alt)
def hero(cau,so,anh=None,ct=None):
    b=dict(loai='hero',cau=cau,so=[list(x) for x in so])
    if anh:b['anh']=A_(*anh)
    if ct:b['chu_thich']=ct
    return b
def mo(doan,th,hop,tk,khong):return dict(loai='mo',doan=doan,ten_hop=th,hop=hop,ten_khong=tk,khong=khong)
def T(x):return [dict(so=a,nhan=b,chu=c) for a,b,c in x]
def tim(h2,doan,th,sau,nguon,anh=None):
    b=dict(loai='tim',h2=h2,doan=doan,thanh=T(th),sau=sau,nguon=nguon)
    if anh:b['anh']=A_(*anh)
    return b
def thanh(h2,doan,th,sau,nguon):return dict(loai='thanh',h2=h2,doan=doan,thanh=T(th),sau=sau,nguon=nguon)
def chu(h2,*d):return dict(loai='chu',h2=h2,doan=list(d))
def anh(h2,muc,doan=None):
    b=dict(loai='anh',h2=h2,muc=[dict(src=m[0],alt=m[1],h3=m[2],doan=[m[3]],**({'chu_thich':m[4]} if len(m)>4 else {})) for m in muc])
    if doan:b['doan']=doan
    return b
def bang(h2,ten,nhom,nguon,sau=None):
    b=dict(loai='bang',h2=h2,ten=ten,nhom=[[g,[list(r) for r in h]] for g,h in nhom],nguon=nguon)
    if sau:b['sau']=sau
    return b
def luoi(h2,ten,cot,hang,nguon,doan=None,sau=None):
    b=dict(loai='luoi',h2=h2,ten=ten,cot=cot,hang=[list(x) for x in hang],nguon=nguon)
    if doan:b['doan']=doan
    if sau:b['sau']=sau
    return b
def the(h2,*t):return dict(loai='the',h2=h2,the=[list(x) for x in t])
def so(h2,*c):return dict(loai='so',h2=h2,cau=list(c))
def do(h2,*m):return dict(loai='do',h2=h2,muc=list(m))
def goi(cau,z):return dict(loai='goi',cau=cau,zalo=z)
def link(h2,*l):return dict(loai='link',h2=h2,link=[list(x) for x in l])
def faq(h2,*c):return dict(loai='faq',h2=h2,cau=[list(x) for x in c])
def chot(cau,phu,ly,tags):return dict(loai='chot',cau=cau,phu=phu,ly_do=ly,tags=tags,ngay='28/12/2026')
def ghi(slug,bc,*khoi):
    x=A[slug];d=dict(url='/products/'+slug,type='product',id=x['id'],breadcrumb=bc,khoi=list(khoi))
    json.dump(d,open(f'{G}noi-dung/{slug}.json','w'),ensure_ascii=False,indent=1)
    r=subprocess.run(['python3','cong-cu/dung_bai.py',f'noi-dung/{slug}.json'],cwd=G,capture_output=True,text=True);
    if r.returncode:print(r.stderr[-400:])
    k=subprocess.run(['python3','kiem_tra.py','van-phong',f'bai-dang/{slug}.html'],cwd=G,capture_output=True,text=True).stdout.strip().split('\n')
    cu=len(re.sub(r'\[(ANH|LINK)[^\]]*\]','',x['text']).split());h=open(f'{G}bai-dang/{slug}.html').read();moi=len(re.sub('<[^>]+>',' ',h).split())
    print(slug[:50],f'{moi}/{cu}={moi/cu:.0%}',k[-1],'' if 'ĐẠT' in k[-1] and len(k)<3 else '\n   '.join(k[:-1]))
