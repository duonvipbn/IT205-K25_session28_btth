class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.__id = id
        self.__name = name
        self.__price = price
        self.__quantity_sold = quantity_sold
        self.__discount = discount
        self.__total_revenue = 0.0
        self.__revenue_type = "Chưa phân loại"
        
        # Tự động tính toán doanh thu và phân loại khi tạo mới
        self.calculate_revenue()
        self.classify_revenue()

    # Getter & Setter để truy cập thuộc tính (Encapsulation)
    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        self.__price = value

    @property
    def quantity_sold(self):
        return self.__quantity_sold
    
    @quantity_sold.setter
    def quantity_sold(self, value):
        self.__quantity_sold = value

    @property
    def discount(self):
        return self.__discount
    
    @discount.setter
    def discount(self, value):
        self.__discount = value

    @property
    def total_revenue(self):
        return self.__total_revenue

    @property
    def revenue_type(self):
        return self.__revenue_type

    # Phương thức bắt buộc
    def calculate_revenue(self):
        revenue = (self.__price * self.__quantity_sold) - self.__discount
        self.__total_revenue = max(0.0, revenue) # Nếu nhỏ hơn 0 thì tính là 0

    def classify_revenue(self):
        if self.__total_revenue < 5000000:
            self.__revenue_type = "Thấp"
        elif self.__total_revenue < 20000000:
            self.__revenue_type = "Trung bình"
        elif self.__total_revenue < 50000000:
            self.__revenue_type = "Khá"
        else:
            self.__revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []
        self.load_mock_data() # Nạp sẵn dữ liệu test của đề bài

    def load_mock_data(self):
        """Nạp dữ liệu mẫu từ đề bài"""
        mock_data = [
            ("SP001", "Laptop Dell", 15000000, 3, 2000000),
            ("SP002", "Chuột Logitech", 350000, 20, 500000),
            ("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
            ("SP004", "Màn hình Samsung", 4500000, 5, 0),
            ("SP005", "Tai nghe Sony", 2500000, 1, 0)
        ]
        for item in mock_data:
            p = Product(item[0], item[1], item[2], item[3], item[4])
            self.products.append(p)

    def is_id_exists(self, id):
        return any(p.id.lower() == id.lower() for p in self.products)

    def add_product(self):
        print("\n--- THÊM SẢN PHẨM MỚI ---")
        while True:
            id = input("Nhập mã sản phẩm: ").strip()
            if not id:
                print("Lỗi: Mã sản phẩm không được rỗng!")
                continue
            if self.is_id_exists(id):
                print("Lỗi: Mã sản phẩm đã tồn tại! Vui lòng nhập mã khác.")
                continue
            break

        while True:
            name = input("Nhập tên sản phẩm: ").strip()
            if not name:
                print("Lỗi: Tên sản phẩm không được rỗng!")
                continue
            break

        price = get_valid_number("Nhập giá bán: ", float, min_val=0)
        quantity_sold = get_valid_number("Nhập số lượng đã bán: ", int, min_val=0, max_val=10000)
        discount = get_valid_number("Nhập giảm giá: ", float, min_val=0)

        new_product = Product(id, name, price, quantity_sold, discount)
        self.products.append(new_product)
        print("Thêm sản phẩm thành công.")

    def show_all(self):
        if not self.products:
            print("\nDanh sách sản phẩm đang rỗng!")
            return

        print("\n" + "="*105)
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'SL bán':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<15} | {'Loại DT':<10}")
        print("="*105)
        for p in self.products:
            print(f"{p.id:<10} | {p.name:<25} | {p.price:<12,.0f} | {p.quantity_sold:<8} | {p.discount:<12,.0f} | {p.total_revenue:<15,.0f} | {p.revenue_type:<10}")
        print("="*105)
        
        # Tự động gọi thống kê khi hiển thị danh sách
        self.statistics()

    def update_product(self):
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        id_find = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        
        product_to_update = None
        for p in self.products:
            if p.id.lower() == id_find.lower():
                product_to_update = p
                break
        
        if not product_to_update:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        print(f"Đang cập nhật sản phẩm: {product_to_update.name}")
        price = get_valid_number("Nhập giá bán mới: ", float, min_val=0)
        quantity_sold = get_valid_number("Nhập số lượng bán mới: ", int, min_val=0, max_val=10000)
        discount = get_valid_number("Nhập giảm giá mới: ", float, min_val=0)

        # Cập nhật thuộc tính
        product_to_update.price = price
        product_to_update.quantity_sold = quantity_sold
        product_to_update.discount = discount
        
        # Tính toán lại
        product_to_update.calculate_revenue()
        product_to_update.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        print("\n--- XÓA SẢN PHẨM ---")
        id_find = input("Nhập mã sản phẩm cần xóa: ").strip()
        
        product_to_delete = None
        for p in self.products:
            if p.id.lower() == id_find.lower():
                product_to_delete = p
                break
                
        if not product_to_delete:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        confirm = input(f"Bạn có chắc muốn xóa sản phẩm '{product_to_delete.name}' không? (Y/N): ").strip().lower()
        if confirm == 'y':
            self.products.remove(product_to_delete)
            print("Xóa sản phẩm thành công!")
        elif confirm == 'n':
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        
        results = [p for p in self.products if keyword in p.name.lower()]
        
        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        print("\nKết quả tìm kiếm phù hợp:")
        print("="*105)
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'SL bán':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<15} | {'Loại DT':<10}")
        print("="*105)
        for p in results:
            print(f"{p.id:<10} | {p.name:<25} | {p.price:<12,.0f} | {p.quantity_sold:<8} | {p.discount:<12,.0f} | {p.total_revenue:<15,.0f} | {p.revenue_type:<10}")
        print("="*105)

    def statistics(self):
        """Thống kê số lượng sản phẩm theo từng nhóm doanh thu"""
        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for p in self.products:
            if p.revenue_type in stats:
                stats[p.revenue_type] += 1
        
        print("\n--- THỐNG KÊ NHÓM DOANH THU ---")
        for k, v in stats.items():
            print(f"Loại doanh thu '{k}': {v} sản phẩm")
        print("-" * 35)


# --- CÁC HÀM BỔ TRỢ HỆ THỐNG (CLEAN CODE) ---
def get_valid_number(prompt, num_type, min_val=None, max_val=None):
    """Hàm dùng riêng để nhập và validate số hợp lệ tránh crash chương trình"""
    while True:
        try:
            val = num_type(input(prompt))
            if min_val is not None and val < min_val:
                print(f"Lỗi: Giá trị phải lớn hơn hoặc bằng {min_val}!")
                continue
            if max_val is not None and val > max_val:
                print(f"Lỗi: Giá trị không được vượt quá {max_val}!")
                continue
            return val
        except ValueError:
            print(f"Lỗi: Định dạng không hợp lệ! Vui lòng nhập kiểu số ({num_type.__name__}).")

def menuDisplay():
    print('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thoát
=====================================
''')

def main():
    manager = ProductManager()
    while True:
        menuDisplay()
        pChoice = input("Nhập lựa chọn của bạn: ").strip()
        match pChoice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_product()
            case '3':
                manager.update_product()
            case '4':
                manager.delete_product()
            case '5':
                manager.search_product()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Nhập sai mời nhập lại!")


if __name__ == "__main__":
    main()