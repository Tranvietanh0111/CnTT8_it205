# Phân tích:
# 1. Thuộc tính __total_amount đã được ẩn đi bằng cơ chế Name Mangling để bảo mật.
# 2. Sử dụng @property để tạo quyền truy cập chỉ đọc (Read-only) cho total_amount.
# 3. Chuyển update_vat_rate thành @classmethod với tham số cls để đồng bộ thuế toàn hệ thống.

class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  

    @property
    def total_amount(self):
        return self.__total_amount

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.total_amount = 0
except AttributeError:
    pass

CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền gốc Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate * 100}%")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate * 100}%")