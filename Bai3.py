"""
- Dữ liệu ban đầu: Một danh sách (list) chứa các từ điển (dict). 
Mỗi từ điển đại diện cho một sản phẩm với các key: product_id (str), product_name (str), price (int), quantity (int).
- Lựa chọn menu:
    + Input: Chuỗi nhập từ bàn phím (người dùng chọn từ 1 đến 5).
    + Output: Kích hoạt chức năng tương ứng hoặc báo lỗi nếu nhập sai.
- Chức năng 1:
    + Input: Danh sách sản phẩm hiện tại.
    + Output: Danh sách sản phẩm theo đúng định dạng hoặc thông báo trống.
- Chức năng 2:
    + Input: Mã SP (str), Tên SP (str), Giá (str/int), Số lượng (str/int).
    + Output: Thông báo thêm thành công hoặc báo lỗi nếu trùng mã hay sai định dạng số.
- Chức năng 3 & 4:
    + Input: Mã SP cần xử lý (str). Nếu cập nhật thì thêm Tên, Giá, Số lượng mới.
    + Output: Thông báo cập nhật/xóa sản phẩm thành công hoặc báo lỗi nếu không tìm thấy mã SP 
"""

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
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                product = product_list[i]
                print(f"{i + 1}. Mã SP: {product["product_id"]} | Tên: {product["product_name"]} | Giá: {product["price"]} | Số lượng: {product["quantity"]}")
    elif choice == "2":
        raw_id = input("Nhập mã sản phẩm: ")
        product_id = raw_id.strip().upper()

        is_duplicate = False
        for product in product_list:
            if product["product_id"] == product_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sản phẩm bị trùng.")
            continue

        product_name = input("Nhập tên sản phẩm: ")
        price_input = input("Nhập giá sản phẩm: ")
        quantity_input = input("Nhập số lượng sản phẩm: ")

        if not price_input.isdigit() or not quantity_input.isdigit():
            print("Giá/Số lượng không hợp lệ (phải là số nguyên).")
            continue

        price = int(price_input)
        quantity = int(quantity_input)

        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ (phải lớn hơn 0).")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": price,
            "quantity": quantity
        }
        product_list.append(new_product)
        print("Thêm sản phẩm thành công.")
    elif choice == "3":
        raw_id = input("Nhập mã sản phẩm cần cập nhật: ")
        product_id = raw_id.strip().upper()

        found = None
        for product in product_list:
            if product["product_id"] == product_id:
                found = product
                break

        if found is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            new_product_name = input("Nhập tên sản phẩm mới: ")
            new_price_input = input("Nhập giá sản phẩm mới: ")
            new_quantity_input = input("Nhập số lượng sản phẩm mới: ")

            if not new_price_input.isdigit() or not new_quantity_input.isdigit():
                print("Giá/Số lượng không hợp lệ (phải là số nguyên).")
                continue

            new_price = int(new_price_input)
            new_quantity = int(new_quantity_input)

            if new_price <= 0 or new_quantity <= 0:
                print("Giá/Số lượng không hợp lệ (phải lớn hơn 0).")
                continue

            found["product_name"] = new_product_name
            found["price"] = new_price
            found["quantity"] = new_quantity
            print("Cập nhật sản phẩm thành công.")
    elif choice == "4":
        raw_id = input("Nhập mã sản phẩm cần xóa: ")
        product_id = raw_id.strip().upper()

        found_index = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == product_id:
                found_index = i
                break

        if found_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.pop(found_index)
            print("Xóa sản phẩm thành công.")
    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")