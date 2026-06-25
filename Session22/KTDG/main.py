import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)


def get_shipping_rate(method: str, distance: int) -> float:
    logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
    if distance <= 0:
        logger.error("Khoảng cách vận chuyển không được nhỏ hơn hoặc bằng 0")
        raise ValueError("Distance must be positive")

    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000
        
    if distance >= 20:
        base_rate += 10000
        
    return float(base_rate)


def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    if weight < 0:
        raise ValueError("Trọng lượng hàng hóa không được âm")
        
    base_rate = get_shipping_rate(method, distance)
    total_cost = base_rate + (weight * 2000)
    
    logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost}")
    return total_cost


try:
    calculate_final_shipping(3.5, 25, "express")
except Exception as e:
    pass

try:
    calculate_final_shipping(2.0, -5, "standard")
except Exception as e:
    pass