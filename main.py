"""Chương trình menu dòng lệnh tìm tài xế gần nhất Ahamove."""

from tai_xe_gan import make_drivers, add_driver, nearest_v1, nearest_v2, benchmark


def show_menu():
    """In menu chính."""
    print()
    print("===== AHAMOVE - TÀI XẾ GẦN NHẤT =====")
    print("1. Tìm k tài xế gần nhất")
    print("2. Thêm tài xế đang rảnh")
    print("3. Chọn giải pháp")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu, bắt đầu với giải pháp 2."""
    drivers = make_drivers()
    solution = 2

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Tạm biệt!")
            return

        if choice == "1":
            try:
                k_text = input("Số tài xế cần tìm: ")
                search = nearest_v1 if solution == 1 else nearest_v2
                nearest_drivers = search(drivers, k_text)
                formatted = ", ".join(f"{code} ({distance} m)" for code, distance in nearest_drivers)
                print(f"Giải pháp {solution}: {formatted}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                return
        elif choice == "2":
            try:
                code = input("Mã tài xế: ")
                distance_text = input("Khoảng cách (m): ")
                added_code = add_driver(drivers, code, distance_text)
                print(f"Đã thêm {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                return
        elif choice == "3":
            print("1. Giải pháp 1")
            print("2. Giải pháp 2")
            try:
                selected = input("Chọn giải pháp (1-2): ").strip()
            except EOFError:
                return
            if selected not in ("1", "2"):
                print("Lỗi: Giải pháp phải là 1 hoặc 2")
            else:
                solution = int(selected)
                print(f"Đang dùng giải pháp {solution}")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, v1_ms, v2_ms in benchmark():
                print(f"{size} | {v1_ms:.1f} | {v2_ms:.1f}")
        elif choice == "5":
            print("Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
