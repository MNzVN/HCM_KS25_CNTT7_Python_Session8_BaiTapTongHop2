# Danh sách lưu mã giảm giá
coupon_list = []

# Biến lưu dữ liệu sản phẩm
shop_name = ""
product_name = ""
description = ""
category = ""
keywords = []

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        # ==========================
        # CHỨC NĂNG 1
        # ==========================
        case "1":
            shop_name = input("Nhập tên shop: ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")
            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            category = input("Nhập danh mục sản phẩm: ")
            keyword_input = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            )
            # Chuẩn hóa dữ liệu
            shop_clean = shop_name.strip()
            product_clean = product_name.strip().title()
            description_clean = description.strip()
            category_clean = category.strip().lower()
            keywords = keyword_input.split(",")

            for i in range(len(keywords)):
                keywords[i] = keywords[i].strip()

            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print("Tên shop:", shop_clean)
            print("Tên sản phẩm:", product_clean)
            print("Mô tả:", description_clean)
            print("Độ dài mô tả:", len(description_clean))
            print("Danh mục:", category_clean)
            print("Danh sách từ khóa:", keywords)
            print("Số lượng từ khóa:", len(keywords))
            print("Mô tả chữ thường:", description_clean.lower())
            print("Mô tả chữ hoa:", description_clean.upper())

        # ==========================
        # CHỨC NĂNG 2
        # ==========================
        case "2":

            shop = input("Nhập tên shop: ")

            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            original_name = shop

            shop = shop.strip().lower()

            shop = "-".join(shop.split())

            if not shop.startswith("shop-"):
                shop = "shop-" + shop

            print("Tên shop ban đầu:", original_name)
            print("Tên shop chuẩn hóa:", shop)

        # ==========================
        # CHỨC NĂNG 3
        # ==========================
        case "3":

            coupon = input("Nhập mã giảm giá: ")

            if coupon == "":
                print("Mã giảm giá không được rỗng")

            elif " " in coupon:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(coupon) < 6 or len(coupon) > 12:
                print("Độ dài phải từ 6 đến 12 ký tự")

            elif coupon != coupon.upper():
                print("Mã giảm giá phải viết hoa")

            elif not coupon.isalnum():
                print("Chỉ được chứa chữ cái và chữ số")

            elif not coupon.startswith("SALE"):
                print("Mã phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

                coupon_list.append(coupon)

                print("Danh sách mã giảm giá:")
                print(coupon_list)

        # ==========================
        # CHỨC NĂNG 4
        # ==========================
        case "4":

            if description.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ")

            replace_keyword = input("Nhập từ khóa thay thế: ")

            count = description.count(find_keyword)

            if count == 0:
                print("Không tìm thấy từ khóa")
            else:

                new_description = description.replace(
                    find_keyword,
                    replace_keyword
                )

                print("Số lần xuất hiện:", count)

                print("Mô tả sau thay thế:")
                print(new_description)

        # ==========================
        # CHỨC NĂNG 5
        # ==========================
        case "5":
            print("Thoát chương trình")
            break

        # ==========================
        # EDGE CASE MENU
        # ==========================
        case _:
            print("Lựa chọn không hợp lệ")