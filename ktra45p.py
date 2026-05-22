"""
# bài 1
inventory_quantity = int(input("Nhập số lượng tồn kho: "))

if inventory_quantity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10 <= inventory_quantity < 50:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")
"""

"""
# bài 2
total_number = 0

while True:
    defective_items = int(input("Nhập số lượng hàng lỗi của từng quầy: "))

    if defective_items == -1:
        break

    total_number += defective_items

print("Tổng số hàng lỗi thu hồi trong ngày là:", total_number)
"""
