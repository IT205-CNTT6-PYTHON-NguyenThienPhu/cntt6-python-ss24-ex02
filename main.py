# Phần 1. Phân tích
# 1. Hậu quả: Nếu điểm tự do, người ta có thể gán chữ hoặc số âm vào. Lúc này các phép toán cộng trừ điểm để đổi quà sau này sẽ làm sập chương trình hoặc sai bét dữ liệu của quán.
# 2. Bộ lọc kiểm tra: Để kiểm tra dữ liệu trước khi gán, ta cần dùng @property để đọc và @points.setter để làm bộ lọc chặn các giá trị sai.
# 3. Dư thừa: Hàm kiểm tra voucher chỉ cần biết số tiền hóa đơn là bao nhiêu để xét. Nó không xài gì tới tên hay điểm của cái thẻ đó cả. Bắt truyền đối tượng vào làm người ta phải tạo 1 cái thẻ giả mới xài được hàm này.
# 4. Cách sửa: Dùng @staticmethod để gọi thẳng từ tên lớp. Khác biệt là phương thức tĩnh không cần nhận tham số đại diện cho lớp, nó hoạt động như một hàm bình thường được nhét vào trong lớp cho gọn gàng.

# Phần 2. code
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    def add_points(self, amount):
        self.points += amount
    @property
    def points(self):
        return self.__points
    @points.setter
    def points(self, value):
        if type(value) != int or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
        else:
            self.__points = value
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# test
card1 = MemberCard("Nguyễn Thiên Phú", 100)
print("--- Thử gán điểm sai ---")
card1.points = -50 
card1.points = "một trăm" 
print("--- Thử check hóa đơn ---")
tien_hoa_don = 250000
result = MemberCard.is_eligible_for_voucher(tien_hoa_don) 
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")