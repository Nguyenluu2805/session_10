cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True: 
    user_choice = input("""
============Shopee Cart Management System============
1. Xem chi tiết & Tính tổng tiền
2. Thêm sản phẩm mới/Cộng dồn số lượng
3. Cập nhật số lượng
4. Xoá sản phẩm
5. Thoát chương trình
=====================================================
Mời bạn chọn tính năng (1 - 5): """)    
    if user_choice == "5":
        print("Thoát chương trình...")
        break
    
    if user_choice == "1":
        print("Chạy chương trình 1")
        
    elif user_choice == "2":
        print("Chạy chương trình 2")
        
    elif user_choice == "3":
        print("Chạy chương trình 3")
        
    elif user_choice == "4":
        print("Chạy chương trình 4")
        
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")