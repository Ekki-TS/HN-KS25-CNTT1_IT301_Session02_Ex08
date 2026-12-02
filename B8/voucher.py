"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    code = code_text.strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isascii() or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    s = value_text.strip()
    if not s.isascii() or not s.isdigit() or int(s) not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    v = [code, int(s)]
    vouchers.append(v)   # trùng mã vẫn cho phát, không kiểm tra gì thêm
    return v


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    tong = 0
    for v in vouchers:
        tong += v[1]
    return tong


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    ket_qua = []
    n = len(vouchers)
    for i in range(n):
        ma = vouchers[i][0]

        # đếm xem mã này xuất hiện mấy lần bằng cách duyệt lại cả lô
        dem = 0
        for j in range(n):
            if vouchers[j][0] == ma:
                dem += 1

        if dem >= 2:
            # mã trùng sẽ gặp nhiều lần nên phải kiểm tra đã ghi chưa
            da_co = False
            for item in ket_qua:
                if item[0] == ma:
                    da_co = True
                    break
            if not da_co:
                ket_qua.append((ma, dem))

    ket_qua.sort()
    return ket_qua


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    dem = {}
    for v in vouchers:
        ma = v[0]
        if ma in dem:
            dem[ma] += 1
        else:
            dem[ma] = 1

    ket_qua = []
    for ma in dem:
        if dem[ma] >= 2:
            ket_qua.append((ma, dem[ma]))
    ket_qua.sort()
    return ket_qua


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        t1 = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        t2 = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        rows.append((n, t1 / number * 1000, t2 / number * 1000))
    return rows
