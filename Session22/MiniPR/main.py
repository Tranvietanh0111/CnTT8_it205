def show_devices(devices_list):
    # Chuc nang 1 Xem danh sach thiet bi giam sat
    if len(devices_list) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
        
    print("MÃ THIẾT BỊ | VỊ TRÍ PHÂN XƯỞNG | CHỈ SỐ CŨ | CHỈ SỐ MỚI | TRẠNG THÁI")
    for dev in devices_list:
        print(dev['id'], "|", dev['location'], "|", dev['old_index'], "|", dev['new_index'], "|", dev['status'])

def update_indices(devices_list):
    # Chuc nang 2 Cap nhat chi so dien tieu thu
    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ")
    
    # Tim kiem thiet bi bang vong lap co ban
    target_device = None
    for dev in devices_list:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if target_device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
        
    # Nhap va kiem tra chi so cu
    old_index = float(input("Nhập chỉ số cũ: "))
    if old_index < 0:
        print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
        return
        
    # Nhap va kiem tra chi so moi
    new_index = float(input("Nhập chỉ số mới: "))
    if new_index < 0:
        print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
        return
        
    if new_index < old_index:
        print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
        return
        
    # Cap nhat truc tiep vao tu dien ben trong list
    target_device['old_index'] = old_index
    target_device['new_index'] = new_index
    print("[Thành công]: Cập nhật dữ liệu hoàn tất.")

def trigger_overload_alert(devices_list):
    # Chuc nang 3 Kich hoat trang thai canh bao qua tai
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ")
    
    target_device = None
    for dev in devices_list:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if target_device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
        
    if target_device['status'] == "Overload":
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return
        
    # Tinh luong dien tieu thu va kiem tra vuot nguong nam nghin
    consumption = target_device['new_index'] - target_device['old_index']
    if consumption > 5000:
        target_device['status'] = "Overload"
        print("[Thành công]: Thiết bị đã được chuyển sang trạng thái OVERLOAD.")
    else:
        print("Thiết bị an toàn.")

def calculate_energy_financials(devices_list):
    # Chuc nang 4 Tinh tong luong dien va chi phi nang luong
    if len(devices_list) == 0:
        return (0.0, 0.0, 0.0)
        
    total_kwh = 0.0
    for dev in devices_list:
        total_kwh = total_kwh + (dev['new_index'] - dev['old_index'])
        
    base_price = 3000
    total_cost_before_discount = total_kwh * base_price
    
    # Xet moc chiet khau ba phan tram bang cau lenh dieu kien
    if total_kwh >= 50000:
        discount_percentage = 3.0
    else:
        discount_percentage = 0.0
        
    discount_amount = total_cost_before_discount * (discount_percentage / 100)
    total_cost_after_discount = total_cost_before_discount - discount_amount
    
    # Tra ve ket qua dang Tuple khong print truc tiep trong ham
    return (total_kwh, discount_percentage, total_cost_after_discount)

def main():
    # Khoi tao danh sach thiet bi bang list va dict
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200.0, 'new_index': 4500.0, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300.0, 'new_index': 8500.0, 'status': 'Overload'}
    ]
    
    # Duy tri menu bang vong lap while True co ban
    while True:
        print("--- SMART ENERGY MONITOR ---")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính chi phí năng lượng")
        print("5. Thoát")
        
        choice = input("Mời chọn chức năng (1-5): ")
        
        if choice == "1":
            show_devices(devices)
        elif choice == "2":
            update_indices(devices)
        elif choice == "3":
            trigger_overload_alert(devices)
        elif choice == "4":
            # Nhan Tuple va print ket qua tai ham main
            total_kwh, discount, total_money = calculate_energy_financials(devices)
            print("Tổng lượng điện:", total_kwh, "kWh")
            print("Tỷ lệ chiết khấu:", discount, "%")
            print("Tổng chi phí:", total_money, "VND")
        elif choice == "5":
            # Chuc nang 5 Thoat chuong trinh
            print("Tạm biệt!")
            break
        else:
            print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")

main()