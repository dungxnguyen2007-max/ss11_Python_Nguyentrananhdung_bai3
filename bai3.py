product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))

        # Hiển thị sản phẩm
        if choice == 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for i in range(len(product_list)):
                    p = product_list[i]
                    print(
                        f"{i+1}. Mã SP: {p['product_id']} | "
                        f"Tên: {p['product_name']} | "
                        f"Giá: {p['price']} | "
                        f"Số lượng: {p['quantity']}"
                    )

        # Thêm sản phẩm
        elif choice == 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()

            check = False
            for p in product_list:
                if p["product_id"] == product_id:
                    check = True
                    break

            if check:
                print("Mã sản phẩm bị trùng")
            else:
                product_name = input("Nhập tên sản phẩm: ")

                try:
                    price = int(input("Nhập giá sản phẩm: "))
                    quantity = int(input("Nhập số lượng sản phẩm: "))

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        product = {
                            "product_id": product_id,
                            "product_name": product_name,
                            "price": price,
                            "quantity": quantity
                        }

                        product_list.append(product)
                        print("Thêm sản phẩm thành công")

                except ValueError:
                    print("Giá/Số lượng không hợp lệ")

        # Cập nhật sản phẩm
        elif choice == 3:
            product_id = input(
                "Nhập mã sản phẩm cần cập nhật: "
            ).strip().upper()

            found = False

            for p in product_list:
                if p["product_id"] == product_id:
                    found = True

                    product_name = input("Tên mới: ")

                    try:
                        price = int(input("Giá mới: "))
                        quantity = int(input("Số lượng mới: "))

                        if price <= 0 or quantity <= 0:
                            print("Giá/Số lượng không hợp lệ")
                        else:
                            p["product_name"] = product_name
                            p["price"] = price
                            p["quantity"] = quantity

                            print("Cập nhật thành công")

                    except ValueError:
                        print("Giá/Số lượng không hợp lệ")

                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        # Xóa sản phẩm
        elif choice == 4:
            product_id = input(
                "Nhập mã sản phẩm cần xóa: "
            ).strip().upper()

            found = False

            for p in product_list:
                if p["product_id"] == product_id:
                    product_list.remove(p)
                    found = True
                    print("Xóa sản phẩm thành công")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        # Thoát
        elif choice == 5:
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
