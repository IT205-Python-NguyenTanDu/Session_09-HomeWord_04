order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GR003 - CANCELLED"
]

while True:
    width = 65
    print("+" + "=" * width + "+")
    print(f"|{'===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====':^{width}}|")
    print("|" + "=" * width + "|")

    menu = [
        "1. Hiển thị danh sách đơn hàng",
        "2. Cập nhật danh sách đơn hàng",
        "3. Thống kê đơn hàng theo trạng thái",
        "4. Thoát chương trình"
    ]

    for i in menu:
        print(f"| {i:<{width - 2}} |")

    print("+" + "=" * width + "+")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống")
            for numerical, order in enumerate(order_list, start=1):
                print(f"{numerical}. {order}")

        case "2":
            sub_choice = ""
            while sub_choice != "4":
                width = 50

                print("+" + "=" * width + "+")
                print(f"|{'CẬP NHẬT DANH SÁCH ĐƠN HÀNG':^{width}}|")
                print("|" + "=" * width + "|")

                menu = [
                    "1. Thêm đơn hàng mới",
                    "2. Sửa đơn hàng theo vị trí",
                    "3. Xóa đơn hàng theo vị trí",
                    "4. Quay lại menu chính"
                ]

                for item in menu:
                    print(f"| {item:<{width - 2}} |")

                print("+" + "=" * width + "+")

                sub_choice = input("Nhập lựa chọn của bạn: ")

                match sub_choice:
                    case "1":
                        print("Thêm đơn hàng mới:")
                        while True:
                            order_id = input("Nhập mã đơn hàng: ").strip().upper()
                            status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                            if order_id == "":
                                print("Không được để trống mã đơn hàng!")
                                continue

                            if status == "":
                                print("Không được để trống trạng thái!")
                                continue

                            break

                        new_order = f"{order_id} - {status}"
                        order_list.append(new_order)
                        print(f"Đã thêm thành công đơn hàng {new_order}")

                    case "2":
                        print("Sửa đơn hàng theo vị trí:")
                        while True:
                            location = input("Nhập vị trí cần sửa: ")
                            if not location.isdigit():
                                print("Vui lòng nhập số!")
                                continue
                            location = int(location)
                            if not (1 <= location <= len(order_list)):
                                print(
                                    f"Không có vị trí cần sửa bên trong mảng, vui lòng nhập số nhỏ hơn {len(order_list)}")
                                continue
                            break

                        while True:
                            order_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                            status = input("Nhập trạng thái đơn hàng mới: ").strip().upper()

                            if order_id == "":
                                print("Không được để trống mã đơn hàng!")
                                continue

                            if status == "":
                                print("Không được để trống trạng thái!")
                                continue
                            break
                        new_order = f"{order_id} - {status}"
                        order_list[int(location) - 1] = new_order
                        print("Sửa đơn hàng thành công!")

                    case "3":
                        print("Xóa đơn hàng theo vị trí:")
                        while True:
                            location = input("Nhập vị trí cần xóa: ")
                            if not location.isdigit():
                                print("Vui lòng nhập số!")
                                continue
                            location = int(location)
                            if not (1 <= location <= len(order_list)):
                                print(
                                    f"Không có vị trí cần sửa bên trong mảng, vui lòng nhập số nhỏ hơn {len(order_list)}")
                                continue
                            break
                        deleted = order_list.pop(int(location)-1)
                        print(f"Xóa thành công đơn hàng: {deleted}")

                    case "4":
                        print("Trở về màn hình chính!")
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")

        case "3":
            pending = 0
            delivering = 0
            cancelled = 0
            completed = 0
            for i in order_list:
                order_id,status = i.split(" - ")
                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                else:
                    cancelled += 1
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending}")
            print(f"DELIVERING: {delivering}")
            print(f"COMPLETED: {completed}")
            print(f"CANCELLED: {cancelled}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        case "4":
            print("Kết thúc và thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại (1-4)!")