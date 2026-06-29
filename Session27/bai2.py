from abc import ABC, abstractmethod

class BaseProduct(ABC):
    warehouse_name = "Amazon Logistics"
    base_storage_fee = 5000

    def __init__(self, product_code: str, product_name: str, initial_stock: int = 0):
        if not self.validate_product_code(product_code):
            raise ValueError("Mã sản phẩm không hợp lệ! Phải bắt đầu bằng chữ và gồm đúng 10 ký tự.")
        self._product_code = product_code
        self._product_name = " ".join(product_name.strip().upper().split())
        self.__stock_quantity = initial_stock

    @property
    def stock_quantity(self) -> int:
        return self.__stock_quantity

    @stock_quantity.setter
    def _set_stock_quantity(self, value: int):
        self.__stock_quantity = value

    @property
    def product_code(self) -> str:
        return self._product_code

    @property
    def product_name(self) -> str:
        return self._product_name

    @abstractmethod
    def import_stock(self, quantity: int) -> None:
        pass

    @abstractmethod
    def export_stock(self, quantity: int) -> None:
        pass

    def __add__(self, other):
        if not isinstance(other, BaseProduct):
            return NotImplemented
        return self.stock_quantity + other.stock_quantity

    def __lt__(self, other) -> bool:
        if not isinstance(other, BaseProduct):
            return NotImplemented
        return self.stock_quantity < other.stock_quantity

    @staticmethod
    def validate_product_code(product_code: str) -> bool:
        return len(product_code) == 10 and product_code[0].isalpha() and product_code.isalnum()

    @classmethod
    def update_warehouse_name(cls, new_name: str) -> None:
        cls.warehouse_name = new_name


class ColdStorageProduct(BaseProduct):
    def __init__(self, product_code: str, product_name: str, required_temperature: float, initial_stock: int = 0):
        super().__init__(product_code, product_name, initial_stock)
        self.required_temperature = required_temperature

    def import_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Số lượng nhập kho phải lớn hơn 0.")
        self._set_stock_quantity = self.stock_quantity + quantity

    def export_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Số lượng xuất kho phải lớn hơn 0.")
        loss_quantity = quantity * 0.05
        total_deduction = quantity + loss_quantity
        if self.stock_quantity < total_deduction:
            raise ValueError(f"Không đủ hàng tồn kho (Cần: {total_deduction} bao gồm hao hụt).")
        self._set_stock_quantity = int(self.stock_quantity - total_deduction)
        print(f"Số lượng hao hụt bảo quản (5%): {loss_quantity} đơn vị")

    def apply_cooling_cost(self) -> float:
        return abs(self.required_temperature) * self.stock_quantity * 100


class HazardousProduct(BaseProduct):
    def __init__(self, product_code: str, product_name: str, max_safety_limit: int, initial_stock: int = 0):
        super().__init__(product_code, product_name, initial_stock)
        self.max_safety_limit = max_safety_limit

    def import_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Số lượng nhập kho phải lớn hơn 0.")
        if self.stock_quantity + quantity > self.max_safety_limit:
            raise ValueError(f"Giao dịch bị từ chối! Vượt quá hạn mức an toàn cho phép (Tối đa: {self.max_safety_limit}).")
        self._set_stock_quantity = self.stock_quantity + quantity

    def export_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Số lượng xuất kho phải lớn hơn 0.")
        if self.stock_quantity < quantity:
            raise ValueError("Không đủ số lượng hàng tồn kho để xuất.")
        self._set_stock_quantity = self.stock_quantity - quantity


class HybridPremiumProduct(ColdStorageProduct, HazardousProduct):
    def __init__(self, product_code: str, product_name: str, required_temperature: float, max_safety_limit: int, initial_stock: int = 0):
        ColdStorageProduct.__init__(self, product_code, product_name, required_temperature, initial_stock)
        HazardousProduct.__init__(self, product_code, product_name, max_safety_limit, initial_stock)

    def import_stock(self, quantity: int) -> None:
        if self.stock_quantity + quantity > self.max_safety_limit:
            raise ValueError(f"Giao dịch bị từ chối! Vượt quá hạn mức an toàn cho phép (Tối đa: {self.max_safety_limit}).")
        ColdStorageProduct.import_stock(self, quantity)

    def export_stock(self, quantity: int) -> None:
        ColdStorageProduct.export_stock(self, quantity)


class FedExCarrier:
    def ship_package(self, product: BaseProduct, quantity: int) -> None:
        print(f"[Hệ thống FedEx]: Đang tiếp nhận mã sản phẩm {product.product_code}...")
        product.export_stock(quantity)


class DHLCarrier:
    def ship_package(self, product: BaseProduct, quantity: int) -> None:
        print(f"[Hệ thống DHL]: Đang xử lý giao dịch cho số mã sản phẩm {product.product_code}...")
        product.export_stock(quantity)


class InvalidCarrier:
    pass


