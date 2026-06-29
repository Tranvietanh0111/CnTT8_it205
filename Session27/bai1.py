from abc import ABC, abstractmethod

# 1. CLASS DEFINITIONS & ARCHITECTURE

class BaseAccount(ABC):
    """
    Abstract Base Class định nghĩa bộ khung chuẩn cho mọi tài khoản.
    Sử dụng decorator @abstractmethod để bắt buộc các lớp con phải ghi đè hành vi.
    """
    bank_name = "Vietcombank" # Class attribute chung toàn hệ thống

    def __init__(self, account_number: str, account_holder: str, initial_balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
            
        self._account_number = account_number
        # Chuẩn hóa tên viết hoa và xóa khoảng trắng thừa bằng thuộc tính ẩn
        self._account_holder = " ".join(account_holder.strip().upper().split())
        self.__balance = initial_balance # Thuộc tính Private đóng gói số dư cực kỳ nghiêm ngặt

    @property
    def balance(self) -> float:
        """@property đóng vai trò như getter bảo vệ, không cấp setter trực tiếp từ bên ngoài."""
        return self.__balance

    @balance.setter
    def _set_balance(self, value: float):
        """Hàm helper nội bộ (protected) hỗ trợ các lớp con thay đổi số dư an toàn."""
        self.__balance = value

    @account_number(self)
    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def account_holder(self) -> str:
        return self._account_holder

    @abstractmethod
    def deposit(self, amount: float) -> None:
        """Phương thức trừu tượng nạp tiền."""
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        """Phương thức trừu tượng rút tiền."""
        pass

    # --- OPERATOR OVERLOADING ---
    def __add__(self, other):
        """Nạp chồng toán tử cộng (+). Kiểm tra kiểu dữ liệu tránh lỗi bẫy số 3."""
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other) -> bool:
        """Nạp chồng toán tử so sánh nhỏ hơn (<). Trả về True/False."""
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

    # --- STATIC & CLASS METHODS ---
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """@staticmethod kiểm tra tính hợp lệ độc lập của chuỗi số tài khoản (10 ký tự số)."""
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name: str) -> None:
        """@classmethod cho phép thay đổi dữ liệu thuộc tính lớp trên toàn hệ thống."""
        cls.bank_name = new_name


