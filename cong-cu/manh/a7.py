from lib import *
P='https://cdn.hstatic.net/products/200000335365/';F='https://cdn.hstatic.net/files/200000335365/file/'
MX=["/collections/phu-tung-may-cong-trinh","Phụ tùng máy công trình"];MC=["/collections/mam-quay-toa-xe-tai-gan-cau","Mâm quay toa xe cẩu"]
CH=("/pages/cach-chon-mam-quay-toa-may-cong-trinh","Chưa biết tra","Cách chọn mâm quay toa máy công trình");CP=("/blogs/news/chi-phi-thay-mam-quay-toa-may-xuc","Hỏi về giá","Giá mâm quay toa máy xúc");DH=("/blogs/news/dau-hieu-mam-quay-toa-may-xuc-bi-hong","Máy bắt đầu kêu","Dấu hiệu mâm quay toa hỏng");BD=("/blogs/news/cach-bao-duong-mam-quay-toa-may-xuc","Giữ mâm bền","Bảo dưỡng mâm quay toa máy xúc")
def H(h,ten):return (f"/products/mam-quay-toa-may-xuc-{h}",ten,f"Mâm quay toa máy xúc {ten}")
import re
def so_vn(x):
    x=x.strip().replace('φ','Ø').replace('*','×')
    x=re.sub(r'(\d)\.(\d)',r'\1,\2',x)
    if re.fullmatch(r'\d{4}(,\d)?',x): x=x[0]+'.'+x[1:]
    return x
def bang_ma(slug,bat):
    o=[]
    for l in A[slug]['text'].split('\n'):
        c=[i.strip() for i in l.split('|') if i.strip()]
        if len(c)==7 and re.match(r'(PC|SH|SK)\d',c[0]): o.append([c[0].replace('φ','Ø')]+[so_vn(i) for i in c[1:]])
    return o
