"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def ask(prompt):
    # hết dữ liệu nhập thì thoát luôn cho đỡ báo lỗi
    try:
        return input(prompt)
    except EOFError:
        raise SystemExit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    if len(vouchers) == 0:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = ask("Chọn cách xem: ").strip()

    if choice == "1":
        for i, v in enumerate(vouchers, start=1):
            print(str(i) + ". " + v[0] + " | " + str(v[1]) + "k")
        print("Tổng: " + str(len(vouchers)) + " voucher, giá trị " + str(total_value(vouchers)) + "k")
    elif choice == "2":
        s = ask("Số voucher: ").strip()
        if not s.isascii() or not s.isdigit() or int(s) == 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        k = int(s)
        # in từ voucher mới nhất ngược về trước, tối đa k cái
        stt = 1
        i = len(vouchers) - 1
        while i >= 0 and stt <= k:
            print(str(stt) + ". " + vouchers[i][0] + " | " + str(vouchers[i][1]) + "k")
            stt += 1
            i -= 1
    else:
        print("Lựa chọn không hợp lệ.")


def issue_menu(vouchers):
    code_text = ask("Mã voucher: ")
    value_text = ask("Giá trị (nghìn đồng): ")
    try:
        v = issue(vouchers, code_text, value_text)
    except ValueError as e:
        print("Lỗi: " + str(e))
        return
    print("Đã phát " + v[0] + " trị giá " + str(v[1]) + "k. Lô có " + str(len(vouchers)) + " voucher.")


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = ask("Chọn giải pháp: ").strip()

    if choice == "1":
        ds = find_duplicates_v1(vouchers)
    elif choice == "2":
        ds = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if len(ds) == 0:
        print("Không có mã trùng.")
        return
    parts = []
    for ma, so_lan in ds:
        parts.append(ma + " (" + str(so_lan) + " lần)")
    print("Mã trùng: " + ", ".join(parts))


def benchmark_menu():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    truoc = None
    for n, ms1, ms2 in benchmark(SIZES):
        if truoc is None:
            print(f"{n} | {ms1:.1f} | {ms2:.2f}")
        else:
            print(f"{n} | {ms1:.1f} (x{ms1 / truoc[0]:.1f}) | {ms2:.2f} (x{ms2 / truoc[1]:.1f})")
        truoc = (ms1, ms2)


def main():
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = ask("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            issue_menu(vouchers)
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
