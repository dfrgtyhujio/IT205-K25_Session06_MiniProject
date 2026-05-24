qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    
    choice = input("Mời bạn chọn chức năng (0-4): ")

    if choice == "0":
        print("Đã thoát hệ thống thành công. Tạm biệt!")
        break

    elif choice == "1":
        print("\n--- BÁO CÁO TỒN KHO ---")

        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print()
        
        print(f"Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print()
        
        print(f"Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == "2":
        print("\n--- NHẬP KHO ---")
        print("1 - Laptop, 2 - Phone, 3 - Tablet")
        loai_hang = input("Chọn mặt hàng muốn nhập: ")

        if loai_hang == "1" or loai_hang == "2" or loai_hang == "3":
            while True:
                so_luong = int(input("Nhập số lượng cần thêm: "))
                if so_luong >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if loai_hang == "1":
                qty_laptop += so_luong
            elif loai_hang == "2":
                qty_phone += so_luong
            elif loai_hang == "3":
                qty_tablet += so_luong
                
            print("Nhập kho thành công!")
        else:
            print("Mặt hàng không hợp lệ!")



    elif choice == "3":
        print("\n--- XUẤT KHO ---")
        print("1 - Laptop, 2 - Phone, 3 - Tablet")
        loai_hang = input("Chọn mặt hàng muốn xuất: ")
        
        if loai_hang == "1" or loai_hang == "2" or loai_hang == "3":
            while True:
                so_luong = int(input("Nhập số lượng cần xuất: "))
                if so_luong >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if loai_hang == "1":
                if so_luong > qty_laptop:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_laptop -= so_luong
                    print("Xuất kho thành công!")
            elif loai_hang == "2":
                if so_luong > qty_phone:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_phone -= so_luong
                    print("Xuất kho thành công!")
            elif loai_hang == "3":
                if so_luong > qty_tablet:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    qty_tablet -= so_luong
                    print("Xuất kho thành công!")
        else:
            print("Mặt hàng không hợp lệ. Hủy giao dịch!")

    elif choice == "4":
        print("\n--- KIỂM TRA HÀNG TỒN KHO THẤP ---")
        
        if qty_laptop >= 10 and qty_phone >= 10 and qty_tablet >= 10:
            print("Tất cả mặt hàng đều có lượng tồn kho an toàn (>= 10).")
            
        else:
            if qty_laptop < 10:
                print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm).")
                
            if qty_phone < 10:
                print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {qty_phone} sản phẩm).")
                
            if qty_tablet < 10:
                print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm).")

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 0 đến 4!")
