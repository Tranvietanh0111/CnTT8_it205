import logging

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("HighlandsLogger")

def add_to_order(drink_code: str, quantity: int, current_order: list):
    if drink_code not in DRINK_MENU:
        logger.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise ValueError("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    
    if quantity <= 0:
        logger.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise ValueError("Số lượng phải lớn hơn 0!")
        
    current_order.append({
        "code": drink_code,
        "name": DRINK_MENU[drink_code]["name"],
        "price": DRINK_MENU[drink_code]["price"],
        "quantity": quantity
    })
    
    logger.info(f"Added {quantity} of {drink_code} to order")

def calculate_total(current_order: list) -> int:
    return sum(item["price"] * item["quantity"] for item in current_order)