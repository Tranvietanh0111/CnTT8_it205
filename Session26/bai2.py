
# 1. PHÂN TÍCH LỖI (CODE REVIEW):
#    - Câu 1 (Tính Đa hình): Vòng lặp thể hiện tính Đa hình bằng cách cho phép
#      hệ thống xử lý danh sách các đối tượng khác nhau (Mage, Assassin) thông qua
#      cùng một giao diện lệnh gọi duy nhất là `.use_ultimate()`. Nhờ tư duy Duck Typing,
#      Python không quan tâm đối tượng thuộc kiểu dữ liệu cụ thể nào, chỉ cần đối tượng
#      đó có định nghĩa và phản hồi lại phương thức `use_ultimate()` là được.

#    - Câu 2 (Báo lỗi muộn): Với code cũ, lỗi `NotImplementedError` chỉ văng ra tại 
#      thời điểm runtime khi vòng lặp cố kích hoạt chiêu cuối giữa trận đấu. Việc báo 
#      lỗi muộn này là một thảm họa vì nó phá hỏng trải nghiệm người chơi (gây crash 
#      văng game khi họ đang bỏ thời gian trải nghiệm ván đấu) và làm lãng phí tài nguyên
#      xử lý của server cho một trận đấu không thể hoàn thành.

#    - Câu 3 (Thời điểm báo lỗi khi dùng abc): Nếu Assassin không ghi đè `use_ultimate`,
#      lỗi `TypeError` sẽ văng ra ngay lập tức tại thời điểm KHỞI TẠO ĐỐI TƯỢNG 
#      (dòng `Assassin()`), tức là ngay từ giai đoạn LOADING trận đấu chứ không cần 
#      chờ đến lúc giao tranh.

#    - Câu 4 (Nguyên lý Fail Fast): Thể hiện ở việc ngăn chặn việc tạo ra các đối tượng 
#      "lỗi/không hoàn thiện" ngay từ đầu. Hệ thống chặn đứng lỗi ngay từ bước thiết lập 
#      hoặc compile/loading, giúp lập trình viên phát hiện sai sót sớm trong môi trường 
#      phát triển thay vì để lỗi lọt ra môi trường product ảnh hưởng tới game thủ.

# 2. KẾT QUẢ KIỂM THỬ KỲ VỌNG:
#    --- LOADING TRẬN ĐẤU ---
#    Tải trận đấu thành công! Các tướng đã sẵn sàng…
#    --- GIAO TRANH TỔNG BẮT ĐẦU ---
#  Pháp Sư tung chiêu: MƯA SAO BĂNG!
#    Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!


from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

if __name__ == "__main__":
    print("--- LOADING TRẬN ĐẤU ---")
    
    team_heroes = [Mage(), Assassin()] 
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng…")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
    for hero in team_heroes:
        hero.use_ultimate()