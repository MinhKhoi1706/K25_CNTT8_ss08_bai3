sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        sender_name = input("Tên người gửi: ")
        sender_phone = input("SĐT người gửi: ")
        pickup_address = input("Địa chỉ lấy hàng: ")
        receiver_name = input("Tên người nhận: ")
        receiver_phone = input("SĐT người nhận: ")
        delivery_address = input("Địa chỉ giao hàng: ")
        delivery_note = input("Ghi chú giao hàng: ")

        if sender_name.strip() == "":
            print("Tên người gửi không được bỏ trống")
            continue

        if sender_phone.strip() == "":
            print("SĐT người gửi không được bỏ trống")
            continue

        if pickup_address.strip() == "":
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        if receiver_name.strip() == "":
            print("Tên người nhận không được bỏ trống")
            continue

        if receiver_phone.strip() == "":
            print("SĐT người nhận không được bỏ trống")
            continue

        if delivery_address.strip() == "":
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        if delivery_note.strip() == "":
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = " ".join(sender_name.strip().split()).title()
        receiver_name = " ".join(receiver_name.strip().split()).title()
        pickup_address = " ".join(pickup_address.strip().split())
        delivery_address = " ".join(delivery_address.strip().split())
        delivery_note = delivery_note.strip()

        print("\n===== BÁO CÁO ĐƠN HÀNG =====")
        print("Tên người gửi:", sender_name)
        print("Tên người nhận:", receiver_name)
        print("Địa chỉ lấy hàng:", pickup_address)
        print("Địa chỉ giao hàng:", delivery_address)
        print("Ghi chú:", delivery_note)
        print("Độ dài ghi chú:", len(delivery_note))
        print("Số lượng từ:", len(delivery_note.split()))
        print("Ghi chú chữ thường:", delivery_note.lower())
        print("Ghi chú chữ hoa:", delivery_note.upper())

    elif choice == 2:

        order_code = input("Nhập mã đơn hàng: ")

        print("Mã đơn hàng ban đầu:", order_code)

        order_code = order_code.strip()
        order_code = order_code.upper()
        order_code = order_code.replace(" ", "-")

        if not order_code.startswith("GRAB-"):
            order_code = "GRAB-" + order_code

        print("Mã đơn hàng chuẩn hóa:", order_code)

    elif choice == 3:

        if sender_phone.strip() == "":
            print("SĐT người gửi không hợp lệ")

        elif not sender_phone.isdigit():
            print("Số điện thoại không hợp lệ")

        elif len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")

        else:
            hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
            print("SĐT người gửi:", hidden_sender)

        if receiver_phone.strip() == "":
            print("SĐT người nhận không hợp lệ")

        elif not receiver_phone.isdigit():
            print("Số điện thoại không hợp lệ")

        elif len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")

        else:
            hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]
            print("SĐT người nhận:", hidden_receiver)

    elif choice == 4:

        if delivery_note.strip() == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        find_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")

        if find_word in delivery_note:

            count = delivery_note.count(find_word)
            new_note = delivery_note.replace(find_word, replace_word)

            print("Số lần xuất hiện của từ khóa:", count)
            print("Ghi chú sau khi thay thế:")
            print(new_note)

        else:
            print("Không tìm thấy từ khóa")

    elif choice == 5:
        print("Thoát chương trình")
        break