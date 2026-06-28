

# 1. PHÂN TÍCH LỖI (CODE REVIEW):
#    - Câu 1 (Lỗi AttributeError): Lớp con Warrior khi override hàm __init__ đã
#      ghi đè hoàn toàn hàm khởi tạo của lớp cha Character mà không triệu hồi nó.
#      Do đó, các thuộc tính cơ bản như name, hp, attack_power không được khởi tạo
#      trong bộ nhớ cho đối tượng Warrior, dẫn đến lỗi AttributeError khi truy cập.
#      -> Giải pháp: Thêm super().__init__(name, hp, attack_power).

#    - Câu 2 (Cách gọi tường minh không dùng super()): Có thể dùng cú pháp:
#      Character.__init__(self, name, hp, attack_power). Tuy nhiên cách này bị
#      khuyến cáo không nên dùng vì làm cứng tên lớp cha, gây khó bảo trì khi
#      hệ thống thay đổi cấu trúc hoặc áp dụng đa kế thừa.

#    - Câu 3 (Lỗi toán tử '>'): Nếu sửa lỗi 1 mà chưa nạp chồng toán tử, dòng lệnh
#      'if w1 > w2' sẽ văng ngoại lệ `TypeError`. Lý do là Python không tự biết cách
#      so sánh 2 đối tượng phức tạp do người dùng tự định nghĩa nếu không có tiêu chí.

#    - Câu 4 (Magic method): Cần khai báo Dunder method `__gt__` (Greater Than) 
#      với 2 tham số đầu vào là `self` (đối tượng bên trái toán tử) và `other` 
#      (đối tượng bên phải toán tử).

# 2. KẾT QUẢ KIỂM THỬ KỲ VỌNG:
#    Chiến binh Arthur xuất trận!
#    Arthur mạnh hơn Lancelot!


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        if not isinstance(other, Warrior):
            return NotImplemented
        return self.get_total_power() > other.get_total_power()

if __name__ == "__main__":
    w1 = Warrior("Arthur", 1000, 150, 50)
    w2 = Warrior("Lancelot", 900, 180, 10)

    print(f"Chiến binh {w1.name} xuất trận!")

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")