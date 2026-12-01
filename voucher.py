import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    normalized_code = str(code_text).strip().upper()
    if (
        len(normalized_code) != 8
        or not normalized_code.isascii()
        or not normalized_code.isalnum()
        or not normalized_code.startswith("LZ")
    ):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    normalized_value = str(value_text).strip()
    if not (normalized_value.isascii() and normalized_value.isdigit()):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    value = int(normalized_value)
    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    new_voucher = [normalized_code, value]
    vouchers.append(new_voucher)
    return new_voucher


def total_value(vouchers):
    return sum(voucher[1] for voucher in vouchers)


def find_duplicates_v1(vouchers):
    duplicates = []
    total_vouchers = len(vouchers)

    for index in range(total_vouchers):
        current_code = vouchers[index][0]

        seen_before = False
        for prev_index in range(index):
            if vouchers[prev_index][0] == current_code:
                seen_before = True
                break
        if seen_before:
            continue

        occurrences = 1
        for next_index in range(index + 1, total_vouchers):
            if vouchers[next_index][0] == current_code:
                occurrences += 1

        if occurrences >= 2:
            duplicates.append((current_code, occurrences))

    duplicates.sort()
    return duplicates


def find_duplicates_v2(vouchers):
    if len(vouchers) < 2:
        return []

    sorted_codes = sorted(voucher[0] for voucher in vouchers)

    duplicates = []
    current_code = sorted_codes[0]
    occurrences = 1

    for code in sorted_codes[1:]:
        if code == current_code:
            occurrences += 1
        else:
            if occurrences >= 2:
                duplicates.append((current_code, occurrences))
            current_code = code
            occurrences = 1

    if occurrences >= 2:
        duplicates.append((current_code, occurrences))

    return duplicates


def benchmark(sizes, number=1):
    results = []
    for size in sizes:
        sample_vouchers = make_big_vouchers(size)
        v1_ms = (timeit.timeit(lambda: find_duplicates_v1(sample_vouchers), number=number) / number) * 1000
        v2_ms = (timeit.timeit(lambda: find_duplicates_v2(sample_vouchers), number=number) / number) * 1000
        results.append((size, v1_ms, v2_ms))
    return results
