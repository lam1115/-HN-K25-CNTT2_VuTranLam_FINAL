from rich.console import Console
from rich.table import Table
from colorama import Fore, init

init(autoreset=True)

class HouseholdBill:
    def __init__(self, id, owner_name, address, electric_usage, electric_price, water_usage, water_price, service_fee):
        self.id = id
        self.owner_name = owner_name
        self.address = address
        self.electric_usage = electric_usage
        self.electric_price = electric_price
        self.water_usage = water_usage
        self.water_price = water_price
        self.service_fee = service_fee
        self.total_bill = 0
        self.bill_type = ""

    def calculate_total_bill(self):
        self.total_bill = self.electric_usage * self.electric_price + self.water_usage * self.water_price + self.service_fee

    def classify_bill(self):
        self.calculate_total_bill()

        if self.total_bill >= 3_000_000:
            self.bill_type = "Rất cao"
        elif self.total_bill >= 1_500_000:
            self.bill_type = "Cao"
        elif self.total_bill >= 500_000:
            self.bill_type = "Trung bình"
        else:
            self.bill_type = "Thấp"

class HouseholdBillManager:
    def __init__(self):
        self.bills = [
            HouseholdBill("H001", "Nguyen Van A", "Ha Noi", 12, 12345, 26, 54321, 4),
            HouseholdBill("H002", "Le Thi B", "Hung Yen", 16, 23456, 49, 65432, 8),
            HouseholdBill("H003", "Tran Van C", "Hai Phong", 19, 12543, 53, 34521, 6)
        ]
    

    def input_bill_id(self):
        while True:
            bill_id = input("Nhập mã hộ gia đình: ").strip().upper()
            if not bill_id:
                print(f"{Fore.RED}Mã hộ gia đình không được rỗng")
                continue

            if any(bill_id == bill.id for bill in self.bills):
                print(f"{Fore.RED}Mã hộ gia đình không được trùng")
                continue

            return bill_id


    def input_string(self, message):
        while True:
            value = input(message).strip()
            if value:
                return value
            
            
            print(f"{Fore.RED}Không để trống!")


    def input_number(self, message):
        while True:
            try:
                value = int(input(message))
                if value < 0:
                    print(f"{Fore.RED}Giá trị phải lớn hơn 0")
                    continue
                return value
            except ValueError:
                print(f"{Fore.RED}Giá trị không hợp lệ!")
                continue


    def add_bill(self):
        bill_id = self.input_bill_id()

        owner_name = self.input_string("Nhập tên chủ hộ: ")
        address = self.input_string("Nhập địa chỉ: ")

        electric_usage = self.input_number("Nhập số điện: ")
        electric_price = self.input_number("Nhập giá điện: ")

        water_usage = self.input_number("Nhập số nước: ")
        water_price = self.input_number("Nhập giá nước: ")

        service_fee = self.input_number("Nhập phí dịch vụ: ")

        new_bill = HouseholdBill(bill_id, owner_name, address, electric_price, electric_usage, water_usage, water_price, service_fee)

        self.bills.append(new_bill)

        print(f"{Fore.GREEN}Thêm hóa đơn điện nước thành công")


    def show_all(self):
        if self.bills == []:
            print(f"{Fore.YELLOW}Danh sách hóa đơn điện nước đang rỗng")
            return
        
        console = Console()
        table = Table(title="--- DANH SÁCH HÓA ĐƠN ĐIỆN NƯỚC ---")
        columns = ["Mã hộ gia đình", "Tên chủ hộ", "Địa chỉ", "Số điện", "Đơn giá điện", "Số nước", "Đơn giá nước", "Phí dịch vụ", "Tổng tiền", "Phân loại chi phí"]

        for column in columns:
            table.add_column(column)

        for bill in self.bills:
            bill.classify_bill()

            table.add_row(
                bill.id,
                bill.owner_name,
                bill.address,
                str(bill.electric_usage),
                str(bill.electric_price),
                str(bill.water_usage),
                str(bill.water_price),
                str(bill.service_fee),
                str(bill.total_bill),  
                bill.bill_type         
            )
        console.print(table)


    def update_bill(self):
        if self.bills == []:
            print(f"{Fore.YELLOW}Danh sách hóa đơn điện nước đang rỗng!")
            return
        
        update_id = input("Nhập mã hộ gia đình cần cập nhật: ").strip().upper()
        for bill in self.bills:
            if update_id == bill.id:
                new_electric_usage = self.input_number("Nhập số điện mới: ")
                new_electric_price = self.input_number("Nhập giá điện mới: ")
                new_water_usage = self.input_number("Nhập số nước mới: ")
                new_water_price = self.input_number("Nhập giá nước mới: ")
                new_service_fee = self.input_number("Nhập phí dịch vụ mới: ")

                bill.electric_usage = new_electric_usage
                bill.electric_price = new_electric_price
                bill.water_usage = new_water_usage
                bill.water_price = new_water_price
                bill.service_fee = new_service_fee

                print(f"{Fore.GREEN}Cập nhật hóa đơn điện nước thành công!")
                return
            
        print(f"{Fore.YELLOW}Không tìm thấy hóa đơn điện nước cần cập nhật!")


    def delete_bill(self):
        if self.bills == []:
            print(f"{Fore.YELLOW}Danh sách hóa đơn điện nước đang rỗng!")
            return

        delete_id = input("Nhập mã hộ gia đinh cần xóa: ").strip().upper()
        for bill in self.bills:
            if bill.id == delete_id:
                ans = input("Bạn có chắc muốn xóa hóa đơn điện nước này không? (Y/N): ").strip().upper()
                if ans == "N":
                    print(f"{Fore.GREEN}Đã hủy thao tác xóa!")

                elif ans == "Y":
                    self.bills.remove(bill)
                    print(f"{Fore.GREEN}Đã xóa hóa đơn thành công")

                else: 
                    print(f"{Fore.RED}Lựa chọn không hợp lệ!")
                
                return
            
        print(f"{Fore.YELLOW}Không tìm thấy hóa đơn điện nước cần xóa!")
                

    def search_bill(self):
        if self.bills == []:
            print(f"{Fore.YELLOW}Danh sách hóa đơn điện nước đang rỗng!")
            return
        
        flag = False
        find_name = self.input_string("Nhập từ khóa cần tìm: ").lower()
        
        console2 = Console()
        table2 = Table(title="--- DANH SÁCH HÓA ĐƠN ĐIỆN NƯỚC ĐƯỢC TÌM THEO TỪ KHÓA ---")
        columns = ["Mã hộ gia đình", "Tên chủ hộ", "Địa chỉ", "Số điện", "Đơn giá điện", "Số nước", "Đơn giá nước", "Phí dịch vụ", "Tổng tiền", "Phân loại chi phí"]

        for column in columns:
            table2.add_column(column)


        for bill in self.bills:
            if find_name and (find_name in bill.owner_name.lower() or find_name in bill.address.lower()):
                table2.add_row(
                    bill.id,
                    bill.owner_name,
                    bill.address,
                    str(bill.electric_usage),
                    str(bill.electric_price),
                    str(bill.water_usage),
                    str(bill.water_price),
                    str(bill.service_fee),
                    str(bill.total_bill),  
                    bill.bill_type         
                )
                console2.print(table2)

                flag = True
        
        if not flag:
            print(f"{Fore.YELLOW}hông tìm thấy chủ hộ phù hợp")

    def main(self):
        while True:
            choice = input("""
================ MENU ================
1. Hiển thị danh sách hóa đơn điện nước
2. Thêm hóa đơn điện nước mới
3. Cập nhật hóa đơn điện nước
4. Xóa hóa đơn điện nước
5. Tìm kiếm hóa đơn
6. Thoát
=====================================
Nhập lựa chọn của bạn:
""")
            if not choice.isdigit():
                print("Lựa chọn không hợp lệ!")
                continue

            match choice:
                case "1":
                    self.show_all()

                case "2":
                    self.add_bill()

                case "3":
                    self.update_bill()
                
                case "4":
                    self.delete_bill()

                case "5":
                    self.search_bill()

                case "6":
                    print(f"{Fore.GREEN}Cảm ơn bạn đã sử dụng hệ thống quản lý điện nước hộ gia đình!")
                    break

                case _:
                    print(f"{Fore.RED}Lựa chọn không hợp lệ!")

m = HouseholdBillManager()
m.main()