def dispatch_to_carrier(carrier_agent, product: BaseProduct, quantity: int):
    if not hasattr(carrier_agent, "ship_package"):
        raise AttributeError("Đơn vị vận chuyển không hợp lệ hoặc chưa ký kết hợp đồng kỹ thuật.")
    carrier_agent.ship_package(product, quantity)


def display_menu():
    print("\n===== AMAZON INVENTORY SIMULATOR PRO =====")
    print("1. Đăng ký mã hàng hóa mới (Chọn loại sản phẩm)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Giao dịch Nhập / Xuất kho (Đa hình)")
    print("4. Kiểm tra điều kiện bảo quản / Tính chi phí phụ trội")
    print("5. Kiểm tra tính năng gộp lô hàng & So sánh tồn kho (Overloading)")
    print("6. Điều phối vận chuyển qua Đối tác thứ ba (Duck Typing)")
    print("7. Thoát chương trình")
    print("==========================================")


def main():
    products = []
    current_product = None

    try:
        failed_prod = BaseProduct("AMZ0000000", "Test Abstract Class")
    except TypeError as e:
        print(f"[An Toàn Thành Công - Bẫy 1]: Đã chặn đứng hành vi tạo Abstract Class trực tiếp. Lỗi: {e}")

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI SẢN PHẨM KHỞI TẠO ---")
            print("1. Cold Storage Product (Hàng Đông Lạnh)")
            print("2. Hazardous Product (Hàng Nguy Hiểm)")
            print("3. Hybrid Premium Product (Hàng Lai Cao Cấp)")
            type_choice = input("Chọn loại sản phẩm (1-3): ").strip()

            prod_code = input("Nhập mã sản phẩm 10 ký tự: ").strip()
            if not BaseProduct.validate_product_code(prod_code):
                print("Mã sản phẩm không hợp lệ! Phải gồm đúng 10 ký tự.")
                continue

            name = input("Nhập tên sản phẩm: ")

            try:
                if type_choice == "1":
                    temp = float(input("Nhập nhiệt độ bảo quản yêu cầu (độ C): ").strip())
                    new_prod = ColdStorageProduct(prod_code, name, temp, initial_stock=100)
                    print(f"\nĐăng ký sản phẩm Đông Lạnh thành công!\nTên sản phẩm: {new_prod.product_name}")
                elif type_choice == "2":
                    limit = int(input("Nhập hạn mức lưu trữ tối đa an toàn: ").strip())
                    new_prod = HazardousProduct(prod_code, name, limit, initial_stock=100)
                    print(f"\nĐăng ký sản phẩm Nguy Hiểm thành công!\nTên sản phẩm: {new_prod.product_name}")
                elif type_choice == "3":
                    temp = float(input("Nhập nhiệt độ bảo quản yêu cầu (độ C): ").strip())
                    limit = int(input("Nhập hạn mức lưu trữ tối đa an toàn: ").strip())
                    new_prod = HybridPremiumProduct(prod_code, name, temp, limit, initial_stock=100)
                    print(f"\nĐăng ký sản phẩm Lai Cao Cấp thành công!\nTên sản phẩm: {new_prod.product_name}")
                else:
                    print("Lựa chọn loại sản phẩm không hợp lệ.")
                    continue

                products.append(new_prod)
                current_product = new_prod
            except ValueError as e:
                print(f"Lỗi nhập liệu hoặc khởi tạo: {e}")

        elif choice == "2":
            if not current_product:
                print("Hệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký ở Chức năng 1 trước.")
                continue

            print("\n--- THÔNG TIN SẢN PHẨM HIỆN TẠI ---")
            print(f"Loại sản phẩm: {current_product.__class__.__name__}")
            print(f"Chuỗi kho: {current_product.warehouse_name}")
            print(f"Mã sản phẩm: {current_product.product_code}")
            print(f"Tên sản phẩm: {current_product.product_name}")
            print(f"Số lượng tồn kho: {current_product.stock_quantity} đơn vị")
            if hasattr(current_product, 'required_temperature'):
                print(f"Nhiệt độ yêu cầu: {current_product.required_temperature} độ C")
            if hasattr(current_product, 'max_safety_limit'):
                print(f"Hạn mức an toàn tối đa: {current_product.max_safety_limit} đơn vị")

            print(f"\n[Kiểm tra MRO kỹ thuật]: {[cls.__name__ for cls in current_product.__class__.__mro__]}")

        elif choice == "3":
            if not current_product:
                print("Chưa có sản phẩm active. Vui lòng đăng ký sản phẩm trước.")
                continue

            print("\n--- GIAO DỊCH NHẬP / XUẤT KHO ---")
            print("1. Nhập kho")
            print("2. Xuất kho")
            tx_choice = input("Chọn giao dịch (1-2): ").strip()

            try:
                qty = int(input("Nhập số lượng giao dịch: ").strip())
                if tx_choice == "1":
                    current_product.import_stock(qty)
                    print(f"Nhập kho thành công! Số lượng tồn kho mới: {current_product.stock_quantity} đơn vị.")
                elif tx_choice == "2":
                    current_product.export_stock(qty)
                    print(f"Xuất kho thành công! Số lượng tồn kho còn lại: {current_product.stock_quantity} đơn vị.")
            except Exception as e:
                print(f"-> [An Toàn Thành Công - Bẫy 2]: Giao dịch thất bại do: {e}")

        elif choice == "4":
            if not current_product:
                print("Chưa có sản phẩm active.")
                continue

            print("\n--- TÍNH PHÍ BẢO QUẢN ĐÔNG LẠNH ---")
            if isinstance(current_product, ColdStorageProduct):
                print(f"Số lượng tồn kho hiện tại: {current_product.stock_quantity} đơn vị")
                print(f"Nhiệt độ yêu cầu: {current_product.required_temperature} độ C")
                cost = current_product.apply_cooling_cost()
                print(f"Chi phí làm lạnh phát sinh trong ngày: +{cost:,.0f} VND")
            else:
                print("Tính năng không hỗ trợ: Sản phẩm hiện tại không thuộc nhóm quản lý nhiệt độ đông lạnh.")

        elif choice == "5":
            if not current_product:
                print("Chưa có sản phẩm active.")
                continue

            if len(products) < 2:
                print("Hệ thống tự động tạo nhanh một mã sản phẩm đối ứng (B): BEEF STEAK để so sánh.")
                dummy_prod = ColdStorageProduct("AMZ9999999", "Beef Steak", -18, initial_stock=350)
                products.append(dummy_prod)

            print("\n--- ĐỒNG BỘ & SO SÁNH TỒN KHO (OPERATOR OVERLOADING) ---")
            print(f"Sản phẩm hiện tại (A): {current_product.product_name} (Tồn kho: {current_product.stock_quantity} đơn vị)")

            other_prod = [p for p in products if p.product_code != current_product.product_code][0]
            print(f"Sản phẩm đối ứng (B): {other_prod.product_name} - {other_prod.product_code} (Tồn kho: {other_prod.stock_quantity} đơn vị)")

            is_less = current_product < other_prod
            comp_result = "ÍT HƠN" if is_less else "NHIỀU HƠN HOẶC BẰNG"
            print(f"[Kết quả So sánh (__lt__)]: Tồn kho sản phẩm A {comp_result} tồn kho sản phẩm B.")

            total_sum = current_product + other_prod
            print(f"[Kết quả Tổng hợp (__add__)]: Tổng số lượng tồn kho của cả 2 mã sản phẩm là: {total_sum} đơn vị.")

            print("\n[Kiểm tra Bẫy số 3]: Thử nghiệm cộng sản phẩm với một chuỗi ký tự...")
            try:
                invalid_add = current_product + "Amazon Warehouse"
            except TypeError:
                print("-> [An Toàn Thành Công - Bẫy 3]: Đã chặn, hệ thống trả về NotImplemented và sinh TypeError hệ thống.")

        elif choice == "6":
            if not current_product:
                print("Chưa có sản phẩm active.")
                continue

            print("\n--- ĐIỀU PHỐI ĐƠN VỊ VẬN CHUYỂN NGOÀI ---")
            print("1. Vận chuyển qua đối tác FedEx")
            print("2. Vận chuyển qua đối tác DHL")
            print("3. Thử nghiệm Đối tác lỗi chưa ký kết kỹ thuật (Test Bẫy số 4)")
            carrier_choice = input("Chọn đối tác vận chuyển (1-3): ").strip()

            if carrier_choice == "1":
                carrier = FedExCarrier()
            elif carrier_choice == "2":
                carrier = DHLCarrier()
            elif carrier_choice == "3":
                carrier = InvalidCarrier()
            else:
                print("Lựa chọn không hợp lệ.")
                continue

            try:
                ship_qty = int(input("Nhập số lượng hàng hóa bàn giao: ").strip())
                dispatch_to_carrier(carrier, current_product, ship_qty)
                print("Xác thực đối tác bằng Duck Typing thành công!")
                print(f"Đơn vị vận chuyển đã tiếp nhận đơn hàng số lượng: {ship_qty} đơn vị.")
                print(f"Số lượng tồn kho cập nhật: {current_product.stock_quantity} đơn vị.")
            except AttributeError as ae:
                print(f"-> [An Toàn Thành Công - Bẫy 4]: {ae}")
            except Exception as e:
                print(f"Lỗi hệ thống điều phối: {e}")

        elif choice == "7":
            print("\nCảm ơn đã sử dụng hệ thống Amazon Inventory Simulator Pro!")
            break
        else:
            print("Chức năng không hợp lệ. Vui lòng nhập từ 1 đến 7.")


if __name__ == "__main__":
    main() 