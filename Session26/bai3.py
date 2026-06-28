
# 1. PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP (CODE REVIEW):

#    - Sơ đồ cấu trúc kế thừa:
#           [ ABC (Abstract Base Class) ]
#                        │
#                  [ Champion ] (Lớp cha trừu tượng)
#                 /            \\
#      [ Warrior ]              [ Mage ] (Các lớp con cụ thể)

#    - Phân tích đa hình (Polymorphism):
#      Phương thức `calculate_skill_damage()` được khai báo dưới dạng `@abstractmethod` 
#      ở lớp cha `Champion`, ép buộc mọi lớp con phải định nghĩa lại. Chiến binh tính 
#      sát thương theo chỉ số Giáp (`shield_bonus`), trong khi Pháp sư tính theo Hệ số 
#      phép thuật (`ability_power`). Khi vòng lặp duyệt qua danh sách tướng, nó chỉ cần 
#      gọi chung một tên hàm `.calculate_skill_damage()`. Nếu sau này Studio muốn thêm 
#      hệ mới như Assassin hay Ranger, ta chỉ cần tạo lớp con mới kế thừa `Champion` và 
#      override lại hàm này. Code cốt lõi của hệ thống Auto-Battler hoàn toàn không phải 
#      sửa đổi hay chắp vá thêm các câu lệnh rẽ nhánh `if/else`.

#    - Phân tích Nạp chồng toán tử (Operator Overloading):
#      + Toán tử `__gt__(self, other)`: So sánh trực tiếp giá trị trả về từ phương thức 
#        `get_combat_power()` giữa 2 đối tượng quân cờ.
#      + Toán tử `__add__(self, other)`: Để tính tổng chiến lực đội hình bằng hàm `sum()`, 
#        Python sẽ khởi đầu bằng việc lấy số nguyên `0` cộng với đối tượng đầu tiên. Do đó, 
#        phương thức `__add__` phải kiểm tra kiểu dữ liệu của `other`. Nếu `other` là một 
#        `Champion`, ta cộng điểm chiến lực của cả hai. Nếu `other` là một số thực hoặc số 
#        nguyên (int/float), ta cộng điểm chiến lực của `self` với số đó. Điều này giúp 
#        toán tử `+` linh hoạt, xử lý mượt mà cả hai trường hợp `Champion + Champion` 
#        và `Champion + int`.

# 2. QUY TRÌNH XỬ LÝ CÁC EDGE CASES (BẪY DỮ LIỆU):
#    - Bẫy 1: Kế thừa từ `abc.ABC` đảm bảo không thể khởi tạo trực tiếp `Champion()`.
#    - Bẫy 2: Hàm xử lý dữ liệu đầu vào chuẩn hóa số <= 0 về mặc định là 100.
#    - Bẫy 3: Hệ thống bắt lỗi KeyError/IndexError khi tìm mã tướng và thông báo lỗi 
#             nhưng vẫn tiếp tục vòng lặp mà không sập server.
#    - Bẫy 4: Kiểm tra sự tồn tại của `champion_id` trong `champion_pool` trước khi thêm mới.


from abc import ABC, abstractmethod


class Champion(ABC):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        # Bẫy 2: Chỉ số âm hoặc bằng 0 đưa về giá trị mặc định là 100
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        pass

    def get_combat_power(self) -> float:
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        elif isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        return self.base_atk * self.ability_power


def validate_positive_int(prompt: str) -> int:
    while True:
        try:
            val = int(input(prompt))
            return val
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

def validate_positive_float(prompt: str) -> float:
    while True:
        try:
            val = float(input(prompt))
            return val
        except ValueError:
            print("Vui lòng nhập một số thực hợp lệ!")


def display_pool(pool: dict):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<6} | {'ATK':<6} | {'Chỉ số riêng':<18} | {'Chiến lực'}")
    print("-" * 85)
    for c in pool.values():
        class_name = c.__class__.__name__
        if class_name == "Warrior":
            spec_info = f"Armor: {c.shield_bonus}"
        else:
            spec_info = f"AP: {c.ability_power}"
        
        print(f"{c.champion_id:<8} | {c.name:<18} | {class_name:<8} | {c.base_hp:<6} | {c.base_atk:<6} | {spec_info:<18} | {c.get_combat_power():.0f}")
    print("-" * 85)


def add_champion(pool: dict):
    print("\n--- THÊM QUÂN CỜ MỚI ---")
    print("Chọn hệ tướng: 1 - Warrior, 2 - Mage")
    choice = input("Nhập lựa chọn của bạn: ").strip()
    if choice not in ["1", "2"]:
        print("Lựa chọn hệ tướng không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip().upper()
    # Bẫy 4: Kiểm tra trùng mã tướng
    if c_id in pool:
        print(f"Lỗi: Mã tướng [{c_id}] đã tồn tại trong bể tướng!")
        return

    name = input("Nhập tên tướng: ").strip()
    hp = validate_positive_int("Nhập HP: ")
    atk = validate_positive_int("Nhập ATK: ")

    if choice == "1":
        armor = validate_positive_int("Nhập Armor (Shield Bonus): ")
        new_champ = Warrior(c_id, name, hp, atk, armor)
        pool[c_id] = new_champ
        print(f"\nThêm tướng Warrior thành công!")
    else:
        ap = validate_positive_float("Nhập hệ số phép thuật (Ability Power): ")
        new_champ = Mage(c_id, name, hp, atk, ap)
        pool[c_id] = new_champ
        print(f"\nThêm tướng Mage thành công!")

    print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")


def compare_champions(pool: dict):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    # Bẫy 3: Mã tướng không tồn tại
    if id1 not in pool:
        print(f"Mã tướng [{id1}] không hợp lệ, không tìm thấy!")
        return
    if id2 not in pool:
        print(f"Mã tướng [{id2}] không hợp lệ, không tìm thấy!")
        return

    c1 = pool[id1]
    c2 = pool[id2]

    print("\nThông tin so sánh:")
    print(f"{c1.champion_id} - {c1.name} | Hệ: {c1.__class__.__name__} | Chiến lực: {c1.get_combat_power():.0f}")
    print(f"{c2.champion_id} - {c2.name} | Hệ: {c2.__class__.__name__} | Chiến lực: {c2.get_combat_power():.0f}")

    # Sử dụng nạp chồng toán tử '>' để so sánh
    if c1 > c2:
        print(f"Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(f"Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print(f"Kết quả: Hai quân cờ ngang tài ngang sức!")


def calculate_team_power(pool: dict):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    ids = [i.strip().upper() for i in raw_input.split(",") if i.strip()]

    if not ids:
        print("Danh sách đội hình trống!")
        return

    valid_champions = []
    print("\nDanh sách đội hình:")
    idx = 1
    for c_id in ids:
        if c_id in pool:
            champ = pool[c_id]
            valid_champions.append(champ)
            print(f"{idx}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
            idx += 1
        else:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")

    if not valid_champions:
        print("Không có tướng hợp lệ nào trong đội hình ra sân.")
        return

    total_power = sum(valid_champions)
    print(f"Tổng chiến lực đội hình: {total_power:.0f}")



def main():
    # Khởi tạo bể tướng mặc định ban đầu
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
    }

    while True:
        print("\n=== RIKKEI RPG - AUTO-BATTLER MANAGER ===")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh sức mạnh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình ra sân")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_pool(champion_pool)
        elif choice == "2":
            add_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 5!")

if __name__ == "__main__":
    main()