CK=["Máy","Ngoài (mm)","Trong (mm)","Lỗ ngoài","Lỗ trong","Số răng","Nặng (kg)"]
NG="Ø là lỗ trơn, M là lỗ ren. Nguồn: tài liệu tra phụ tùng thay thế tại VietNhatCorp. Đo lại mâm cũ trước khi đặt."
def a():
 K=bang_ma('mam-quay-toa-may-xuc-komatsu',0);print(len(K))
 ghi('mam-quay-toa-may-xuc-komatsu',[MX,"Mâm quay toa máy xúc Komatsu"],
hero("Máy xúc Komatsu cỡ PC200 có năm bộ số đo mâm khác nhau. Máy anh chị là bộ nào?",[(str(len(K)),"dòng","Trong bảng tra"),("614,5–1.563","mm","Đường kính ngoài"),("76–110","răng","Tùy đời máy"),("42–516","kg","Khối lượng")],(P+"mam-quay-toa-may-xuc-komatsu_._d97dfcd163274e86b81c6f44beca12a7.jpg","Mâm quay toa máy xúc Komatsu, hình máy xúc và vành răng"),"Ảnh minh họa"),
mo(["<strong>Mâm quay toa máy xúc Komatsu</strong> tra theo số máy và đuôi đời, từ PC30-2 tới PC460-7. Cùng là PC200, đời -2, -3, -6, -8 đều dùng mâm khác nhau.",
"Dưới đây là bảng số đo đầy đủ để anh chị đối chiếu với mâm quay toa máy xúc cũ đang tháo ra. Khớp đủ sáu cột thì đặt, lệch một cột thì gọi hỏi."],
"Cần có trước khi tra",["Số máy đầy đủ, cả phần sau dấu gạch: PC200-8, PC120-6E","Tên động cơ, với đời -6: S6D95 hay S6D102","Số răng đếm trên mâm cũ"],
"Tránh ba việc",["Nói “mâm PC200” rồi chuyển tiền","Lấy mâm PC75 lắp PC60 vì trông giống nhau","Thay mâm khi chưa thử mô-tơ quay toa"]),
tim("Chỉ đếm răng đã loại được quá nửa số mâm PC200",["Mỗi đời PC200 một kiểu răng. Đếm răng mất năm phút, không cần thước:"],
[(110,"110 răng","PC200-3, PC200-5, PC200-6"),(96,"96 răng","PC200-8"),(92,"92 răng","PC210-7, PC220-7/8, PC240-8"),(78,"78 răng","PC200-2")],
["Ra 78, 92 hay 96 là gần như xong. Ra 110 thì phải đo tiếp: PC200-3 và -5 đường kính ngoài 1.302–1.303 mm với 26 lỗ ren, PC200-6 là 1.323 mm với 32 lỗ trơn.","Cách đếm cho khỏi nhầm: lấy phấn đánh dấu một răng, đếm một vòng, đếm lại ngược chiều. Hai lần ra khác nhau thì đếm lần ba."],
"Số răng theo bảng tra bên dưới."),
luoi("Bảng tra mâm quay toa Komatsu PC30 tới PC460","Kích thước theo đời máy",CK,K,NG,sau=["Máy từ PC650 trở lên không có trong bảng: gửi số máy và số đo, chúng tôi hỏi nhà cung cấp rồi báo lại."]),
goi("Tem mờ, không rõ đuôi đời? Gửi ảnh tem, số răng và đường kính ngoài. Ba thứ đó thường đủ để ra mã.","Gửi ảnh tem Komatsu"),
chu("PC60 là chỗ đặt nhầm nhiều nhất","PC60-6 có hai bản: 806 mm với 76 răng và 852 mm với 80 răng. PC60-7 cũng vậy, lại thêm chuyện 22 hay 23 lỗ ngoài. PC70 trùng bản 806, PC75 trùng bản 852. Chênh 46 mm, nhìn bằng mắt lúc nằm riêng không thấy, đặt lên máy mới biết.",
"Riêng cỡ này, xin anh chị đo đường kính ngoài rồi hãy gọi. Thước cuộn cũng được, vì chỉ cần phân biệt 80 với 85 phân."),
chu("PC120-6 có ba loại, tùy máy gắn động cơ gì","Bản động cơ 4D95: 1.111 mm, lỗ trong trơn Ø18. Bản 4D102: 1.106 mm, lỗ trong ren M16. Bản E: 1.122 mm, 83 răng, nặng 246 kg, hơn hai bản kia cả tạ. Mở nắp máy đọc tem động cơ là biết đi hướng nào.",
"PC130-7 dùng chung số đo với PC120-6 bản 4D102, nên hỏi hàng bằng một trong hai tên đều được."),
chu("Lỗ ren hay lỗ trơn, nhầm là không bắt được bu lông","Cột “Lỗ ngoài”, “Lỗ trong” ghi M là ren sẵn, Ø là lỗ suốt. Bu lông vặn vào mâm khác với bu lông xuyên qua mâm vặn vào khung. PC200-3 ngoài ren M22, PC200-6 ngoài lỗ trơn 24 mm. Hai mâm gần bằng nhau mà bắt hai kiểu."),
the("Trước khi kết tội cái mâm",("Mô-tơ quay toa","Tháo ống, bịt lại, thử. Toa vẫn trôi khi dừng thường do mô-tơ, van."),("Pinion","Bánh răng nhỏ mòn vẹt cũng gây giật, kêu. Rẻ hơn mâm rất nhiều."),("Bu lông lỏng","Siết lại đủ lực, đủ chéo rồi nghe lại."),("Rãnh lăn","Mỡ thải có vụn sáng, toa nhấc khi ghì gầu: tới đây mới là mâm.")),
bang("Đặt mâm Komatsu: hàng gì, bao lâu","Mâm thay thế cho máy xúc Komatsu",[
("HÀNG",[("Loại","Hàng thay thế theo số đo gốc, có trường hợp hàng hãng"),("Răng","Tôi cao tần bề mặt"),("Phớt","Hai lớp"),("Chứng từ","CO/CQ theo lô nhập"),("Bảo hành","Ghi trên hóa đơn, hợp đồng theo từng loại")]),
("THỜI GIAN",[("PC60 tới PC220","Thường có sẵn hoặc vài ngày"),("PC400 trở lên","Có thể phải đặt nhập"),("Đời rất cũ","Hãng có thể đã ngừng, dùng hàng tương đương")]),
("ĐI KÈM",[("Bu lông, phớt","Đặt thêm theo máy"),("Mỡ","Loại chịu tải, theo sách Komatsu")])],
"Hỏi tồn kho trước khi tháo máy."),
so("Bốn điều ghi ra giấy trước khi gọi","Số máy đầy đủ và số khung.","Ngoài, trong, số răng của mâm cũ.","Số lỗ và cỡ lỗ của từng vòng.","Máy đang nằm ở đâu, có cẩu nhấc toa không?"),
do("Ba cách làm mất tiền","Tháo toa ra rồi mới hỏi hàng. Máy nằm chờ mỗi ngày đều tốn.","Dùng lại bu lông cũ đã giãn.","Lắp mâm mới với pinion mòn. Răng mới bị răng cũ mài hỏng trong vài tháng."),
link("Tra tiếp",H('hitachi','Hitachi'),H('kobelco','Kobelco'),H('sumitomo','Sumitomo'),H('hyundai','Hyundai'),H('doosan','Doosan'),H('caterpillar','Caterpillar'),CH,CP,DH,BD,MX and ("/collections/phu-tung-may-cong-trinh","Cả nhóm","Phụ tùng máy công trình")),
faq("Chủ máy Komatsu hỏi",("Mâm quay toa PC200 giá bao nhiêu?","Theo đời máy và đợt hàng. PC200-6 và PC200-8 không cùng giá. Đọc bài giá mâm quay toa, hoặc gọi 0918 666 480 kèm số máy."),("PC200-5 và PC200-6 lắp lẫn được không?","Không. Cùng 110 răng nhưng ngoài 1.302 và 1.323 mm, số lỗ cũng khác."),("PC300 và PC350 chung mâm chứ?","Bảng ghi PC300-6/7, PC350-6/7, PC360-6/7 cùng 1.532 × 1.235 mm, 90 răng, 399 kg."),("Mua mâm quay toa máy xúc cũ có nên không?","Mâm bãi rẻ, nhưng rãnh lăn bên trong không nhìn thấy. Chỉ mua khi đo được độ rơ và quay thử thấy đều."),("Thay bi thôi được không?","Được nếu răng và rãnh còn tốt. Tháo ra xem rồi quyết."),("Có người tới lắp không?","Gần Hà Nội có thể sắp thợ. Nơi xa thì hướng dẫn qua điện thoại, video.")),
chot("Gửi một ảnh tem, nhận lại một dòng trong bảng","Đối chiếu xong mới báo giá, khỏi lo nhầm đời.",["Tra theo số máy, số khung, số răng","Báo hàng sẵn hay phải đặt trước khi tháo máy","CO/CQ theo lô","Giao toàn quốc, hướng dẫn lắp từ xa"],"mâm quay toa máy xúc Komatsu | mâm quay toa PC200 | mâm quay toa máy xúc | quay toa máy xúc | mâm quay toa PC60"))

 S=bang_ma('mam-quay-toa-may-xuc-sumitomo',0);print(len(S))
 ghi('mam-quay-toa-may-xuc-sumitomo',[MX,"Mâm quay toa máy xúc Sumitomo"],
hero("Một cái tên SH280, ba cái mâm: cái nặng 218, cái nặng 258 kg",[(str(len(S)),"dòng","Trong bảng tra"),("615–1.510","mm","Đường kính ngoài"),("71–98","răng","Tùy máy"),("42–458","kg","Khối lượng")],(P+"mam-quay-toa-may-xuc-sumitomo_._c0f77e9b76fb47ee8995bce4ac7a0b71.jpg","Mâm quay toa máy xúc Sumitomo, hình máy xúc và vành răng"),"Ảnh minh họa"),
mo(["<strong>Mâm quay toa máy xúc Sumitomo</strong> dòng SH, tra từ SH50 tới SH350. Máy xúc Sumitomo có kiểu đặt đuôi A1, A2, A3, C3, Z3 làm người mới rất rối.",
"Tin vui là phần lớn các đuôi ấy chung một mâm. Tin không vui là SH280 và SH60-1 thì ngược lại, một tên mà nhiều mâm. Bài này chỉ ra chỗ nào được dễ dãi, chỗ nào phải đo."],
"Chỗ được dễ dãi",["SH120: A1, A2, A3, Z3, C3, -1, -2 chung một mâm","SH200: A1, A2, A3, C2, C3, Z3 chung một mâm","SH225 gần như trùng SH200, chỉ khác một lỗ ngoài"],
"Chỗ phải đo cho bằng được",["SH280: ba bản","SH60-1: hai bản","SH260, SH265: mâm nhỏ hơn hẳn SH200","SH240-3 và SH240-5: khác một lỗ"]),
tim("SH280 bản nào? Cân nặng và số lỗ sẽ khai ra",["Ba bản SH280 cùng 92 răng, nên đếm răng vô ích. Phải nhìn chỗ khác:"],
[(258,"Bản 3","258 kg, ngoài 1.330 mm, 28 lỗ ngoài"),(218,"Bản 2","218 kg, ngoài 1.330 mm, 32 lỗ ngoài"),(218,"Bản 1","218 kg, ngoài 1.315 mm, 32 lỗ ngoài")],
["Đếm lỗ trước: 28 lỗ là bản 3, xong. Ra 32 lỗ thì đo đường kính ngoài: 131 phân rưỡi là bản 1, 133 phân là bản 2.","Bản 3 nặng hơn 40 kg vì dày hơn. Đặt nhầm bản nhẹ vào máy vốn chạy bản nặng, bu lông có thể vẫn vào được vài lỗ, và đó là kiểu nhầm nguy hiểm nhất."],
"Theo bảng tra SH-Series bên dưới."),
goi("Đang có máy SH, không rõ bản nào? Nhắn số lỗ ngoài và đường kính ngoài. Hai số là đủ.","Nhắn hai số đo"),
luoi("Bảng tra mâm quay toa Sumitomo SH50 tới SH350","Kích thước theo máy",CK,S,NG,sau=["SH260 và SH265 ghi 1.169 mm, tức nhỏ hơn mâm SH200 tới 16 phân. Số tên máy lớn hơn không có nghĩa mâm lớn hơn. Máy hai mã này nhất định phải đo trước khi đặt."]),
chu("Đọc đuôi Sumitomo: chữ nào quan trọng?","Với SH120, SH200, chữ A, C, Z sau số chỉ đời và kiểu máy, mâm không đổi. Anh chị nói “SH200A3” hay “SH200Z3” thì chúng tôi lấy cùng một dòng: 1.330 × 1.093 mm, 31 lỗ ngoài, 92 răng, 240 kg.",
"Với đời đánh số -3, -5 thì khác. SH220-3 nặng 327 kg, SH240-3 nặng 347, SH240-5 nặng 344. Ba mâm này đường kính sát nhau tới từng milimét, chỉ khác số lỗ ngoài: 26, 27, 28. Đếm lỗ là cách phân biệt nhanh nhất."),
chu("Một lỗ lẻ cũng đủ hỏng việc","31 lỗ và 32 lỗ trên cùng vòng tròn: bắt được một lỗ thì lỗ bên cạnh đã lệch chừng 4 mm, càng đi xa càng lệch. Có thợ khoan thêm lỗ mới cạnh lỗ cũ cho vừa. Mâm yếu đi đúng chỗ chịu kéo mạnh nhất. Đừng làm thế.",
"Cách đếm lỗ: buộc một sợi dây vào lỗ bắt đầu, đếm đi một vòng tới khi gặp lại dây."),
chu("Răng ở phía trong, nên đo đường kính trong phải cẩn thận","Máy xúc SH có răng quay vào tâm. Đo đường kính trong thì đặt thước từ đỉnh răng này sang đỉnh răng đối diện, đo hai hướng vuông góc rồi lấy trung bình. Đo vào chân răng là ra số lớn hơn mấy phân, tra không thấy dòng nào khớp."),
bang("Đặt hàng mâm Sumitomo","Mâm thay thế cho dòng SH",[
("HÀNG",[("Loại","Thay thế theo số đo gốc"),("Răng","Tôi cao tần bề mặt"),("Phớt","Hai lớp"),("Chứng từ","CO/CQ theo lô")]),
("THỜI GIAN",[("SH120 tới SH240","Thường có sẵn hoặc vài ngày"),("SH350","Có thể đặt nhập")]),
("ĐI KÈM",[("Bu lông, phớt","Đặt theo máy"),("Mỡ","Chịu tải, theo sách Sumitomo")])],
"Xác nhận hàng trước khi nhấc toa."),
the("Tiếng kêu nói lên điều gì",("Lục cục khi đổi chiều","Hở giữa pinion và răng mâm, hoặc bu lông lỏng."),("Ken két đều đều","Khô mỡ, phớt rách, cát vào rãnh."),("Khựng ở một góc","Rãnh lăn rỗ ở đúng góc máy hay múc."),("Nghiêng toa khi vươn gầu","Rơ dọc trục. Kê đồng hồ so đo ngay.")),
so("Kiểm trước khi trả tiền","Đã đếm số lỗ ngoài hai lần chưa?","Đường kính trong đo ở đỉnh răng chứ?","Bu lông mới đã có trong đơn chưa?","Pinion còn đủ răng không hay thay luôn?"),
do("Đừng","Đặt mâm SH280 chỉ bằng tên.","Hàn đắp răng mẻ rồi mài tay.","Siết bu lông một vòng tròn. Phải siết chéo, ba lượt tăng dần."),
link("Tra tiếp",H('komatsu','Komatsu'),H('kobelco','Kobelco'),H('kato','Kato'),H('hitachi','Hitachi'),("/products/mam-quay-toa-cau-banh-xich-kobelco-sumitomo-hitachi-ihi","Cẩu xích Sumitomo","Mâm quay toa cẩu bánh xích Nhật"),CH,CP,DH,BD),
faq("Chủ máy xúc Sumitomo hỏi",("Giá mâm quay toa máy xúc Sumitomo SH200?","Theo đợt hàng. Gọi 0918 666 480 kèm số máy, hoặc xem bài giá mâm quay toa để biết các khoản phải cộng."),("SH120A2 và SH120-2 chung mâm không?","Chung: 1.171 × 973 mm, 98 răng, 160 kg."),("SH200 lắp mâm SH225 được không?","Không. SH225 có 32 lỗ ngoài, SH200 có 31."),("Máy cần cẩu xích Sumitomo SC có trong bảng này không?","Không, bảng này là máy xúc SH. Cẩu xích xem trang mâm cẩu bánh xích."),("Bao lâu có hàng?","SH120 tới SH240 thường nhanh. SH350 hỏi trước."),("Có cần đăng kiểm lại không?","Máy xúc thường không, trừ khi công trường hoặc đơn vị kiểm định yêu cầu.")),
chot("Đếm được số lỗ rồi thì gọi luôn","Đọc cho chúng tôi số lỗ, đường kính, số răng. Vài phút là có dòng đúng.",["Đối chiếu ba bản SH280, hai bản SH60-1","Báo sẵn hay đặt trước khi tháo","CO/CQ theo lô","Giao toàn quốc"],"mâm quay toa máy xúc Sumitomo | mâm quay toa SH200 | giá mâm quay toa máy xúc | SH280 | SH120"))

 B=bang_ma('mam-quay-toa-may-xuc-kobelco',0);print(len(B))
 ghi('mam-quay-toa-may-xuc-kobelco',[MX,"Mâm quay toa máy xúc Kobelco"],
hero("Vặn được ba vòng thì cứng: bẫy bước ren trên mâm Kobelco SK07",[(str(len(B)),"dòng","Trong bảng tra"),("810–1.613","mm","Đường kính ngoài"),("75–110","răng","Tùy máy"),("107–481","kg","Khối lượng")],(P+"mam-quay-toa-may-xuc-kobelco_._6a397a64b5534706a41a9d1ac9f2b5ea.jpg","Mâm quay toa máy xúc Kobelco, hình máy xúc và vành răng"),"Ảnh minh họa"),
mo(["<strong>Mâm quay toa máy xúc Kobelco</strong> dòng SK, bảng tra từ SK60-3 tới SK350-8. Có cả nhóm mã SK07 mà nhiều người đọc nhầm thành máy 7 tấn.",
"SK07 là tên đời cũ của máy cỡ 20 tấn, cùng nhóm SK200. Trong nhóm này có những mâm giống nhau tới từng milimét, chỉ khác bước ren của lỗ bu lông. Mắt thường chịu."],
"Dễ tra",["SK100 và SK120 đời -1, -2, -3, -5: một mâm","SK230-6 và SK250-6: một mâm","SK200-8 và SK210-8: một mâm"],
"Dễ nhầm",["SK07-1 với SK07-1-N2: khác bước ren","SK200-6 với SK200-3/5: khác cỡ lỗ","SK235 với SK230: 110 răng và 82 răng","SK250-8 có thêm một lỗ lẻ: 32+1"]),
tim("Cùng cỡ 20 tấn, mâm nhẹ nhất 205 kg, nặng nhất 240 kg",["Sáu dòng quanh SK200 đường kính ngoài chỉ chênh nhau 12 mm. Nhưng đặt lên cân thì chia hai nhóm rõ ràng:"],
[(240,"SK200-3/5, SK200-6, SK200-8","240 kg"),(238,"SK07-N2","238 kg"),(205,"SK07-1, SK07-1-N2","205 kg")],
["Mâm SK07-1 mỏng hơn, nhẹ hơn 35 kg. Máy đời SK07-1 mà lắp mâm SK200-8 thì toa đội cao lên, pinion ăn lệch răng.","Có cân ở kho phế liệu gần nhà thì đem mâm cũ ra cân. Một con số ấy tách được hai nhóm, khỏi tranh cãi."],
"Khối lượng theo bảng tra bên dưới."),
luoi("Bảng tra mâm quay toa Kobelco SK60 tới SK350","Kích thước theo máy",CK,B,NG,sau=["M20×1,5 là bước ren mịn 1,5 mm, M20×2 là bước 2 mm. SK130, SK330, SK450, SK480 chưa có đủ số trong bảng: gửi số máy để tra riêng."]),
goi("Tem ghi SK07 mà không biết thuộc loại nào? Gửi ảnh tem và một con bu lông cũ chụp cạnh thước.","Gửi ảnh bu lông cũ"),
chu("Phân biệt ren 1,5 và ren 2 không cần dụng cụ đắt tiền","Lấy con bu lông cũ, áp thước lên phần ren, đếm số đỉnh ren trong 15 mm. Mười đỉnh là bước 1,5. Bảy tới tám đỉnh là bước 2. Dưỡng đo ren bán ngoài chợ cũng rẻ.",
"Vặn bu lông bước 2 vào lỗ bước 1,5 thì được vài vòng là kẹt. Người khỏe tay cố thêm là cháy ren, mà ren nằm trong mâm mới. Vặn tay thấy nặng từ vòng thứ ba thì dừng, rút ra xem."),
chu("SK230 và SK235: hơn kém 5 đơn vị, khác cả bộ răng","SK230-6 có 82 răng, đường kính trong 1.131 mm. SK235 có 110 răng, trong 1.083 mm. Đường kính ngoài thì gần bằng nhau, 1.409 và 1.410 mm. Đo mỗi vòng ngoài rồi đặt là trúng bẫy.",
"SK235 là máy đuôi ngắn nên thiết kế toa khác. Gặp máy đuôi ngắn của bất kỳ hãng nào cũng nên đo lại từ đầu."),
chu("Lỗ “32+1” là gì?","SK250-8 và SK260-8 ghi (32+1) lỗ ngoài: 32 lỗ đều nhau và một lỗ lẻ. Lỗ lẻ giúp thợ đặt mâm đúng hướng, để chỗ tôi yếu của rãnh lăn nằm về phía ít chịu lực. Lắp xoay sai vị trí này, mâm vẫn quay, chỉ là mau hỏng."),
bang("Đặt mâm Kobelco","Mâm thay thế cho dòng SK",[
("HÀNG",[("Loại","Thay thế theo số đo gốc"),("Răng","Tôi cao tần bề mặt"),("Phớt","Hai lớp"),("Chứng từ","CO/CQ theo lô")]),
("THỜI GIAN",[("SK100 tới SK260","Thường có sẵn hoặc vài ngày"),("SK330 trở lên","Có thể đặt nhập"),("Nhóm SK07","Hàng hãng có thể đã ngừng, dùng hàng tương đương")]),
("ĐI KÈM",[("Bu lông","Đúng bước ren, đặt cùng mâm"),("Mỡ, phớt","Theo sách Kobelco")])],
"Xác nhận hàng trước khi tháo máy."),
the("Bốn lần thử ở bãi, chưa cần tháo",("Ghì gầu nhấc máy","Người thứ hai nhìn khe giữa toa và gầm. Khe mở ra là rơ."),("Quay chậm một vòng","Tắt nhạc, nghe. Đánh dấu góc nào kêu."),("Bơm mỡ mới","Mỡ cũ trào ra: đen là bình thường, có vụn sáng thì không."),("Đẩy tay vào lưng gầu","Toa lắc qua lắc lại nhiều: xem pinion và mô-tơ trước.")),
so("Trước khi đặt mâm SK","Đã đọc đủ đuôi: -3, -5, -6, -8, N2?","Bước ren bu lông trong là 1,5 hay 2?","Số răng 82, 92 hay 110?","Có lỗ lẻ định vị không?"),
do("Đừng bao giờ","Ta rô lại lỗ ren trên mâm mới cho vừa bu lông cũ.","Quy đổi SK07 thành máy 7 tấn khi đặt hàng.","Chạy tiếp cả tháng khi mỡ đã có mạt sắt."),
link("Tra tiếp",H('komatsu','Komatsu'),H('sumitomo','Sumitomo'),H('kato','Kato'),H('hitachi','Hitachi'),("/products/mam-quay-toa-cau-banh-xich-kobelco-sumitomo-hitachi-ihi","Cẩu xích Kobelco","Mâm quay toa cẩu bánh xích Nhật"),CH,CP,DH,BD),
faq("Chủ máy xúc Kobelco hỏi",("SK07 là máy mấy tấn?","Cỡ 20 tấn, cùng nhóm SK200. Số 07 là mã đời, không phải tải."),("Giá mâm quay toa Kobelco SK200?","Mỗi đời một giá. Gọi 0918 666 480 kèm số máy, đọc thêm bài giá mâm quay toa máy xúc."),("SK200-6 và SK200-8 chung mâm không?","Ngoài 1.311 và 1.310 mm, cùng 33 lỗ nhưng cỡ lỗ Ø22 và Ø21,5. Đo mâm cũ và hỏi lại trước khi thay lẫn."),("Mâm quay toa máy đào cũ có bán không?","Chúng tôi bán mâm mới thay thế. Mâm bãi thỉnh thoảng có, phải xem tận nơi."),("Mâm nặng thế thì chở sao?","Loại SK200 khoảng 240 kg, đóng pallet gửi xe tải hoặc chành xe."),("Lắp mất bao lâu?","Thợ quen, đủ cẩu và đồ nghề thường gọn trong một hai ngày. Bu lông gỉ thì lâu hơn.")),
chot("Tìm mâm cho máy SK nào?","Gửi tem máy và ảnh bu lông. Đúng bước ren rồi mới báo giá.",["Phân biệt giúp nhóm SK07 và SK200","Bán kèm bu lông đúng bước ren","Báo hàng sẵn hay đặt trước khi tháo","CO/CQ theo lô, giao toàn quốc"],"mâm quay toa máy xúc Kobelco | mâm quay toa SK200 | SK07 | mâm quay toa máy đào | Kobelco SK"))

 D='https://product.hstatic.net/200000335365/product/'
 ghi('mam-quay-toa-dongyang',[MC,"Mâm quay toa cẩu Dongyang"],
hero("Răng pinion làm việc gấp bảy lần răng mâm, nên thay mâm phải nhìn cả pinion",[("7","dòng cẩu","SS1406 tới SSN2700"),("360","độ","Quay tròn liên tục"),("Posco","","Thép Hàn Quốc"),("CO/CQ","","Theo lô hàng")],(D+"mam_quay_xe_cau_afdba0c9b04e456bbf98083c396798b3.jpg","Mâm quay toa xe cẩu Dongyang, vành răng ngoài và hàng lỗ bu lông")),
mo(["<strong>Mâm quay toa cẩu Dongyang</strong>, có nơi gọi mâm xoay hay mâm quay xe cẩu, là vòng bi lớn có răng nằm giữa chân đế và trụ cẩu. Nó vừa cho cẩu quay tròn, vừa giữ cho trụ không lật khi hàng treo ra xa.",
"Hàng chúng tôi cung cấp dùng thép Posco, làm cho các cẩu SS1406, SS1506ACE, SS1926, SS2036, SS2725, SS3506 và SSN2700. Tem nhôm trên thân cẩu ghi đúng mã nào thì tra theo mã đó."],
"Nên thay khi",["Trụ cẩu lắc thấy rõ lúc nhấc hàng","Quay có chỗ khựng, chỗ trôi","Răng mẻ, sứt, mòn nhọn","Mỡ bơm vào trào ra có mạt kim loại"],
"Khoan thay khi",["Mới chỉ kêu nhẹ, chưa bơm mỡ","Bu lông chân đế chưa siết lại","Chưa mở xem pinion và hộp số quay","Cẩu hãng khác: tra trang của hãng đó"]),
tim("Cẩu quay một vòng, mỗi răng pinion gõ bảy lần",["Bánh răng nhỏ (pinion) kéo mâm lớn. Lấy ví dụ pinion 13 răng, mâm 91 răng. Khi trụ quay đúng một vòng:"],
[(7,"Mỗi răng pinion","ăn khớp 7 lần"),(1,"Mỗi răng mâm","ăn khớp 1 lần")],
["Vì vậy pinion mòn trước. Người ta thường thấy cẩu giật rồi đổ cho mâm, thay mâm mới tốn tiền triệu mà vẫn giật, vì cái mòn là pinion.","Chiều ngược lại cũng đau: lắp mâm mới ăn với pinion đã mòn nhọn, chỉ vài tháng là răng mới xước hết. Tháo cẩu ra rồi thì đo cả hai, thay một lần."],
"91 ÷ 13 = 7. Số răng là ví dụ để hình dung, đếm trên cẩu thật."),
goi("Chụp tem nhôm trên thân cẩu Dongyang gửi qua. Có mã máy và số máy là tra được mâm.","Gửi ảnh tem Dongyang"),
anh("Mâm nhìn gần",[(D+"mam_quay_toa_cau_dongyang_f7f9f911a0d74575af88bdd515975820.jpg","Hai mâm quay toa cẩu Dongyang đặt chồng trên sàn gỗ","Hai vòng, một rãnh bi","Vòng ngoài có răng, bắt vào một phía. Vòng trong bắt vào phía kia. Giữa hai vòng là rãnh bi mà ta không nhìn thấy, và hỏng thường bắt đầu ở đó."),
(D+"mam_quay_toa_cau_dongyang_ss1925_8d53110a35444974ab851708057341f5.jpg","Mâm quay toa cẩu Dongyang loại lớn, lỗ bu lông trên hai vòng","Hàng lỗ có thể không đều","Lỗ vòng ngoài trên mâm cẩu Hàn Quốc hay chia không đều, ký hiệu NE. Đừng tính theo kiểu lấy 360 chia số lỗ. Úp giấy lên mâm cũ, xoa bút chì lấy dấu là chắc nhất.")]),
bang("Mâm nào cho cẩu Dongyang nào","Mâm quay toa Dongyang",[
("XE NHỎ, XE VỪA",[("SS1406, SS1506ACE","Mâm cỡ gọn, xe tải 5–7 tấn"),("SS1926, SS2036","Công trình, kho thép, làm liên tục")]),
("XE NẶNG",[("SS2725, SS3506","Cảng, cẩu cho thuê, hàng nặng"),("SSN2700","Cẩu gập, chỗ hẹp")]),
("HÀNG",[("Vật liệu","Thép Posco, răng xử lý nhiệt"),("Chứng từ","CO/CQ, xuất xứ"),("Đi kèm","Bu lông, vòng đệm, phớt chắn bụi, tài liệu lắp"),("Có hàng","Mã phổ biến thường sẵn, mã ít gặp đặt theo đơn")]),
("CẦN ĐO TRÊN MÂM CŨ",[("Đường kính","Ngoài, trong"),("Chiều cao","Cả mâm, từng vòng"),("Lỗ","Số lỗ, cỡ lỗ, đều hay không đều"),("Răng","Số răng, còn nguyên bao nhiêu")])],
"Hai cẩu cùng mã mà khác đời vẫn có thể khác mâm. Đối chiếu số máy trước khi đặt."),
chu("Vì sao bu lông phía sau hay đứt trước?","Nhấc 2 tấn ở tầm 6 m là mô-men 12 tấn·m. Trụ cẩu muốn ngã về phía hàng, bu lông phía đối diện phải kéo nó lại. Vòng bu lông chỉ rộng cỡ nửa mét, nên tổng lực kéo phía sau lên tới hơn hai chục tấn, chia cho vài con bu lông.",
"Thế nên siết không đều là chuyện lớn. Con lỏng thì không gánh, con chặt phải gánh hộ rồi đứt. Siết chéo, ba lượt, đúng lực ghi trong tài liệu, chạy vài ngày rồi siết lại lần nữa."),
chu("Tháo mâm ở xưởng nào cũng được?","Cần cẩu phụ hoặc khung nhấc được cả trụ và cần, chỗ phẳng, cờ lê lực đủ cỡ. Tháo ống dầu thì đánh số từng đầu. Trước khi nhấc trụ, đánh dấu vị trí mâm với chân đế để lúc lắp quay đúng hướng.",
"Quy trình chi tiết, trình tự siết, cách bơm mỡ lần đầu có trong bài hướng dẫn ở phần liên kết. Gửi bài đó cho thợ đọc trước một hôm thì việc chạy hơn nhiều."),
chu("Mâm bền hay không phụ thuộc chỗ bơm mỡ","Mỗi mâm có vài vú mỡ. Bơm một chỗ rồi thôi thì mỡ chỉ nằm một góc. Vừa bơm vừa cho cẩu quay chậm, tới khi mỡ mới rịn ra quanh phớt. Dùng mỡ chịu tải EP2.",
"Cẩu làm cảng, chở cát biển thì bơm dày hơn, rửa nước ngọt trước khi bơm. Xịt vòi áp lực thẳng vào phớt là đẩy cát vào trong, chứ không phải rửa."),
so("Trước khi chốt, soát lại","Tem ghi SS hay SSN, đủ số và chữ đuôi chưa?","Lấy dấu lỗ mâm cũ bằng giấy chưa?","Pinion mòn chưa, có đặt kèm không?","Xe nghỉ mấy ngày, khách thuê đã báo chưa?"),
do("Những kiểu tiết kiệm phản tác dụng","Lấy mâm Kanglim, Soosan lắp thử vì trông vừa.","Khoan thêm lỗ trên mâm mới.","Thay mâm mà giữ bu lông cũ.","Cẩu quá tải ngay hôm lắp xong để thử."),
link("Trang cần đọc tiếp",("/blogs/news/quy-trinh-lap-dat-bao-duong-mam-quay-toa-cau","Cho thợ lắp","Quy trình lắp đặt, bảo dưỡng mâm cẩu"),("/pages/mam-quay-toa-can-cau","Hiểu cái mâm","Mâm quay toa là gì"),("/blogs/news/so-sanh-mam-quay-toa-cau-tadano-unic-soosan-kanglim","So các hãng","So sánh mâm quay toa cẩu"),("/products/mam-quay-toa-soosan","Cẩu Soosan","Mâm quay toa Soosan"),("/products/mam-quay-toa-kanglim","Cẩu Kanglim","Mâm quay toa Kanglim"),("/products/mam-quay-toa-cau-tadano-unic-3-5-tan","Cẩu Nhật 3–5 tấn","Mâm quay toa Tadano, Unic"),("/products/mam-quay-toa-cau-zoomlion-xcmg","Cẩu Trung Quốc","Mâm quay toa Zoomlion, XCMG"),("/products/mam-quay-toa-cau-sany","Cẩu Sany","Mâm quay toa Sany"),("/products/mam-quay-toa-slewing-bearing-cau-css-hiab","Cẩu Hiab","Mâm CSS cho cẩu Hiab"),("/collections/dongyang","Mua cả xe","Xe tải gắn cẩu Dongyang"),("/collections/mam-quay-toa-xe-tai-gan-cau","Cả nhóm","Mâm quay toa xe cẩu")),
faq("Người tìm mâm quay toa xe cẩu hỏi",("Mâm quay toa xe cẩu giá bao nhiêu?","Theo cỡ cẩu và mã máy. Mâm SS1506 rẻ hơn mâm SS3506 nhiều. Gửi ảnh tem qua 0918 666 480 để báo đúng."),("Dongyang 1506 và 1406 có chung mâm không?","Cùng nhóm cỡ nhỏ, nhưng phải đối chiếu số máy và lỗ bu lông. Đừng đặt chỉ theo tên."),("Có bán mâm quay toa cũ không?","Mâm bãi thì rãnh bi không kiểm được bằng mắt. Chúng tôi khuyên dùng mâm mới cho cẩu còn đi làm."),("Thay mâm có phải đăng kiểm lại?","Thay đúng loại thì không đổi kết cấu xe, nhưng cẩu nên thử tải, kiểm định lại trước khi nhận việc."),("Mâm này bảo hành sao?","Theo phiếu của từng đơn hàng. Hỏng do lắp sai, thiếu mỡ thì không tính."),("Tem nhôm mất rồi thì sao?","Đo mâm cũ theo bảng phía trên, gửi kèm ảnh toàn cẩu và ảnh chân đế.")),
chot("Cẩu Dongyang đang giật hay đang kêu?","Quay một đoạn video, gửi kèm ảnh tem. Có khi chỉ phải thay pinion.",["Nghe video, đoán bệnh trước khi bán hàng","Tra mã theo tem, số máy miễn phí","Bán kèm bu lông, phớt, pinion nếu cần","Giao toàn quốc, hướng dẫn thợ lắp"],"mâm quay toa Dongyang | mâm quay toa | mâm quay toa xe cẩu | mâm xoay | mâm quay | Dongyang SS1506"))

 T=[("Tadano TM30","456","238","78,5","11-Ø18","(20–1)-Ø20","74"),("Tadano TM45","523","309","73","9-M18×2,5","(24–1)-Ø20","85"),("Tadano ZFX500","559","336","73","10-M18×2,5","(26–1)-Ø22","91"),("Tadano Z300","456","240","76","10-M18×2,5","(22–1)-Ø22","74"),("Unic UR30V","456","238","74","11-Ø18","(20–1)-Ø22","74"),("Unic UR330","456","238","74","11-M16×2","(20–1)-Ø20","74"),("Unic UR500 (OL)","544","295","79","12-M18×2,5","(24–1)-Ø22","89"),("Unic UR500 (NE)","544","295","79","14-M18×2,5","(24–1)-Ø22","89"),("Unic UV500","544","295","79","14-M18×2,5","(25–1)-Ø22","89")]
 ghi('mam-quay-toa-cau-tadano-unic-3-5-tan',[MC,"Mâm quay toa cẩu Tadano, Unic 3–5 tấn"],
hero("Bốn cái mâm cùng 456 mm, cùng 74 răng, mà không cái nào lắp thay cái nào",[("9","mã","Có đủ số đo"),("456–559","mm","Đường kính ngoài"),("74–91","răng","Tùy cẩu"),("Shinil","","Hàn Quốc")],(P+"ket-qua-0005-1k-vietnhatcorp_85b8c784ab714553b9760c9bc02ae8c7.jpg","Mâm quay toa cẩu Tadano Unic 3–5 tấn của Shinil, răng ngoài")),
mo(["<strong>Mâm quay toa cẩu Tadano, Unic 3–5 tấn</strong> do Shinil Precision (Hàn Quốc) sản xuất, là hàng thay thế theo đúng số đo gốc, không phải phụ tùng do Tadano hay Unic phát hành.",
"Lắp được cho Tadano Z300, TM30, TM45, ZFX500 và Unic UR30V, UR330, UR500, UV500. Riêng Z300, TM30, TM45, bảng của Shinil ghi dùng được cho cả hai hãng."],
"Trang này giúp",["Xưởng sửa cẩu 3 tấn, 5 tấn đời cũ","Chủ xe mất tem, phải đo để tra","Người cần đủ chín mã trên một bảng"],
"Trang này không có",["Cẩu Hàn Quốc: xem Soosan, Kanglim, Dongyang","Cẩu Tadano, Unic trên 5 tấn","Mâm hàng hãng nguyên hộp Tadano, Unic"]),
tim("Chiều cao là chỗ tố cáo mâm nào ra mâm nào",["TM30, Z300, UR30V, UR330 đều 456 mm, 74 răng. Úp thước lên thì giống hệt. Đo chiều cao mới lòi ra:"],
[(78.5,"Tadano TM30","cao 78,5 mm, lỗ ngoài trơn Ø18"),(76,"Tadano Z300","cao 76 mm, lỗ ngoài ren M18"),(74,"Unic UR30V","cao 74 mm, lỗ ngoài trơn Ø18"),(74,"Unic UR330","cao 74 mm, lỗ ngoài ren M16")],
["Lấy mâm UR30V lắp cho TM30 thì thấp hơn 4,5 mm. Trụ hạ xuống chừng ấy, pinion ăn lệch, răng mòn một nửa bề rộng. Xe vẫn chạy được mấy tháng, đủ lâu để người ta quên nguyên nhân.","Hai Unic cùng cao 74 thì nhìn lỗ: suốt là UR30V, có ren là UR330."],
"Theo bảng số đo của Shinil Precision."),
luoi("Chín mã, bảy số đo","Mâm quay toa Shinil cho Tadano và Unic",["Cẩu","Ngoài (mm)","Trong (mm)","Cao (mm)","Lỗ vòng ngoài","Lỗ vòng trong","Số răng"],T,"(24–1) là 24 vị trí nhưng chừa một chỗ không khoan. Lỗ vòng ngoài chia không đều, lỗ vòng trong chia đều. Nguồn: Shinil Precision, cập nhật 09/2026.",
sau=["UR500 có hai bản, 12 lỗ và 14 lỗ ngoài. UV500 giống UR500 bản 14 lỗ, khác ở vòng trong: 25 vị trí thay vì 24. Ba mâm này nhất định phải đếm lỗ."]),
goi("Đo được chiều cao và đếm lỗ ngoài rồi? Nhắn hai số, chúng tôi trả lời mã nào.","Nhắn hai số đo"),
anh("Mâm Shinil trong kho",[(F+"ket-qua-0009-1k-vietnhatcorp_d19bd6e6ca034a929524e48ac2b615fb_1024x1024.jpg","Mâm quay toa Shinil nhìn từ trên, lỗ vòng trong và răng ngoài","Vòng trong thiếu một lỗ","Chỗ chừa không khoan thường nằm ở điểm bít lỗ nạp bi. Khi lắp, quay điểm này sang hông, tránh hướng cẩu hay làm việc nhất."),
(F+"ket-qua-0008-1k-vietnhatcorp_539a2db4a8c047139d58aecdef82862b_1024x1024.jpg","Cận cảnh vành răng và hai hàng lỗ của mâm quay toa Shinil","Răng tôi bề mặt","Bề mặt răng cứng, lõi vẫn dẻo để chịu va. Răng mòn qua lớp cứng thì xuống rất nhanh, nên thấy đỉnh răng nhọn là lên kế hoạch thay."),
(P+"ket-qua-0002-1k-vietnhatcorp__1__68a9dbe1b49d480da76a142324fa3f3b.jpg","Mâm quay toa đã bọc nilon trong kho phụ tùng","Hàng bọc kín tới lúc lắp","Đừng bóc ra để ở góc xưởng. Bụi mài bay vào khe là hỏng từ khi chưa chạy.","Ảnh minh họa")]),
chu("Đo năm số trong mười phút","Ngoài: từ đỉnh răng tới đỉnh răng đối diện. Trong: hai hướng vuông góc. Cao: đặt mâm nằm phẳng, đo từ mặt dưới cùng tới mặt trên cùng. Lỗ ngoài: đếm, thử xem có ren. Lỗ trong: đếm, nhớ ghi chỗ thiếu.",
"Thước kẹp đo chiều cao phải chuẩn tới nửa milimét, vì các mã chỉ chênh nhau 2 mm. Rửa sạch mỡ bùn trước, một lớp bùn khô đã dày hơn 2 mm rồi."),
chu("Lỗ không đều, đừng tự chia góc","Lỗ vòng ngoài của cẩu Nhật chia không đều để tránh chỗ vướng trên chân đế. Hai mâm cùng 11 lỗ mà chia khác nhau thì vẫn không bắt được. Úp tờ giấy cứng lên mâm cũ, đục dấu từng lỗ, chụp ảnh kèm thước gửi cho chúng tôi là cách chắc tay nhất."),
chu("Cẩu 3 tấn đời cũ có đáng thay mâm mới?","Cẩu Nhật 3–5 tấn khung chắc, thủy lực bền, nên nhiều chiếc trên hai mươi năm vẫn đi làm. Nếu cần chưa nứt, trụ chưa cong, bơm còn áp thì thay mâm, bạc, phớt là chạy thêm được lâu.",
"Còn cần đã hàn vá, trụ nghiêng, chân chống tụt thì cộng hết tiền sửa lại rồi so với cẩu khác. Đừng thay mâm trước rồi mới phát hiện trụ nứt."),
bang("Hàng Shinil: thông tin mua","Mâm thay thế, răng ngoài",[
("HÀNG",[("Hãng làm","Shinil Precision, Hàn Quốc"),("Loại","Thay thế theo số đo gốc"),("Vật liệu","Thép hợp kim, răng tôi cao tần"),("Lắp","Thay thẳng, không khoan sửa khi đúng mã")]),
("DÙNG CHO VIỆC",[("Xe tải gắn cẩu 3–5 tấn","Vật liệu xây dựng, kho bãi"),("Lắp máy, bốc máy","Cần quay êm, dừng đúng chỗ"),("Gỗ, nông sản","Bụi nhiều, bơm mỡ dày hơn")])],
"Thời gian có hàng báo theo từng mã."),
so("Bốn dấu hiệu, có hai thì kiểm ngay","Quay cẩu nghe ken két hoặc lục cục?","Trụ lắc khi nhấc hàng nặng?","Đẩy tay vào cần thấy rơ ở gốc?","Mỡ rỉ ra quanh phớt, có vụn sáng?"),
do("Tránh","Chọn mâm chỉ theo 456 mm và 74 răng.","Chêm long đền dưới mâm thấp cho đủ cao.","Lắp xong chưa bơm mỡ đã cẩu."),
link("Đọc thêm, tra thêm",("/blogs/news/kinh-nghiem-chon-mam-quay-toa-cau-tadano-unic-3-5-tan","Cách chọn","Chọn mâm quay toa cẩu Tadano, Unic"),("/blogs/news/so-sanh-mam-quay-toa-cau-tadano-unic-soosan-kanglim","So các hãng","So sánh mâm quay toa cẩu"),("/blogs/news/quy-trinh-lap-dat-bao-duong-mam-quay-toa-cau","Cho thợ","Quy trình lắp đặt, bảo dưỡng"),("/products/mam-quay-toa-soosan","Cẩu Soosan","Mâm quay toa Soosan"),("/products/mam-quay-toa-kanglim","Cẩu Kanglim","Mâm quay toa Kanglim"),("/products/mam-quay-toa-dongyang","Cẩu Dongyang","Mâm quay toa Dongyang"),("/products/mam-quay-toa-cau-zoomlion-xcmg","Cẩu Trung Quốc","Mâm quay toa Zoomlion, XCMG"),("/products/mam-quay-toa-cau-sany","Cẩu Sany","Mâm quay toa Sany"),("/products/mam-quay-toa-slewing-bearing-cau-css-hiab","Cẩu Hiab","Mâm CSS cho cẩu Hiab"),("/collections/mam-quay-toa-xe-tai-gan-cau","Cả nhóm","Mâm quay toa xe cẩu")),
faq("Xưởng và chủ xe hỏi",("Tadano và Unic có chung mâm không?","Ở ba mã Z300, TM30, TM45 thì bảng Shinil ghi dùng cho cả hai. Các mã khác riêng từng hãng."),("Đây có phải hàng chính hãng Tadano?","Không. Là hàng Shinil làm theo số đo gốc."),("Giá mâm bao nhiêu?","Theo mã. Gọi hoặc nhắn 0918 666 480 kèm số đo để có giá đúng."),("UR500 và UV500 đổi nhau được không?","Không. Vòng trong lệch một vị trí lỗ."),("Có hàng cũ không?","Mâm cũ khó biết rãnh bi còn tốt không. Cẩu còn làm hằng ngày thì nên dùng mới."),("Tự lắp được không?","Cần cẩu nhấc trụ và cờ lê lực. Xưởng quen cẩu tải làm sẽ an toàn hơn.")),
chot("Mâm cũ còn nằm trên xe hay đã tháo ra?","Còn trên xe thì gửi ảnh tem. Tháo rồi thì gửi năm số đo. Cách nào cũng ra mã.",["Đối chiếu đủ bảy cột trước khi báo giá","Phân biệt giúp các bản UR500, UV500","Gửi hướng dẫn lắp cho thợ","Giao toàn quốc"],"mâm quay toa cẩu Tadano | mâm quay toa Unic | mâm quay toa xe cẩu | Shinil | TM30 | Z300 | UR330"))
if __name__=='__main__':a()