class SavingsAccount(BaseAccount):
    """Lớp tài khoản tiết kiệm có kỳ hạn, sinh lãi định kỳ và có phí phạt rút trước hạn."""
    def __init__(self, account_number: str, account_holder: str, interest_rate: float, initial_balance: float = 0.0):
        # Sử dụng super().__init__() kế thừa toàn bộ logic khởi tạo của lớp cha
        super().__init__(account_number, account_holder, initial_balance)
        self.interest_rate = interest_rate # Ví dụ: 0.05 tương đương 5%/năm

    def deposit(self, amount: float) -> None:
        """Ghi đè phương thức nạp tiền vào tài khoản tiết kiệm."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._set_balance = self.balance + amount

    def withdraw(self, amount: float) -> None:
        """Ghi đè phương thức rút tiền: Tính phí phạt 2% trên tổng số tiền rút trước kỳ hạn."""
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        penalty_fee = amount * 0.02
        total_deduction = amount + penalty_fee
        
        if self.balance < total_deduction:
            raise ValueError(f"Số dư không đủ để thực hiện giao dịch (Yêu cầu: {total_deduction:,.0f} VND bao gồm phí).")
        
        self._set_balance = self.balance - total_deduction
        print(f"Phí phạt rút trước hạn (2%): {penalty_fee:,.0f} VND")


    def apply_interest(self) -> float:
        """Tính toán và cộng trực tiếp tiền lãi vào số dư tài khoản."""
        interest_earned = self.balance * self.interest_rate
        self._set_balance = self.balance + interest_earned
        return interest_earned


class CreditAccount(BaseAccount):
    """Lớp tài khoản tín dụng, cho phép số dư âm tối đa bằng hạn mức thấu chi credit_limit."""
    def __init__(self, account_number: str, account_holder: str, credit_limit: float, initial_balance: float = 0.0):
        super().__init__(account_number, account_holder, initial_balance)
        self.credit_limit = credit_limit # Hạn mức tối đa được phép âm

    def deposit(self, amount: float) -> None:
        """Ghi đè xử lý logic trả nợ: Tăng số dư (giảm nợ âm)."""
        if amount <= 0:
            raise ValueError("Số tiền nộp cấu trúc thanh toán phải lớn hơn 0.")
        self._set_balance = self.balance + amount

    def withdraw(self, amount: float) -> None:
        """
        Bẫy 2: Kiểm tra vượt quá hạn mức tín dụng âm. 
        Cho phép rút tiền ngay cả khi số dư âm trong khoảng cho phép.
        """
        if amount <= 0:
            raise ValueError("Số tiền cần sử dụng phải lớn hơn 0.")
        if self.balance - amount < -self.credit_limit:
            raise ValueError("Giao dịch bị từ chối: Vượt quá hạn mức thấu chi cho phép!")
        self._set_balance = self.balance - amount


class DigitalPremiumMixin:
    """Mixin Class độc lập cung cấp tính năng hoàn tiền cao cấp."""
    def cashback_reward(self, amount: float) -> float:
        """Hoàn tiền 1% cho các giao dịch trực tuyến có giá trị lớn hơn 5,000,000 VND."""
        if amount > 5000000:
            return amount * 0.01
        return 0.0


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    """
    Tài khoản Đa năng kế thừa từ cả SavingsAccount và DigitalPremiumMixin.
    Tuân thủ nghiêm ngặt quy tắc MRO của Python.
    """
    def __init__(self, account_number: str, account_holder: str, interest_rate: float, initial_balance: float = 0.0):
        super().__init__(account_number, account_holder, interest_rate, initial_balance)

# 2. DUCK TYPING PAYMENT GATEWAYS

class VNPayGateway:
    def execute_pay(self, account: BaseAccount, amount: float) -> None:
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)

class ViettelMoneyGateway:
    def execute_pay(self, account: BaseAccount, amount: float) -> None:
        print(f"[Hệ thống Viettel Money]: Đang xử lý giao dịch cho số tài khoản {account.account_number}...")
        account.withdraw(amount)

class InvalidGateway:
    """Lớp cổng thanh toán lỗi dùng để test Bẫy dữ liệu số 4 (Thiếu phương thức execute_pay)."""
    pass

def process_payment(payment_gateway, account: BaseAccount, amount: float):
    """
    Hàm xử lý Duck Typing toàn cục độc lập.
    Bẫy 4: Bắt lỗi AttributeError nếu đối tượng truyền vào thiếu hàm execute_pay.
    """
    if not hasattr(payment_gateway, "execute_pay"):
        raise AttributeError("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp hệ thống api!")
    payment_gateway.execute_pay(account, amount)


# 3. CLI MENU INTERFACE SYSTEM

def display_menu():
    print("\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
    print("1. Mở tài khoản mới (Chọn loại tài khoản)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
    print("4. Tích lũy / Áp dụng lãi suất định kỳ")
    print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
    print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
    print("7. Thoát chương trình")

def main():
    accounts = []
    current_account = None

    # Biến kiểm thử Bẫy 1: Thử nghiệm khởi tạo trực tiếp Abstract Class
    try:
        print("[Hệ thống kiểm tra an toàn]: Đang test khởi tạo trực tiếp BaseAccount...")
        failed_acc = BaseAccount("0000000000", "Test Abstraction")
    except TypeError as e:
        print(f"-> [An Toàn Thành Công - Bẫy 1]: Đã chặn đứng hành vi tạo Abstract Class trực tiếp. Lỗi: {e}")

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
            print("1. Savings Account (Tài khoản Tiết kiệm)")
            print("2. Credit Account (Tài khoản Túng dụng)")
            print("3. Hybrid Account (Tài khoản Đa năng)")
            type_choice = input("Chọn loại tài khoản (1-3): ").strip()
            
            acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
            if not BaseAccount.validate_account_number(acc_num):
                print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                continue

            name = input("Nhập tên chủ tài khoản: ")

            try:
                if type_choice == "1":
                    rate = float(input("Nhập lãi suất năm (ví dụ 0.06): ").strip())
                    new_acc = SavingsAccount(acc_num, name, rate, initial_balance=10000000) # Gán mặc định 10M để test nhanh
                    print(f"\nMở tài khoản Tiết kiệm thành công!\nChủ tài khoản: {new_acc.account_holder}")
                elif type_choice == "2":
                    limit = float(input("Nhập hạn mức tín dụng (ví dụ 20000000): ").strip())
                    new_acc = CreditAccount(acc_num, name, limit, initial_balance=0)
                    print(f"\nMở tài khoản Tín dụng thành công!\nChủ tài khoản: {new_acc.account_holder}")
                elif type_choice == "3":
                    rate = float(input("Nhập lãi suất năm (ví dụ 0.06): ").strip())
                    new_acc = HybridAccount(acc_num, name, rate, initial_balance=10000000)
                    print(f"\nMở tài khoản Đa năng Hybrid thành công!\nChủ tài khoản: {new_acc.account_holder}")
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue
                
                accounts.append(new_acc)
                current_account = new_acc
            except ValueError as e:
                print(f"Lỗi nhập liệu hoặc khởi tạo: {e}")

        elif choice == "2":
            if not current_account:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            
            print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
            print(f"Loại tài khoản: {current_account.__class__.__name__}")
            print(f"Ngân hàng: {current_account.bank_name}")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Chủ tài khoản: {current_account.account_holder}")
            print(f"Số dư: {current_account.balance:,.0f} VND")
            if hasattr(current_account, 'interest_rate'):
                print(f"Lãi suất: {current_account.interest_rate * 100}% / năm")
            if hasattr(current_account, 'credit_limit'):
                print(f"Hạn mức tín dụng: {current_account.credit_limit:,.0f} VND")
            
            print(f"\n[Kiểm tra MRO kỹ thuật]: { [cls.__name__ for cls in current_account.__class__.__mro__] }")

        elif choice == "3":
            if not current_account:
                print("Chưa có tài khoản active. Vui lòng tạo tài khoản trước.")
                continue
            
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            tx_choice = input("Chọn giao dịch (1-2): ").strip()
            
            try:
                amount = float(input("Nhập số tiền giao dịch: ").strip())
                if tx_choice == "1":
                    # Xử lý ưu đãi hoàn tiền nếu có Mixin (Đa hình & Kết hợp)
                    cashback = 0.0
                    if isinstance(current_account, DigitalPremiumMixin):
                        cashback = current_account.cashback_reward(amount)
                    
                    current_account.deposit(amount)
                    
                    if cashback > 0:
                        current_account.deposit(cashback)
                        print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({cashback:,.0f} VND) vào tài khoản!")
                    
                    print(f"Nạp tiền thành công! Số dư mới: {current_account.balance:,.0f} VND")
                
                elif tx_choice == "2":
                    current_account.withdraw(amount)
                    print(f"Rút tiền thành công! Số dư còn lại: {current_account.balance:,.0f} VND")
            except Exception as e:
                print(f"-> [Bẫy Giao Dịch Đã Chặn]: Giao dịch thất bại do: {e}")

        elif choice == "4":
            if not current_account:
                print("Chưa có tài khoản active.")
                continue
            
            print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
            if isinstance(current_account, SavingsAccount):
                print(f"Số dư trước tính lãi: {current_account.balance:,.0f} VND")
                print(f"Lãi suất năm: {current_account.interest_rate * 100}%")
                interest = current_account.apply_interest()
                print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
                print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")
            else:
                print("Tính năng không hỗ trợ: Tài khoản hiện tại không có thuộc tính tích lũy tiết kiệm.")

        elif choice == "5":
            if not current_account:
                print("Chưa có tài khoản active.")
                continue
            
            if len(accounts) < 2:
                print("Hệ thống cần ít nhất 2 tài khoản để thực hiện so sánh đối ứng. Vui lòng mở thêm tài khoản ở Chức năng 1.")
                # Tạo nhanh một tài khoản ảo đối ứng để người dùng trải nghiệm kiểm thử tính năng
                print("-> Tự động tạo nhanh một tài khoản đối ứng (B): TRAN THI BINH (Số dư mặc định: 15,000,000 VND)")
                dummy_acc = SavingsAccount("0987654321", "Tran Thi Binh", 0.05, 15000000)
                accounts.append(dummy_acc)
            
            print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
            print(f"Tài khoản hiện tại (A): {current_account.account_holder} (Số dư: {current_account.balance:,.0f} VND)")
            
            # Chọn tài khoản đối ứng khác tài khoản hiện hành
            other_acc = [acc for acc in accounts if acc.account_number != current_account.account_number][0]
            print(f"Tài khoản đối ứng (B): {other_acc.account_holder} - {other_acc.account_number} (Số dư: {other_acc.balance:,.0f} VND)")
            
            # Thực thi overloading __lt__
            is_less = current_account < other_acc
            comp_result = "NHỎ HƠN" if is_less else "LỚN HƠN HOẶC BẰNG"
            print(f"[Kết quả So sánh (__lt__)]: Số dư tài khoản A {comp_result} số dư tài khoản B.")
            
            # Thực thi overloading __add__
            total_sum = current_account + other_acc
            print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_sum:,.0f} VND.")

            # Bẫy số 3: Test lỗi kiểu dữ liệu khi cố tình cộng đối tượng tài khoản với một String
            print("\n[Kiểm tra Bẫy số 3]: Thử nghiệm cộng tài khoản với chuỗi chữ 'Vietcombank'...")
            try:
                invalid_add = current_account + "Vietcombank"
            except TypeError:
                print("-> [An Toàn Thành Công - Bẫy 3]: Hệ thống đã trả về NotImplemented và Python đã ném ra TypeError chuẩn xác.")

        elif choice == "6":
            if not current_account:
                print("Chưa có tài khoản active.")
                continue
                
            print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
            print("1. Thanh toán qua VNPay")
            print("2. Thanh toán qua Viettel Money")
            print("3. Thử nghiệm Cổng lỗi chưa tích hợp (Test Bẫy số 4)")
            gw_choice = input("Chọn cổng thanh toán (1-3): ").strip()
            
            if gw_choice == "1":
                gateway = VNPayGateway()
            elif gw_choice == "2":
                gateway = ViettelMoneyGateway()
            elif gw_choice == "3":
                gateway = InvalidGateway()
            else:
                print("Lựa chọn sai danh mục.")
                continue
                
            try:
                bill_amount = float(input("Nhập số tiền hóa đơn: ").strip())
                process_payment(gateway, current_account, bill_amount)
                print("Xác thực thanh toán bằng Duck Typing thành công!")
                print(f"Tài khoản đã thanh toán hóa đơn giá trị: {bill_amount:,.0f} VND.")
                print(f"Số dư mới: {current_account.balance:,.0f} VND.")
            except AttributeError as ae:
                print(f"-> [An Toàn Thành Công - Bẫy 4]: {ae}")
            except Exception as e:
                print(f"Lỗi thanh toán hóa đơn: {e}")

        elif choice == "7":
            print("\nCảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
            break
        else:
            print("Chức năng không hợp lệ. Vui lòng nhập từ 1 đến 7.")

if __name__ == "__main__":
    main()