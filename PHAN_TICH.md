1. Chạy tay 4 lần hỏi giá đầu tiên với mã cũ

Lần 1: quote(5.2, "Bike") -> khóa 5, gọi dịch vụ: Có, _cache: {5: 35400}
Lần 2: quote(5.2, "Car") -> khóa 5, gọi dịch vụ: Không, _cache: {5: 35400}
Lần 3: quote(5.8, "Bike") -> khóa 5, gọi dịch vụ: Không, _cache: {5: 35400}
Lần 4: quote(5.24, "Bike") -> khóa 5, gọi dịch vụ: Không, _cache: {5: 35400}

2. Vì sao Car 5,2 km trả giá của Bike? Vì sao không dùng list làm khóa?

- Khóa cũ chỉ có int(distance_km), thiếu loại xe vehicle. Bike và Car đều ra khóa 5 nên Car lấy nhầm giá của Bike.
- Không dùng list làm khóa dict vì list thay đổi được và không hashable, Python báo lỗi TypeError. Nên dùng tuple như (5.2, "Car").

3. So sánh int(distance_km) và round(distance_km, 1)

5,2 km: int = 5, round = 5.2
5,24 km: int = 5, round = 5.2
5,8 km: int = 5, round = 5.8
5,25 km: int = 5, round = 5.2 do Python làm tròn nửa về số chẵn
- Dùng int: cả 4 số đều trùng khóa 5.
- Dùng round(..., 1): 5.2, 5.24, 5.25 trùng khóa 5.2; 5.8 là khóa riêng 5.8.

4. Nếu gọi dịch vụ bằng quãng đường gốc thay vì đã làm tròn

- Giá lưu trong bộ nhớ đệm phụ thuộc vào thứ tự hỏi đầu tiên của khóa đó.
- Ví dụ Bike khóa 5.2: hỏi 5.2 trước thì lưu 35400 nên sau đó 5.24 cũng ra 35400; hỏi 5.24 trước thì lưu 35500 nên sau đó 5.2 cũng ra 35500.

5. Vì sao self._cache.clear không xóa gì và không báo lỗi?

- Thiếu dấu ngoặc () nên Python chỉ lấy tên hàm chứ không gọi chạy, cú pháp vẫn hợp lệ nên không báo lỗi.
- Sửa thành self._cache.clear().

6. Số lần gọi dịch vụ và thời gian tiết kiệm

- Sau khi sửa: trước reset() gọi 3 lần; cả kịch bản thêm 1 lần sau reset() gọi 4 lần.
- Không có bộ nhớ đệm: gọi 1.005 lần gồm 4 lần đầu, 1.000 lần lặp và 1 lần sau reset().
- Tiết kiệm 1.001 lần gọi, tương đương 1.001 x 300 ms = 300.300 ms = 300,3 giây, khoảng 5 phút.

7. Năm bộ dữ liệu thử

1. Cùng quãng đường hai loại xe 5.2 Bike và 5.2 Car: Bike 35400, Car 90700, gọi 2 lần, lưu 2 giá.
2. Hai quãng đường làm tròn về cùng 0,1 km là 5.24 và 5.2 Bike: đều ra 35400, gọi 1 lần, lưu 1 giá.
3. Hỏi lại sau reset(): size về 0, hỏi lại Car 5.2 với surge 1.5 ra 136100, lưu 1 giá.
4. Đổi surge 1.5 nhưng không gọi reset(): vẫn trả giá cũ 90700, không gọi dịch vụ thêm.
5. Hỏi 1.000 lần cùng khóa 5.2 Car: đều ra 90700, gọi 1 lần, lưu 1 giá.

8. Bộ nhớ đệm có lớn mãi không? Số khóa tối đa và khi nào không nên dùng

- Không lớn mãi nếu quãng đường có giới hạn và có gọi reset() khi đổi surge.
- Quãng đường 0,1 đến 50,0 km cách nhau 0,1 km có 500 mốc, nhân 2 loại xe -> tối đa 1.000 khóa.
- Không đáng dùng khi yêu cầu ít lặp lại, khóa khác nhau hoặc surge đổi liên tục, hoặc hàm tính giá gốc đã rất nhanh.
