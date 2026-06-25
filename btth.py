class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price   # đóng gói
        self.is_available = True

    # Getter cho price
    @property
    def price(self):
        return self.__price

    # Setter cho price (có validate)
    @price.setter
    def price(self, value):
        if value > 0:
            self.__price = value
        else:
            print("Giá không hợp lệ!")

    # Toggle trạng thái
    def toggle_available(self):
        self.is_available = not self.is_available
        
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]
def show_menu(menu):
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print("Mã món | Tên món          | Giá bán | Trạng thái")
    print("-------------------------------------------------")

    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code} | {drink.name:15} | {drink.price} | {status}")
def add_drink(menu):
    code = input("Nhập mã món: ")
    
    for d in menu:
        if d.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món :")
    try :
        price = int(input("Nhập giá: "))
        if price <= 0 :
            print("Giá bán không họp lệ")
            return
    except:
        print("Giá bán phải là số")
        return
    new_drink = Drink(code,name,price)
    menu.append(new_drink)
    print(f"Thên thành công món {name} vào thực đơn ") 
def update_status(menu):
    code = input("Nhập mã món cần cập nhật: ")

    for d in menu:
        if d.code == code:
            d.toggle_available()
            status = "Đang bán" if d.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status}")
            return

    print("Không tìm thấy món có mã này!")
while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        show_menu(menu)

    elif choice == "2":
        add_drink(menu)

    elif choice == "3":
        update_status(menu)

    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")
