"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            for index, template in enumerate(templates, start=1):
                print(f"{index}. {template}")
        elif choice == "2":
            try:
                add_template(templates, input("Mẫu in: "))
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã thêm mẫu {len(templates)}.")
        elif choice == "3":
            print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
            check_mode = input("Chọn cách kiểm tra: ").strip()
            if check_mode not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            template = input("Mẫu in: ")
            error = check_template(template)
            if check_mode == "1":
                print("Hợp lệ" if error is None else "Không hợp lệ")
            elif error is None:
                print("Hợp lệ")
            else:
                print(error)
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
