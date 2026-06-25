class NetflixAccount:
    """
    Lớp quản lý tài khoản Netflix áp dụng các nguyên lý OOP Core.
    """
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self) -> str:
        """
        Getter cho thuộc tính password.
        Ẩn thông tin mật khẩu thực tế bằng cách chỉ trả về chuỗi ký tự che dấu.
        """
        return "********"

    @password.setter
    def password(self, new_password: str):
        """
        Setter cho thuộc tính password.
        Kiểm tra tính hợp lệ bảo mật (độ dài >= 6), ném ra lỗi nếu không đạt yêu cầu.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self) -> str:
        """
        Getter cho thuộc tính plan (Read-only).
        Không định nghĩa setter để ngăn chặn việc tự ý sửa đổi gói cước từ bên ngoài.
        """
        return self.__plan

    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Static Method: Hàm tiện ích kiểm tra định dạng email cơ bản.
        Không phụ thuộc vào trạng thái của Class hay Instance.
        """
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """
        Class Method: Cập nhật chính sách số lượng profile tối đa cho toàn hệ thống.
        Tác động trực tiếp đến thuộc tính cấp lớp và ảnh hưởng đến mọi instance.
        """
        if new_limit < 1:
            raise ValueError("Limit must be at least 1")
        cls.max_profiles = new_limit

    def add_profile(self, profile_name: str):
        """
        Instance Method: Thêm profile mới cho riêng tài khoản hiện tại.
        Kiểm tra điều kiện giới hạn tối đa trước khi thêm.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return
        self.profiles.append(profile_name)
        print(f"Đã thêm người xem: '{profile_name}' thành công.")

    def upgrade_plan(self, new_plan: str):
        """
        Instance Method: Phương thức hợp lệ duy nhất để cập nhật gói cước tài khoản.
        Chỉ chấp nhận các giá trị nằm trong danh mục quy định.
        """
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Tài khoản đã được cập nhật sang gói: {self.__plan}")
        else:
            print("Gói cước không hợp lệ! Vui lòng chọn: Basic, Standard, hoặc Premium.")

    def display_info(self):
        """
        Instance Method: Hiển thị toàn bộ thông tin chi tiết của tài khoản hiện tại.
        """
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước hiện tại: {self.plan}")
        print(f"Danh sách Profiles: {self.profiles if self.profiles else 'Chưa có profile nào'}")


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
            email = input("Nhập Email: ").strip()
            
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                continue
                
            password = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
            
            try:
                account = NetflixAccount(email)
                account.password = password
                current_account = account
                print("Đăng ký tài khoản Netflix thành công!")
            except ValueError as e:
                print(f"Lỗi đăng ký: {e} (Mật khẩu phải từ 6 ký tự trở lên).")

        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue

            if choice == "2":
                current_account.display_info()

            elif choice == "3":
                print(f"\n--- THÊM NGƯỜI XEM (Tối đa: {NetflixAccount.max_profiles}) ---")
                profile_name = input("Nhập tên Profile mới: ").strip()
                if profile_name:
                    current_account.add_profile(profile_name)
                else:
                    print("Tên profile không được để trống.")

            elif choice == "4":
                print("\n--- NÂNG CẤP GÓI CƯỚC ---")
                print("Các gói cước hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập tên gói muốn đổi: ").strip()
                current_account.upgrade_plan(new_plan)

        elif choice == "5":
            print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN ONLY) ---")
            print(f"Giới hạn Profile hiện tại toàn cầu: {NetflixAccount.max_profiles}")
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới: "))
                NetflixAccount.update_max_profiles(new_limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành [{NetflixAccount.max_profiles}].")
            except ValueError as e:
                print(f"Cập nhật thất bại: Vui lòng nhập một số nguyên hợp lệ lớn hơn 0. ({e})")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Netflix Account Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()