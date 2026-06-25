import logging
import sys

balance = 0

logger = logging.getLogger('MoMoLogger')
logger.setLevel(logging.INFO)
if not logger.handlers:
    file_handler = logging.FileHandler('momo_transactions.log')
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def deposit(amount: int):
    global balance
    if amount <= 0:
        logger.error(f"InvalidAmountError: Attempted to process {amount} VND.")
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")
    
    balance += amount
    logger.info(f"Deposit successful: +{amount} VND. Current Balance: {balance}")

def transfer(phone: str, amount: int):
    global balance
    if len(phone) != 10 or not phone.isdigit():
        raise ValueError("Số điện thoại không hợp lệ.")

    if amount <= 0:
        logger.error(f"InvalidAmountError: Attempted to process {amount} VND.")
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")

    if amount > balance:
        logger.error(f"InsufficientBalanceError: Attempted to transfer {amount} VND with balance {balance} VND.")
        raise RuntimeError("Giao dịch thất bại: Số dư của bạn không đủ.")

    if amount >= 10000000:
        logger.warning(f"High value transaction detected: {amount} VND to {phone}")

    balance -= amount
    logger.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {balance}")

def get_balance() -> int:
    logger.info(f"Balance checked. Current Balance: {balance}")
    return balance

if len(sys.argv) > 1 and sys.argv[1] == 'test':
    balance = 0
    deposit(50000)
    assert balance == 50000

    balance = 300000
    try:
        transfer("0987654321", 500000)
    except RuntimeError:
        pass

    try:
        deposit(-10000)
    except ValueError:
        pass
        
    sys.exit(0)

while True:
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")
    choice = input("Chọn chức năng (1-4): ").strip()

    if choice == '1':
        print("\n--- NẠP TIỀN VÀO VÍ ---")
        try:
            amount = int(input("Nhập số tiền cần nạp: "))
            deposit(amount)
            print(f"\nNạp tiền thành công: +{amount:,} VND")
            print(f"Số dư hiện tại: {get_balance():,} VND")
        except ValueError as e:
            if "lớn hơn 0" in str(e):
                print(f"\nLỗi: {e}")
            else:
                logger.error("ValueError: Invalid numeric input for deposit.")
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")

    elif choice == '2':
        print("\n--- CHUYỂN TIỀN ---")
        phone = input("Nhập số điện thoại người nhận: ").strip()
        try:
            amount = int(input("Nhập số tiền cần chuyển: "))
            transfer(phone, amount)
            print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
            print(f"Số tiền đã chuyển: {amount:,} VND")
            print(f"Số dư còn lại: {get_balance():,} VND")
        except ValueError as e:
            if "lớn hơn 0" in str(e):
                print(f"\nLỗi: {e}")
            else:
                logger.error("ValueError: Invalid numeric input for transfer.")
                print("\nLỗi: Vui lòng nhập thông tin hợp lệ.")
        except RuntimeError as e:
            print(f"\n{e}")
            print(f"Số dư hiện tại: {balance:,} VND")

    elif choice == '3':
        print("\n--- SỐ DƯ VÍ MOMO ---")
        print(f"Số dư hiện tại: {get_balance():,} VND")

    elif choice == '4':
        print("\nCảm ơn bạn đã sử dụng dịch vụ.")
        logger.info("System shutdown")
        sys.exit(0)

    else:
        print("\nLỗi: Lựa chọn không hợp lệ. Vui lòng chọn lại.")