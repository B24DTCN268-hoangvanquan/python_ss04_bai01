total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if total_amount >= 500000:
    discount = total_amount * 0.10
else:
    discount = 0

final_amount = total_amount - discount
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {int(discount)} VND")
print(f"Tổng tiền khách phải trả: {int(final_amount)} VND")