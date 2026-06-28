# 1. PHÂN TÍCH THIẾT KẾ HỆ THỐNG (SYSTEM DESIGN DOCUMENT):

#    - Abstract Base Class:
#      Lớp `Equipment` đóng vai trò là một giao diện trừu tượng (Interface/Abstract Template), 
#      định hình tiêu chuẩn chung cho toàn bộ trang bị trong game. Việc sử dụng decorator 
#      `@abstractmethod` cho hàm `calculate_total_damage()` sẽ tạo ra một ràng buộc nghiêm ngặt ở 
#      tầng kiến trúc. Nếu một lập trình viên "hậu bối" tạo thêm lớp `Bow` (Cung tên) kế thừa từ 
#      `Equipment` mà quên không ghi đè (override) phương thức này, Python sẽ lập tức chặn lại và 
#      ném ra lỗi `TypeError` ngay khi khởi tạo đối tượng `Bow()`, ngăn ngừa hoàn toàn lỗi logic 
#      thiếu hàm ở giai đoạn Runtime trong trận đấu.

#    - Multiple Inheritance & MRO (Đa kế thừa & Thứ tự phân giải phương thức):
#      Thứ tự MRO của lớp MagicSword sẽ là: 
#      MagicSword -> Weapon -> MagicMixin -> Equipment -> abc.ABC -> object
#      Để đảm bảo cơ chế hợp nhất và truyền chuỗi khởi tạo chính xác theo MRO khi sử dụng super(), 
#      các lớp cha trong chuỗi thiết kế cần tuân thủ cấu trúc hợp tác (cooperative methods) hoặc 
#      gọi tường minh. Vì `Weapon` và `MagicMixin` có bộ tham số khác nhau, việc áp dụng super() 
#      thuần túy trong `MagicMixin` có thể dẫn đến lỗi nếu không bọc `**kwargs`. Để đảm bảo tính 
#      tuyệt đối an toàn, tường minh và tránh thất lạc thuộc tính, hàm `__init__` của MagicSword 
#      sẽ được cấu hình như sau:
#         def __init__(self, name, base_damage, upgrade_level, magic_power):
#             Weapon.__init__(self, name, base_damage, upgrade_level)
#             MagicMixin.__init__(self, magic_power)

#    - Polymorphism (Tính đa hình):
#      Ở Chức năng 1, tính đa hình thể hiện qua việc mã nguồn máy chủ không cần dùng bất kỳ câu lệnh 
#      rẽ nhánh kiểm tra kiểu dữ liệu (như `if isinstance(item, MagicSword):`) để ép kiểu hay phân 
#      tách thuật toán. Hệ thống chỉ cần gọi `item.calculate_total_damage()`. Lúc này, tùy thuộc vào 
#      việc đối tượng thực tế tại ô nhớ đó là `Weapon` hay `MagicSword`, Python sẽ tự động kích hoạt 
#      phương thức tính toán tương ứng của lớp đó.

#    - Operator Overloading (Mã giả cho phương thức __add__):
#      FUNCTION __add__(self, other):
#         IF NOT isinstance(other, Equipment) THEN
#             RETURN RAISE TypeError("Chỉ có thể dung hợp giữa các trang bị!")
#         ENDIF
#         new_name = "Fusion(" + self.name + " + " + other.name + ")"
#         new_base_damage = self.base_damage + other.base_damage
#         new_upgrade_level = self.upgrade_level + other.upgrade_level
#         new_weapon = Weapon(new_name, new_base_damage, new_upgrade_level)
#         RETURN new_weapon
#      END FUNCTION

# 2. QUY TRÌNH XỬ LÝ CÁC EDGE CASES (BẪY DỮ LIỆU):
#    - Bẫy 1: Kế thừa từ `abc.ABC` và thiết lập `@abstractmethod` giúp ngăn chặn việc gọi `Equipment()`.
#    - Bẫy 2: Kiểm tra `isinstance(other, Equipment)` trong `__add__` và `__gt__`. Nếu không thỏa mãn, 
#             trả về thông báo lỗi thay vì để hệ thống crash ngầm.
#    - Bẫy 3: Phân rã cấu trúc và gọi hàm khởi tạo tường minh của các lớp cha giúp `MagicSword` không 
#             bao giờ bị mất mát hay thiếu hụt dữ liệu thành phần.


from abc import ABC, abstractmethod

class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self) -> float:
        pass


