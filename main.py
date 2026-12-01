from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def _format_ms(value_ms):
    return f"{value_ms:.2f}" if value_ms < 1 else f"{value_ms:.1f}"


def view_menu(vouchers):
    if not vouchers:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        for index, voucher in enumerate(vouchers, start=1):
            print(f"{index}. {voucher[0]} | {voucher[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif sub_choice == "2":
        count_text = input("Nhập số voucher gần nhất (k): ").strip()
        if not (count_text.isascii() and count_text.isdigit()) or int(count_text) <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        k = int(count_text)
        recent_vouchers = vouchers[-k:][::-1]
        for index, voucher in enumerate(recent_vouchers, start=1):
            print(f"{index}. {voucher[0]} | {voucher[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp: ").strip()

    if sub_choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif sub_choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
        return

    formatted_items = [f"{code} ({count} lần)" for code, count in duplicates]
    print(f"Mã trùng: {', '.join(formatted_items)}")


def benchmark_menu():
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    prev_v1 = None
    prev_v2 = None
    for size, v1_ms, v2_ms in rows:
        v1_text = _format_ms(v1_ms)
        v2_text = _format_ms(v2_ms)
        if prev_v1 is not None and prev_v1 > 0:
            v1_text = f"{v1_text} (x{v1_ms / prev_v1:.1f})"
        if prev_v2 is not None and prev_v2 > 0:
            v2_text = f"{v2_text} (x{v2_ms / prev_v2:.1f})"
        print(f"{size} | {v1_text} | {v2_text}")
        prev_v1 = v1_ms
        prev_v2 = v2_ms


def main():
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                created_voucher = issue(vouchers, code_text, value_text)
                print(f"Đã phát {created_voucher[0]} trị giá {created_voucher[1]}k. Lô có {len(vouchers)} voucher.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
