import tabulate


class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = float(price)
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available

    def menu_status(self):
        if self.is_available:
            return "Đang bán"
        return "Ngừng bán"


def display_menu(menu):
    print("---Danh Sách Đồ Uống---")
    drinks = list()
    for drink in menu:
        drinks.append(
            [drink.code, drink.name, drink.price, drink.menu_status()])
    print(tabulate.tabulate(drinks, headers=[
        "Mã món", "Tên món", "Giá bán", "Trạng thái"], tablefmt="outline"))


def check_exits(menu, drink_id):
    for drink in menu:
        if drink.code == drink_id:
            return drink
    return False


def add_drink(menu):
    input_id = input("Nhập mã món: ").upper()
    found = check_exits(menu, input_id)

    if found:
        print("Mã đồ uống này đã tồn tại! ")
        return
    else:
        input_name_drink = input('Nhập tên món: ').strip()
        if not input_name_drink:
            print("Tên món không được để trống!")
            return

        input_price_drink = input('Nhập giá món: ').strip()
        if not input_price_drink:
            print("Giá món không được để trống!")
            return

        try:
            price = float(input_price_drink)
            if price < 0 or '-' in input_price_drink:
                print("Giá sản phảm không được là số âm!")
                return
        except ValueError:
            print("Giá bán phải là 1 số!")
            return

        menu.append(Drink(input_id, input_name_drink, price))
        print(f"Thành công: Đã thêm món {input_name_drink} vào thực đơn!")


def create_drink(menu):
    input_id = input("Nhập mã món: ").upper()
    drink = check_exits(menu, input_id)
    if drink:
        drink.toggle_available()
        print(f"Đã cập nhật trạng thái món {input_id}")
        print(f"Trạng thái hiện tại: {drink.menu_status()}")
    else:
        print("Không tìm thấy món có mã này!")


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def main():
    while True:
        choice = input("""
                === HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

                        1. Xem danh sách đồ uống
                        2. Thêm đồ uống mới
                        3. Cập nhật trạng thái kinh doanh
                        4. Thoát chương trình

                ==============================================
                        Chọn chức năng (1-4): """)

        match choice:
            case '1':
                display_menu(menu)
            case '2':
                add_drink(menu)
            case '3':
                create_drink(menu)
                print
            case '4':
                print("Thoát chương trình!")
                break


main()
