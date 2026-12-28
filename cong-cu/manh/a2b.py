import json,sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from a2 import *
def them(slug,moi,truoc='link'):
    d=json.load(open(f'{G}noi-dung/{slug}.json'));K=d['khoi'];i=next(k for k,b in enumerate(K) if b['loai']==truoc);K[i:i]=moi
    ghi(slug,d['breadcrumb'],*K)
if __name__=='__main__':
    them('may-khoan-xi-mang-dat-nippon-sharyo-dh658-135m-cu-1995',[
chu("Trụ 36 m thì khoan được cọc dài bao nhiêu?","Đầu khoan trượt dọc trụ. Nó chiếm một khúc ở trên, dưới chân lại chừa một khúc cho cụm dẫn hướng cần. Trừ hai khúc đó mới ra hành trình thật, nên trụ 36 m không cho cọc 36 m trong một lượt. Đo trên máy: hạ đầu khoan hết xuống, đánh dấu, kéo hết lên, đo lại.",
"Thiết kế cần sâu hơn thì có hai đường. Nối thêm cần khoan giữa chừng, mỗi lần nối là một lần dừng bơm, phải khoan chồng lại đoạn đã trộn để cọc không đứt mạch. Hoặc nối trụ, nhưng trụ dài thêm thì đầu khoan phải nhẹ bớt và phải có người tính lại ổn định."),
luoi("Đặt cạnh hai lựa chọn khác","DH658 cũ, Sunward hai cần và thuê đội",["Điểm so","DH658-135M đời 1995","Sunward SWCH650V-125M","Thuê đội có máy"],
[("Hợp với cọc","Một cần, đầu khoan tự chọn","Hai cần, cọc 1,6 m","Tùy đội"),("Trụ","36 m","24–37 m","Tùy đội"),("Làm được đóng cọc","Có","Không phải việc chính","Tùy đội"),("Nguồn cho đầu khoan","Theo đầu khoan lắp vào","Điện ngoài 180 kW","Đội lo"),("Vốn","Vừa, cộng tiền đầu khoan và sửa","Lớn","Trả theo mét cọc"),("Hợp khi","Việc nhiều kiểu, có thợ","Khối lượng rất lớn","Một gói rồi nghỉ")],
"So sánh để chọn hướng. Thông số hai máy theo hồ sơ từng trang.",sau=["Nhà thầu có đội đóng cọc sẵn thường chọn DH658, vì hết việc xi măng đất thì quay lại đóng cọc. Người chỉ sống bằng gói gia cố nền lớn thì máy hai cần thu hồi vốn nhanh hơn."]),
chu("Chăm máy trăm tấn: ít việc nhưng đừng bỏ","Bánh răng quay toa của dòng này ngâm trong bể mỡ, con lăn dùng phớt nổi, puly dùng bạc đạn kín. Nhờ vậy số điểm phải bơm mỡ mỗi ngày ít hơn máy đời cũ khác. Nhưng bể mỡ quay toa vẫn phải mở kiểm: mỡ lẫn nước đổi sang màu trắng đục là phớt đã hở.",
"Mốc thường dùng là thay nhớt, lọc động cơ quanh 250 giờ, lọc thủy lực quanh 500 giờ, dầu thủy lực lấy mẫu mỗi năm. Khi khoan có vữa thì cuối ca phải rửa: xi măng khô bám lên ray trụ sẽ mài mòn con trượt rất nhanh."),
chu("Giấy tờ và đường về công trường","Xin xem tờ khai hải quan, giấy kiểm định gần nhất nếu có. Máy đưa vào công trường phải kiểm định an toàn, nhân viên vận hành phải có chứng chỉ. Tuyến đường chở thân máy và trụ nên khảo sát trước hai tuần: chiều cao cầu vượt, tải cầu, giờ cấm xe quá khổ ở thành phố.")])
    them('khoan-xi-mang-dat-nippon-sharyo-dh558-110m',[
chu("Trụ 21 m so với cọc trong bản vẽ","Đầu khoan nằm trên trụ, chiếm vài mét. Phần còn lại mới là hành trình. Cọc xi măng đất 12–15 m thì trụ 21 m thường làm gọn trong một lượt. Cọc 18 m trở lên phải hỏi lại: nối cần, nối trụ hay chuyển sang máy trụ dài hơn.",
"Nối cần thì mỗi mối nối phải dừng, khoan chồng lại một đoạn để hai mẻ trộn dính nhau. Nối trụ thì cả bộ nặng thêm, vượt mốc 114 tấn là sai sách. Hai cách đều tốn thời gian, nên tính luôn vào giá mét cọc từ lúc dự thầu."),
chu("Máy đỡ công bảo dưỡng ở chỗ nào?","Con lăn, bánh căng, bánh dẫn động dùng phớt nổi. Puly dùng bạc đạn kín. Khung gầm và thân trên hàn xong đều qua xử lý ứng suất nên ít nứt mối hàn. Đó là lý do máy Nippon Sharyo vài chục tuổi vẫn còn đi làm.",
"Cái phải chăm đều là dầu thủy lực và ray trụ. Dầu bẩn làm hỏng cặp bơm pít-tông, món đắt nhất trong khoang máy. Ray trụ bám vữa khô thì con trượt mòn, đầu khoan lắc, cọc méo. Cuối ca rửa bằng nước, sáng hôm sau bôi mỡ lại."),
thanh("Kéo móc lên hết trụ 21 m mất bao lâu?","Tính ở tốc độ cáp, một đường cáp, chưa có tải:",[(41,"Cấp chậm 31 m/phút","khoảng 41 giây"),(20,"Cấp nhanh 63 m/phút","khoảng 20 giây")],["Dùng cấp nhanh khi kéo móc không, cấp chậm khi đưa cọc vào búa hoặc hạ đầu khoan sát đất. Đầu khoan nặng thường luồn nhiều đường cáp, tốc độ thật chia theo số đường."],"21 ÷ 31 × 60 và 21 ÷ 63 × 60, tốc độ theo catalogue."),
chu("Bộ phụ kiện quyết định giá","Hai chiếc DH558 cùng đời có thể chênh nhau nhiều tiền chỉ vì đồ kèm. Trụ đủ hay thiếu đốt. Có đầu khoan guồng xoắn hay không. Có búa thủy lực không. Có tời thứ tư, bộ nguồn phụ không. Khi nghe một mức giá, hỏi ngay danh sách đồ đi kèm rồi mới so với chỗ khác.",
"Đồ thiếu vẫn mua bổ sung được, nhưng phải đúng cỡ ray trụ M85D. Trước khi đặt đầu khoan, đo khoảng cách hai ray và đường kính ray, gửi cho bên bán đầu khoan xác nhận bằng văn bản.")])
