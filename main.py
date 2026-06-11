cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000],
         ["P003", "Dien thoai iPhone 17 Super Promax", 2, 150000],
]

header = f"|{'STT':<3} | " + f"{'Mã sản phẩm':<15} | " + f"{'Tên sản phẩm':<35} | " + f"{'Số lượng':<8} | " + f"{'Đơn giá':<12} | " + f"{'Thành tiền':<12}|"
print(header)
print("-"*len(header))

# format_price = '{:,}'.format(25000000)
# format_price_1 = '25,000,000'
# format_price_2 = f'{25000000:,}'
# format_price_3 = '{:,}'.format(25000000)

# print(format_price_1, end=" - ")
# print(format_price_2)
# print(format_price_3)

# In ra 1 thằng đầu tiên
# print(f"|{'1':<3} | ", end='')
# print(f"{'Dien thoai iPhone 15':<22} | ", end='')
# print(f"{1:<8} | ", end='')
# print(f"{25000000:<12,} | ", end='')
# print(f"{25000000 * 1:<12,}|")

for serial_number, item in enumerate(cart_items, start=1):
    print(f"|{serial_number:<3} | ", end='')
    print(f"{item[0]:<15} | ", end='')
    print(f"{item[1]:<35} | ", end='')
    print(f"{item[2]:<8} | ", end='')
    print(f"{item[3]:<12,} | ", end='')
    print(f"{item[2] * item[3]:<12,}|")

# numbers = [1, 2, 3]

# matrix2D = [
#     [1, 2, 3],  # Bịch cục tẩy
#     [3, 4, 5]   # Bịch viết (3 - Xanh, 4 - Đen, 5 - Đỏ)
# ]

# matrix2D[1][1]

# print(matrix2D[1][1])

numbers = [1, 6, 4, 7, 9]

print(numbers.sort(reverse=True))