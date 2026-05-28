order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

while True:
    print("""
        ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Cập nhật danh sách đơn hàng
        3. Thống kê đơn hàng theo trạng thái
        4. Thoát chương trình
        =================================================
    """)
    main_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match main_choice:
        case 1:
            print("\n--- Danh sách đơn hàng hiện tại ---")
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")
        case 2:
            while True:
                print("""
                ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
                1. Thêm đơn hàng mới
                2. Sửa đơn hàng theo vị trí
                3. Xóa đơn hàng theo vị trí
                4. Quay lại menu chính
                ---------------------------------------
            """)
                sub_choice = input("Nhập lựa chọn cập nhật (1-4): ").strip()
                
                match sub_choice:
                    case 1:
                        order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                        status = input("Nhập trạng thái (PENDING/DELIVERING/COMPLETED/CANCELLED): ").strip().upper()
                        if order_code == "" or status == "":
                            print("Không được để trống mã đơn hàng hoặc trạng thái!")
                        else:
                            new_order = f"{order_code} - {status}"
                            order_list.append(new_order)
                            print(f"-> Đã thêm thành công: {new_order}")
                    case 2:
                        pos_input = input("Nhập vị trí đơn hàng cần sửa: ").strip()
                        if not pos_input.isdigit():
                            print("Vị trí không hợp lệ! Vui lòng nhập số nguyên.")
                            continue
                        position = int(pos_input)
                        index = position - 1
                        if 0 <= index < len(order_list):
                            order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                            status = input("Nhập trạng thái mới: ").strip().upper()
                            if order_code == "" or status == "":
                                print("Dữ liệu mới không hợp lệ!")
                            else:
                                order_list[index] = f"{order_code} - {status}"
                                print(f"-> Đã cập nhật vị trí {position} thành: {order_list[index]}")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")
                    case 3:
                        pos_input = input("Nhập vị trí đơn hàng cần xóa: ").strip()
                        if not pos_input.isdigit():
                            print("Vị trí không hợp lệ! Vui lòng nhập số nguyên.")
                            continue
                        position = int(pos_input)
                        index = position - 1
                        if 0 <= index < len(order_list):
                            removed_order = order_list.pop(index)
                            print(f"-> Đã xóa thành công đơn hàng: {removed_order}")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")
                    case 4:
                        break
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")   
        case 3:
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0
            for order in order_list:
                if " - " in order:
                    status = order.split(" - ")[1]
                    match status:
                        case "PENDING":
                            pending_count += 1
                        case "DELIVERING":
                            delivering_count += 1
                        case "COMPLETED":
                            completed_count += 1
                        case "CANCELLED":
                            cancelled_count += 1
            print(f"PENDING: {pending_count}")
            print(f"DELIVERING: {delivering_count}")
            print(f"COMPLETED: {completed_count}")
            print(f"CANCELLED: {cancelled_count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")