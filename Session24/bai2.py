
# 1. Hậu quả của việc để thuộc tính 'points' tự do (public):
#    - Làm mất đi tính toàn vẹn của dữ liệu (Data Integrity). Cơ sở dữ liệu sẽ bị ô nhiễm 
#      bởi các giá trị rác như số âm hoặc chuỗi ký tự ("năm mươi"). Khi hệ thống thực hiện 
#      các phép toán cộng dồn điểm (self.points += amount) sau này với dữ liệu sai kiểu, 
#      chương trình sẽ ngay lập tức bị crash (TypeError), gây đình trệ quầy thu ngân.

# 2. Bộ lọc kiểm tra dữ liệu trước khi gán:
#    - Ta cần sử dụng cặp Decorator là @property (để định nghĩa Getter cho phép đọc) 
#      và @<tên_thuộc_tính>.setter (ở đây là @points.setter) để tạo bộ lọc kiểm duyệt.

# 3. Tham số 'self' dư thừa trong hàm 'is_eligible_for_voucher':
#    - Hàm này hoàn toàn không truy cập hay thay đổi bất kỳ thuộc tính hoặc phương thức nào 
#      thuộc về một đối tượng (instance) cụ thể. Việc ép truyền 'self' bắt buộc thu ngân 
#      phải khởi tạo một chiếc thẻ "ảo" thì mới dùng được, gây lãng phí bộ nhớ và sai lệch 
#      về mặt logic nghiệp vụ khi cần kiểm tra nhanh cho khách vãng lai.

# 4. Decorator biến hàm thành hàm tiện ích độc lập và sự khác biệt:
#    - Ta cần dùng Decorator @staticmethod (Phương thức tĩnh).
#    - Sự khác biệt: @staticmethod hoàn toàn không nhận tham số mặc định nào (không có self 
#      hay cls), nó hoạt động độc lập như một hàm thông thường. Trong khi đó, @classmethod 
#      bắt buộc phải nhận tham số đầu tiên là 'cls' đại diện cho chính Class đó để truy cập 
#      hoặc sửa đổi các thuộc tính cấp Class.


class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points if isinstance(points, int) and points >= 0 else 0

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng thêm phải là số nguyên dương!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

print("--- Thử nghiệm gán dữ liệu sai ---")
card1.points = -50          
card1.points = "một trăm"   

print("\n--- Kiểm tra hàm tiện ích (Static Method) ---")
result_250k = MemberCard.is_eligible_for_voucher(250000)
result_150k = MemberCard.is_eligible_for_voucher(150000)

print(f"Hóa đơn 250k có được tặng Voucher không? {result_250k}")
print(f"Hóa đơn 150k có được tặng Voucher không? {result_150k}")

print("\n--- Trạng thái tài khoản khách hàng ---")
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")