class Weapon(Equipment):
    def __init__(self, name: str, base_damage: float, upgrade_level: int = 0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self) -> float:
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print(">> Lỗi: Chỉ có thể so sánh giữa các trang bị!")
            return False
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print(">> Lỗi: Chỉ có thể dung hợp giữa các trang bị!")
            return None
        
        fusion_name = f"Fusion({self.name} + {other.name})"
        fusion_base_damage = self.base_damage + other.base_damage
        fusion_upgrade_level = self.upgrade_level + other.upgrade_level
        
        return Weapon(fusion_name, fusion_base_damage, fusion_upgrade_level)


class MagicMixin:
    def __init__(self, magic_power: float):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"✨ Vũ khí đang phát sáng luồng năng lượng ma thuật huyền bí (Sức mạnh: {self.magic_power})! ✨")


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name: str, base_damage: float, upgrade_level: int, magic_power: float):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self) -> float:
        return Weapon.calculate_total_damage(self) + self.magic_power


def input_positive_number(prompt: str, is_float: bool = False) -> float:
    while True:
        try:
            val = float(input(prompt)) if is_float else int(input(prompt))
            if val <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue
            return val
        except ValueError:
            print("Đầu vào không hợp lệ! Vui lòng nhập số.")


def format_weapon_name(name: str) -> str:
    return name.strip().title()


def display_inventory(inventory: list):
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return

    print(f"{'STT':<5} | {'Tên vũ khí':<30} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
    print("-" * 75)
    for idx, item in enumerate(inventory, 1):
        type_name = item.__class__.__name__
        print(f"{idx:<5} | {item.name:<30} | {type_name:<12} | {item.upgrade_level:<5} | {item.calculate_total_damage():.0f}")
    print("-" * 75)


def craft_physical_weapon(inventory: list):
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
    raw_name = input("Nhập tên vũ khí: ")
    name = format_weapon_name(raw_name)
    base_damage = input_positive_number("Nhập sát thương gốc: ", is_float=True)
    upgrade_level = int(input_positive_number("Nhập cấp cường hóa: "))

    new_weapon = Weapon(name, base_damage, upgrade_level)
    inventory.append(new_weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {new_weapon.name}")
    print(f"Loại: Weapon")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")


def craft_magic_sword(inventory: list):
    print("\n--- RÈN KIẾM MA THUẬT ---")
    raw_name = input("Nhập tên kiếm ma thuật: ")
    name = format_weapon_name(raw_name)
    base_damage = input_positive_number("Nhập sát thương gốc: ", is_float=True)
    upgrade_level = int(input_positive_number("Nhập cấp cường hóa: "))
    magic_power = input_positive_number("Nhập sức mạnh phép thuật: ", is_float=True)

    new_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
    inventory.append(new_sword)

    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {new_sword.name}")
    print(f"Loại: MagicSword")
    print(f"Cấp cường hóa: {new_sword.upgrade_level}")
    print(f"Sát thương gốc: {new_sword.base_damage:.0f}")
    print(f"Sức mạnh phép thuật: {new_sword.magic_power:.0f}")
    print(f"Sát thương tổng: {new_sword.calculate_total_damage():.0f}")
    new_sword.cast_glow()


def appraise_weapons(inventory: list):
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    w1 = inventory[0]
    w2 = inventory[1]

    print("Vũ khí thứ nhất:")
    print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage():.0f}\n")
    print("Vũ khí thứ hai:")
    print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage():.0f}\n")

    if w1 > w2:
        print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
    elif w2 > w1:
        print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
    else:
        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")


def fuse_weapons(inventory: list):
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
    w1 = inventory[0]
    w2 = inventory[1]

    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage():.0f}")
    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {w2.base_damage:.0f} (base_damage)")

    new_weapon = w1 + w2

    if new_weapon is not None:
        inventory.pop(0)
        inventory.pop(0)
        inventory.append(new_weapon)

        print("\n>> Dung hợp vũ khí thành công!")
        print(f"Đã xóa khỏi kho: {w1.name}")
        print(f"Đã xóa khỏi kho: {w2.name}\n")
        print(f"Vũ khí mới: {new_weapon.name}")
        print(f"Loại: {new_weapon.__class__.__name__}")
        print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
        print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")


def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===============")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            craft_physical_weapon(inventory)
        elif choice == "3":
            craft_magic_sword(inventory)
        elif choice == "4":
            appraise_weapons(inventory)
        elif choice == "5":
            fuse_weapons(inventory)
        elif choice == "6":
            print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6!")

if __name__ == "__main__":
    main()