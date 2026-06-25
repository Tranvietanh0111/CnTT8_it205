# 1. Class Attributes (Thuộc tính Lớp):
#    - service_charge: Lưu mức phụ phí dịch vụ chung toàn hệ thống (mặc định ban đầu là 0.0). 
#      Biến này dùng chung cho mọi đồ uống để đảm bảo tính đồng bộ dữ liệu khi thay đổi.

# 2. Instance Attributes (Thuộc tính Đối tượng):
#    - item_id: Mã món (Public - Công khai).
#    - item_name: Tên món (Public - Công khai).
#    - __base_price: Giá gốc của từng món (Private - Được đóng gói bảo mật bằng cơ chế Name Mangling).
#    - __is_available: Trạng thái kinh doanh (Private - Được đóng gói bảo mật bằng cơ chế Name Mangling).

# 3. Methods (Các Phương thức):
#    - __init__(self, item_id, item_name, base_price): Khởi tạo mã món, tên món và giá gốc ban đầu. 
#      Trạng thái mặc định __is_available luôn là True (Đang bán).
#    - Getters/Setters:
#      * @property base_price: Cho phép đọc giá gốc một cách an toàn.
#      * @base_price.setter: Kiểm duyệt tính hợp lệ của giá tiền mới. Nếu giá tiền <= 0, hệ thống 
#        sẽ từ chối cập nhật, in thông báo lỗi và giữ nguyên giá cũ.
#      * @property is_available: Cho phép đọc trạng thái kinh doanh của món ăn dưới dạng chuỗi 
#        ("Đang bán" hoặc "Hết hàng").
#    - Instance Methods:
#      * toggle_availability(self): Không nhận tham số ngoài self. Thực hiện đảo ngược trạng thái 
#        kinh doanh nội bộ (__is_available = not __is_available).
#      * calculate_selling_price(self): Không nhận tham số ngoài self. Thực hiện tính toán và trả về 
#        giá niêm yết theo công thức: Giá gốc + (Giá gốc * Phụ phí dịch vụ toàn hệ thống).
#    - Class Methods:
#      * update_service_charge(cls, new_rate): Nhận tham số cls và new_rate. Thực hiện cập nhật trực tiếp 
#        lên thuộc tính lớp service_charge để áp dụng tức thì cho toàn bộ thực đơn.
#    - Static Methods:
#      * is_valid_item_id(item_code): Nhận tham số độc lập item_code. Kiểm tra mã món bằng Regex

import re

class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price if base_price > 0 else 0
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return self.__base_price + (self.__base_price * MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        if isinstance(new_rate, (int, float)) and new_rate >= 0:
            cls.service_charge = new_rate
            return True
        return False

    @staticmethod
    def is_valid_item_id(item_code):
        return bool(re.match(r"^[A-Z]{2}\d{2}$", item_code))


def main():
    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000)
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
            if not menu_db:
                print("Thực đơn đang trống.")
            else:
                for idx, item in enumerate(menu_db, 1):
                    status_str = "Đang bán" if item.is_available else "Hết hàng"
                    selling_price = item.calculate_selling_price()
                    print(f"{idx}. Mã: {item.item_id} | Tên: {item.item_name:<18} | Trạng thái: {status_str:<9} | Giá niêm yết: {selling_price:,.0f} VNĐ")
        
        elif choice == "2":
            print("\n--- THÊM MÓN MỚI VÀO MENU ---")
            item_id = input("Nhập mã món: ").strip()
            
            if not MenuItem.is_valid_item_id(item_id):
                print("\nMã món không hợp lệ!")
                print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                continue
                
            is_duplicated = any(item.item_id == item_id for item in menu_db)
            if is_duplicated:
                print("\nMã món đã tồn tại trong thực đơn! Không thể thêm mới.")
                continue
                
            item_name = input("Nhập tên món: ").strip().title()
            
            try:
                base_price = int(input("Nhập giá gốc: "))
                if base_price <= 0:
                    print("Giá gốc ban đầu phải lớn hơn 0!")
                    continue
            except ValueError:
                print("Giá tiền không hợp lệ! Phải là số nguyên.")
                continue
                
            new_item = MenuItem(item_id, item_name, base_price)
            menu_db.append(new_item)
            print("\nThêm món mới thành công!")

        elif choice == "3":
            print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
            item_id = input("Nhập mã món cần cập nhật: ").strip()
            
            target_item = next((item for item in menu_db if item.item_id == item_id), None)
            if not target_item:
                print("Không tìm thấy mã món này trong hệ thống!")
                continue
                
            target_item.toggle_availability()
            status_str = "ĐANG BÁN!" if target_item.is_available else "HẾT HÀNG!"
            print(f">> Đã cập nhật {target_item.item_name} thành {status_str}")

        elif choice == "4":
            print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
            item_id = input("Nhập mã món cần đổi giá: ").strip()
            
            target_item = next((item for item in menu_db if item.item_id == item_id), None)
            if not target_item:
                print("Không tìm thấy mã món này trong hệ thống!")
                continue
                
            try:
                new_price = int(input("Nhập giá tiền mới: "))
            except ValueError:
                print("Giá tiền không hợp lệ! Phải là số nguyên.")
                continue
                
            target_item.base_price = new_price

        elif choice == "5":
            print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
            print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
            
            try:
                new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: "))
                if MenuItem.update_service_charge(new_rate):
                    print("Cập nhật phụ phí dịch vụ thành công!")
                else:
                    print("Cập nhật thất bại! Tỷ lệ phụ phí không được nhỏ hơn 0.")
            except ValueError:
                print("Dữ liệu nhập vào phải là một số thập phân hợp lệ!")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại số từ 1 đến 6.")


if __name__ == "__main__":
    main()