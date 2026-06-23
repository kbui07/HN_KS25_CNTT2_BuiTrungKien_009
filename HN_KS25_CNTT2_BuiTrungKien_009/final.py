from tabulate import tabulate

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

        self.calculate_total_bill()
        self.classify_bill()
        

    def calculate_total_bill(self):
        total = self.electric_usage * self.electric_price + self.water_usage * self.water_price + self.service_fee

        self.total_bill = total

    def classify_bill(self):
        if self.total_bill >= 3000000:
            self.bill_type = "Rất cao"
        elif self.total_bill >= 1500000:
            self.bill_type = "Cao"
        elif self.total_bill >= 500000:
            self.bill_type = "Trung bình"
        else:
            self.bill_type = "Thấp"

        
class HouseholdBillManager:
    def __init__(self):
        self.bills = [
            HouseholdBill("H001", "Kiên", "Thái Bình", 150000, 350000, 100000, 100000, 20000)
        ]
        

    def show_all(self):
        if not self.bills:
            print("Danh sách hóa đơn điện nước đang rỗng!")
            return

        data = []
        for h in self.bills:
            data.append([
                h.id,
                h.owner_name, 
                h.address,
                h.electric_usage, 
                h.electric_price, 
                h.water_usage, 
                h.water_price, 
                h.service_fee, 
                h.total_bill, 
                h.bill_type,
            ]
            )
        header = [
                "Mã hộ gia đình",
                "Tên chủ hộ",
                "Địa chỉ", 
                "Số điện", 
                "Đơn giá điện", 
                "Số nước", 
                "Đơn giá nước", 
                "Phí dịch vụ", 
                "Tổng tiền", 
                "Phân loại chi phí", 
                ]
        print(tabulate(data, headers=header,tablefmt="grid"))

    def add_bill(self):
        id_add = input("Nhập mã hộ gia đình: ").strip().upper()
        if not id_add:
            print("Mã hộ gia đình không được để trống")
            return
        
        found = True
        for h in self.bills:
            if id_add == h.id:
                found = False
        if not found:
            print("Mã hộ gia đình đã tồn tại")
            return
        
        name_add = input("Nhập tên chủ hộ: ").strip()
        if not name_add:
            print("Tên chủ hộ không được để trống")
            return
        
        address_add = input("Nhập địa chỉ: ").strip()
        if not address_add:
            print("Địa chỉ không được để trống")
            return
        
        try:
            electric_usage_add = int(input("Nhập số điện đã sử dụng: "))
            if electric_usage_add < 0:
                print("Số điện đã sử dụng phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return

        try:
            electric_price_add = int(input("Nhập đơn giá điện: "))
            if electric_price_add < 0:
                print("Đơn giá điện phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            water_usage_add = int(input("Nhập số nước đã sử dụng: "))
            if water_usage_add < 0:
                print("Số nước đã sử dụng phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            water_price_add = int(input("Nhập đơn giá nước: "))
            if water_price_add < 0:
                print("Đơn giá nước phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            fee_add = int(input("Nhập phí dịch vụ: "))
            if fee_add < 0:
                print("Phí dịch vụ phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        new_house = HouseholdBill(id_add, name_add, address_add, electric_usage_add, electric_price_add, water_usage_add, water_price_add, fee_add)
        self.bills.append(new_house)
        print("Thêm thành công")    

    def update_bill(self):
        id_update = input("Nhập mã hộ gia đình cần cập nhật: ").strip().upper()
        if not id_update:
            print("Mã hộ gia đình không được để trống")
            return
        
        found = True
        for h in self.bills:
            if id_update != h.id:
                found = False
        if not found:
            print("Không tìm thấy hóa đơn điện nước cần cập nhật!")
            return
        
    
        try:
            electric_usage_update = int(input("Nhập số điện đã sử dụng: "))
            if electric_usage_update < 0:
                print("Số điện đã sử dụng phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return

        try:
            electric_price_update = int(input("Nhập đơn giá điện: "))
            if electric_price_update < 0:
                print("Đơn giá điện phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            water_usage_update = int(input("Nhập số nước đã sử dụng: "))
            if water_usage_update < 0:
                print("Số nước đã sử dụng phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            water_price_update = int(input("Nhập đơn giá nước: "))
            if water_price_update < 0:
                print("Đơn giá nước phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        try:
            fee_update = int(input("Nhập phí dịch vụ: "))
            if fee_update < 0:
                print("Phí dịch vụ phải lớn hơn hoặc bằng 0")
                return
        except ValueError:
            print("Giá trị không hợp lệ")
            return
        
        for u in self.bills:
            u.electric_usage = electric_usage_update
            u.electric_price = electric_price_update
            u.water_usage = water_usage_update
            u.water_price = water_price_update 
            u.service_fee = fee_update
            
            u.calculate_total_bill()
            u.classify_bill

        print("Cập nhật thành công")

    def delete_bill(self):
        id_delete = input("Nhập mã hộ gia đình cần xóa: ").strip().upper()
        if not id_delete:
            print("Không tìm thấy hóa đơn điện nước cần xóa")
            return
        
        for h in self.bills:
            if id_delete != h.id:
                print("Không tìm thấy hóa đơn điện nước cần xóa")
            else:
                comfirm = input("Bạn có chắc muốn xóa hóa đơn điện nước này không? (Y/N): ").lower().strip()
                if comfirm == "y":
                    self.bills.remove(h)
                    print("Xóa thành công")
                elif comfirm == "n":
                    print("Hủy thao tác")
                    break
                else:
                    print("Lựa chọn không hợp lệ")

    def search_bill(self):
        print("1. Tìm theo tên")
        print("2. Tìm theo địa chỉ")
        try:
            option = int(input("NHập lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập 1-2")

        match option:
            case 1:
                name_search = input("Nhập địa chỉ hộ cần tìm: ").strip()
                list = []
                for i in self.bills:
                    if name_search in i.owner_name:
                        list.append(i)
                if not list:
                    print("không tìm thấy chủ hộ phù hợp!")
                    return
                data = []
                for h in list:
                    data.append([
                    h.id,
                    h.owner_name, 
                    h.address,
                    h.electric_usage, 
                    h.electric_price, 
                    h.water_usage, 
                    h.water_price, 
                    h.service_fee, 
                    h.total_bill, 
                    h.bill_type,
                ]
                )
                header = [
                        "Mã hộ gia đình",
                        "Tên chủ hộ",
                        "Địa chỉ", 
                        "Số điện", 
                        "Đơn giá điện", 
                        "Số nước", 
                        "Đơn giá nước", 
                        "Phí dịch vụ", 
                        "Tổng tiền", 
                        "Phân loại chi phí", 
                        ]
                print(tabulate(data, headers=header,tablefmt="grid"))
                    
            case 2:
                address_search = input("Nhập tên chủ hộ cần tìm: ").strip()
                list = []
                for i in self.bills:
                    if address_search in i.address:
                        list.append(i)
                if not list:
                    print("không tìm thấy hộ phù hợp!")
                    return
                data = []
                for h in list:
                    data.append([
                    h.id,
                    h.owner_name, 
                    h.address,
                    h.electric_usage, 
                    h.electric_price, 
                    h.water_usage, 
                    h.water_price, 
                    h.service_fee, 
                    h.total_bill, 
                    h.bill_type,
                ]
                )
                header = [
                        "Mã hộ gia đình",
                        "Tên chủ hộ",
                        "Địa chỉ", 
                        "Số điện", 
                        "Đơn giá điện", 
                        "Số nước", 
                        "Đơn giá nước", 
                        "Phí dịch vụ", 
                        "Tổng tiền", 
                        "Phân loại chi phí", 
                        ]
                print(tabulate(data, headers=header,tablefmt="grid"))
                
                

if __name__ == "__main__":
    manager = HouseholdBillManager()
    while True:
        print("""\n================ MENU ================
1. Hiển thị danh sách hóa đơn điện nước
2. Thêm hóa đơn điện nước mới
3. Cập nhật hóa đơn điện nước
4. Xóa hóa đơn điện nước
5. Tìm kiếm hóa đơn
6. Thoát
=====================================
""")
    
        try:
            choice = int(input("NHập lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập từ 1-5")
            continue

        match choice:
            case 1:
                manager.show_all()
            case 2:
                manager.add_bill()
            case 3:
                manager.update_bill()
            case 4:
                manager.delete_bill()
            case 5:
                manager.search_bill()
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý điện nước hộ gia đình!")
                break
            case _:
                print("Lựa chọn không hợp lệ")

