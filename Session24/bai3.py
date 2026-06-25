
# 1. Tại sao 'point_value_vnd' được đặt làm Class Attribute thay vì Instance Attribute?
#    - 'point_value_vnd' là quy định chung, áp dụng đồng bộ cho TOÀN BỘ hệ thống cửa hàng. 
#      Nếu khai báo trong '__init__' bằng 'self', mỗi chiếc thẻ sẽ sở hữu một bản sao tỷ giá độc lập. 
#      Khi đó ở Chức năng 5, nếu Ban giám đốc cập nhật tỷ giá mới, hệ thống sẽ gặp rắc rối lớn vì 
#      không thể thay đổi đồng loạt cho tất cả các thẻ đã tồn tại, trừ khi phải dùng vòng lặp cập nhật 
#      từng đối tượng một, gây lãng phí bộ nhớ và dễ dẫn đến sai sót dữ liệu.

# 2. Tại sao 'is_valid_card_id' nên dùng @staticmethod? Có bắt buộc phải khởi tạo object trước không?
#    - Phương thức này thực hiện một nhiệm vụ tiện ích thuần túy: kiểm tra tính hợp lệ của một chuỗi ký tự 
#      nhập vào. Nó hoàn toàn không truy xuất hay thay đổi bất kỳ trạng thái nào của đối tượng (self) hay 
#      của lớp (cls). 
#    - Vì thế, việc dùng @staticmethod là hoàn toàn chính xác về mặt kiến trúc. Thu ngân KHÔNG CẦN và KHÔNG 
#      BẮT BUỘC phải tạo ra một object thẻ ảo trước thì mới kiểm tra được mã thẻ.

# 3. Tính Đóng gói (Encapsulation) thông qua Name Mangling (__points) giải quyết bài toán bảo mật nào?
#    - Cơ chế Name Mangling (__points) chặn đứng lỗ hổng bảo mật nghiêm trọng: nhân viên gian lận, cố tình 
#      hoặc vô ý sử dụng toán tử gán (ví dụ: card.points = 1000) để tự ý thay đổi điểm số từ bên ngoài. 
#    - Nó ép buộc mọi biến động về điểm số phải đi qua hai "cửa khẩu" kiểm duyệt logic chặt chẽ là hàm 
#      'earn_points' và 'redeem_points', bảo vệ tính toàn vẹn dữ liệu và tránh thất thoát tài chính cho quán.


import re

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        if isinstance(new_value, int) and new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            return 0
        
        points_earned = bill_amount // 10000
        self.__points += points_earned
        
        if self.__points >= 100:
            self.__tier = "VIP"
            
        return points_earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0
        
        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        return True, discount_amount


def main():
    cards_database = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    cards_database[0].earn_points(1500000)
    cards_database[1].earn_points(200000)

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Hệ thống chưa có thẻ thành viên nào.")
            else:
                for idx, card in enumerate(cards_database, 1):
                    print(f"{idx}. Mã: {card.card_id} | Tên: {card.name:<18} | Điểm: {card.points:<4} | Hạng: {card.tier}")
        
        elif choice == "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            if not MemberCard.is_valid_card_id(card_id):
                print("Đăng ký thất bại! Mã thẻ sai định dạng (Ví dụ đúng: RC01, RC99).")
                continue
                
            is_duplicated = any(card.card_id == card_id for card in cards_database)
            if is_duplicated:
                print("\nMã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
                continue
                
            name_input = input("Nhập tên khách hàng: ").strip()
            formatted_name = name_input.title()
            
            new_card = MemberCard(card_id, formatted_name)
            cards_database.append(new_card)
            
            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        elif choice == "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not target_card:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
                if bill_amount <= 0:
                    print("Số tiền hóa đơn phải lớn hơn 0!")
                    continue
            except ValueError:
                print("Số tiền hóa đơn phải là một số nguyên hợp lệ!")
                continue
            
            old_tier = target_card.tier
            points_earned = target_card.earn_points(bill_amount)
            
            print(f"\nKhách hàng: {target_card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {points_earned}")
            print(f"Tổng điểm hiện tại: {target_card.points}")
            
            if old_tier == "Standard" and target_card.tier == "VIP":
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            print(f"Hạng thẻ hiện tại: {target_card.tier}")

        elif choice == "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            
            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not target_card:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
            except ValueError:
                print("Số điểm sử dụng phải là số nguyên!")
                continue
                
            success, discount = target_card.redeem_points(points_to_use)
            if success:
                print(f"\nĐã trừ {points_to_use} điểm.")
                print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
                print(f"Số điểm còn lại: {target_card.points}")
                print(f"Hạng thẻ hiện tại: {target_card.tier}")
            else:
                print("\nKhông thể đổi điểm!")
                print("Số điểm muốn sử dụng không hợp lệ hoặc vượt quá số điểm hiện có.")
                print(f"Điểm hiện tại của khách: {target_card.points}")
                print(f"Số điểm sau giao dịch: {target_card.points}")

        elif choice == "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                if MemberCard.update_point_value(new_value):
                    print("\nCập nhật tỷ giá thành công!")
                    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                else:
                    print("Cập nhật thất bại! Tỷ giá phải là số dương lớn hơn 0.")
            except ValueError:
                print("Tỷ giá nhập vào phải là số nguyên hợp lệ!")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
            
        else:
            print("Chức năng không hợp lệ! Vui lòng chọn lại số từ 1 đến 6.")

if __name__ == "__main__":
    main()