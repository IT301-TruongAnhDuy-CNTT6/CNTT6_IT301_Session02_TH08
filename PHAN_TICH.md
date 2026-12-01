# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lô voucher** (`view_menu`) | `sub_choice: str` (`"1"` hoặc `"2"`); nếu chọn `"2"` nhập thêm `k: str` (chuyển sang `int > 0`) | - Chọn `1`: in từng dòng `<stt>. <mã> \| <giá_trị>k` và dòng `Tổng: <n> voucher, giá trị <tổng>k`.<br>- Chọn `2`: in `k` voucher gần nhất theo thứ tự mới nhất trước (`<stt>. <mã> \| <giá_trị>k`). | - **Bẫy 2 (lô rỗng)**: `Lô voucher đang trống.`<br>- **Bẫy 5 (`k` không phải số nguyên dương)**: `Lỗi: Số voucher phải là số nguyên dương`<br>- **Bẫy 5 (menu phụ sai)**: `Lựa chọn không hợp lệ.` |
| **2. Phát thêm voucher** (`issue`) | `code_text: str` (chuỗi mã), `value_text: str` (chuỗi mệnh giá `10`, `20`, `50`, `100`) | Chuẩn hóa mã (`strip().upper()`), thêm `[code, value]` vào cuối `vouchers` (cho phép trùng mã) và in `Đã phát <mã> trị giá <giá_trị>k. Lô có <n> voucher.` | - **Bẫy 3 (mã không đủ 8 ký tự ASCII chữ/số hoặc không bắt đầu bằng `LZ`)**: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ` (lô giữ nguyên).<br>- **Bẫy 3 (giá trị khác `10, 20, 50, 100`)**: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` (lô giữ nguyên). |
| **3. Kiểm tra mã trùng** (`duplicate_menu`, `find_duplicates_v1`, `find_duplicates_v2`) | `sub_choice: str` (`"1"` hoặc `"2"`), đọc `vouchers: list[list]` (không sửa đổi) | In `Mã trùng: <mã1> (<k1> lần), <mã2> (<k2> lần), ...` xếp tăng dần theo mã. | - **Bẫy 1 (một mã phát nhiều lần)**: mỗi mã trùng chỉ in một lần kèm đúng số lần.<br>- **Bẫy 2 (lô rỗng, 1 voucher, hoặc không có mã trùng)**: `Không có mã trùng.`<br>- **Bẫy 4**: thứ tự và nội dung `vouchers` giữ nguyên.<br>- **Bẫy 5 (menu phụ sai)**: `Lựa chọn không hợp lệ.` |
| **4. Đo so sánh hai giải pháp** (`benchmark_menu`, `benchmark`) | Không nhập thêm; chạy trên `SIZES = (1000, 2000, 4000)` với `make_big_vouchers(n)` | In bảng gồm cột `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` và các dòng ứng với `1000`, `2000`, `4000` kèm hệ số tăng thời gian. | Chạy độc lập trên lô giả lập `make_big_vouchers(n)` nên không làm thay đổi lô voucher hiện tại. |
| **5. Thoát & Menu chính** (`main`) | `choice: str` (`"1"`..`"5"`) | Chọn `5`: in `Đã khóa lô voucher. Tạm biệt!` và kết thúc vòng lặp. | - **Bẫy 5 (chọn ngoài `1`..`5`)**: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại (chương trình không dừng vì lỗi). |

## 2. Luồng chương trình

1. Khởi tạo `vouchers = make_vouchers()` gồm 7 voucher mẫu ban đầu.
2. Lặp vô hạn cho tới khi người dùng chọn `"5"`:
   - Gọi `show_menu()` để in menu 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `view_menu(vouchers)`.
   - Nếu `choice == "2"`: đọc `code_text` và `value_text`, gọi `issue(vouchers, code_text, value_text)` trong khối `try ... except ValueError`: thành công thì in xác nhận kèm số voucher hiện có; lỗi thì in `Lỗi: <thông_báo>`.
   - Nếu `choice == "3"`: gọi `duplicate_menu(vouchers)`.
   - Nếu `choice == "4"`: gọi `benchmark_menu()`.
   - Nếu `choice == "5"`: in `Đã khóa lô voucher. Tạm biệt!` rồi `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

**Mã giả vòng lặp chính:**
```text
HÀM main():
    vouchers <- make_vouchers()
    LẶP VÔ HẠN:
        show_menu()
        choice <- ĐỌC_CHUỖI("Chọn chức năng (1-5): ").strip()
        NẾU choice == "1": view_menu(vouchers)
        NGƯỢC LẠI NẾU choice == "2":
            code_text <- ĐỌC_CHUỖI("Mã voucher: ")
            value_text <- ĐỌC_CHUỖI("Giá trị (nghìn đồng): ")
            THỬ:
                v <- issue(vouchers, code_text, value_text)
                IN "Đã phát {v[0]} trị giá {v[1]}k. Lô có {len(vouchers)} voucher."
            BẮT ValueError e:
                IN "Lỗi: {e}"
        NGƯỢC LẠI NẾU choice == "3": duplicate_menu(vouchers)
        NGƯỢC LẠI NẾU choice == "4": benchmark_menu()
        NGƯỢC LẠI NẾU choice == "5":
            IN "Đã khóa lô voucher. Tạm biệt!"
            THOÁT VÒNG LẶP
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

**Ý tưởng:**
Duyệt từng phần tử tại chỉ số `index` từ `0` đến `n - 1` trên danh sách `vouchers` (không dùng `dict`, `set` hay `collections`). Với mỗi mã `current_code`:
1. Kiểm tra ngược các phần tử từ `0` đến `index - 1` xem `current_code` đã từng xuất hiện trước đó chưa; nếu rồi thì bỏ qua để tránh đếm và ghi nhận trùng lặp.
2. Nếu chưa từng xét, duyệt tiếp các phần tử từ `index + 1` đến `n - 1` để đếm tổng số lần xuất hiện `occurrences`.
3. Nếu `occurrences >= 2`, thêm `(current_code, occurrences)` vào danh sách `duplicates`.
4. Cuối cùng sắp xếp `duplicates` tăng dần theo mã rồi trả về.

**Minh họa trên lô mẫu (`make_vouchers()`):**
Lô mẫu gồm 7 mã theo thứ tự: `["LZ8K2Q1A", "LZ3M9P0B", "LZ8K2Q1A", "LZ7T4R2C", "LZ3M9P0B", "LZ1X5W6D", "LZ8K2Q1A"]`.
- `index = 0` (`LZ8K2Q1A`): chưa xuất hiện trước `0`; đếm từ `1..6` thấy thêm 2 lần tại `2, 6` -> `occurrences = 3 >= 2` -> thêm `("LZ8K2Q1A", 3)`.
- `index = 1` (`LZ3M9P0B`): chưa xuất hiện trước `1`; đếm từ `2..6` thấy thêm 1 lần tại `4` -> `occurrences = 2 >= 2` -> thêm `("LZ3M9P0B", 2)`.
- `index = 2` (`LZ8K2Q1A`): đã thấy tại `0` -> bỏ qua.
- `index = 3` (`LZ7T4R2C`): chưa thấy trước `3`; đếm `4..6` được `1` lần -> không thêm.
- `index = 4` (`LZ3M9P0B`): đã thấy tại `1` -> bỏ qua.
- `index = 5` (`LZ1X5W6D`): chưa thấy trước `5`; đếm `6` được `1` lần -> không thêm.
- `index = 6` (`LZ8K2Q1A`): đã thấy tại `0` -> bỏ qua.
- Sắp xếp kết quả tăng dần theo mã -> `[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`.

**Mã giả:**
```text
HÀM find_duplicates_v1(vouchers):
    duplicates <- []
    n <- len(vouchers)
    VỚI index TỪ 0 ĐẾN n - 1:
        current_code <- vouchers[index][0]
        seen_before <- False
        VỚI prev TỪ 0 ĐẾN index - 1:
            NẾU vouchers[prev][0] == current_code:
                seen_before <- True
                DỪNG VÒNG LẶP
        NẾU seen_before: TIẾP TỤC

        occurrences <- 1
        VỚI nxt TỪ index + 1 ĐẾN n - 1:
            NẾU vouchers[nxt][0] == current_code:
                occurrences <- occurrences + 1
        NẾU occurrences >= 2:
            duplicates.append((current_code, occurrences))

    SẮP_XẾP(duplicates)
    TRẢ VỀ duplicates
```

### Giải pháp 2

**Ý tưởng:**
Thay vì dò lặp lại toàn lô cho mỗi mã với chi phí $O(n^2)$, ta trích xuất cột mã voucher thành một danh sách mới `sorted_codes` rồi sắp xếp tăng dần bằng Timsort ($O(n \log n)$) mà không làm thay đổi danh sách `vouchers` ban đầu. Sau khi sắp xếp, mọi voucher có cùng mã đều nằm **liền kề nhau**, nên chỉ cần duyệt một lượt $O(n)$ để đếm độ dài từng đoạn liên tiếp có cùng mã; đoạn nào có `occurrences >= 2` thì đưa vào `duplicates`. Do `sorted_codes` đã tăng dần nên `duplicates` cũng tự động sắp xếp tăng dần theo mã.

**Minh họa trên lô mẫu (`make_vouchers()`):**
- Trích xuất & sắp xếp `sorted_codes`:
  `["LZ1X5W6D", "LZ3M9P0B", "LZ3M9P0B", "LZ7T4R2C", "LZ8K2Q1A", "LZ8K2Q1A", "LZ8K2Q1A"]`
- Duyệt đếm từng nhóm liên tiếp:
  - `"LZ1X5W6D"` xuất hiện `1` lần -> bỏ qua.
  - `"LZ3M9P0B"` xuất hiện `2` lần -> thêm `("LZ3M9P0B", 2)`.
  - `"LZ7T4R2C"` xuất hiện `1` lần -> bỏ qua.
  - `"LZ8K2Q1A"` xuất hiện `3` lần -> thêm `("LZ8K2Q1A", 3)`.
- Kết quả: `[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`.

**Mã giả:**
```text
HÀM find_duplicates_v2(vouchers):
    NẾU len(vouchers) < 2: TRẢ VỀ []

    sorted_codes <- SẮP_XẾP([v[0] VỚI MỖI v TRONG vouchers])
    duplicates <- []
    current_code <- sorted_codes[0]
    occurrences <- 1

    VỚI MỖI code TRONG sorted_codes[1:]:
        NẾU code == current_code:
            occurrences <- occurrences + 1
        NGƯỢC LẠI:
            NẾU occurrences >= 2:
                duplicates.append((current_code, occurrences))
            current_code <- code
            occurrences <- 1

    NẾU occurrences >= 2:
        duplicates.append((current_code, occurrences))
    TRẢ VỀ duplicates
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ thời gian (với 2 vòng lặp lồng nhau); khi `n` tăng gấp đôi từ `1.000` -> `2.000` -> `4.000`, thời gian tăng ~4 lần (`33.5 ms` -> `134.3 ms` -> `559.5 ms`). | $O(n \log n)$ thời gian (do bước sắp xếp `sorted`, bước quét đếm chỉ $O(n)$); đo thực tế ở `n = 4.000` chỉ mất `0.41 ms` (nhanh hơn >1.300 lần), với `200.000` mã chỉ mất `81.97 ms` (~0,082 giây). |
| Bộ nhớ phụ | $O(k)$ với $k$ là số mã trùng để lưu `duplicates` (gần như $O(1)$ nếu ít trùng), không tạo bản sao danh sách mã. | $O(n)$ để tạo danh sách `sorted_codes` chứa $n$ mã, đảm bảo không làm thay đổi lô gốc `vouchers`. |
| Độ dễ đọc | Trực quan theo kiểu đếm thủ công từng phần tử, nhưng có 2 vòng lặp lồng + cờ `seen_before` nên dài hơn. | Ngắn gọn, tách bạch 2 bước rõ ràng: sắp xếp để gom nhóm rồi đếm từng nhóm liên tiếp. |
| Dễ bảo trì | Dễ sửa logic điều kiện trùng, nhưng khó mở rộng khi dữ liệu lớn vì độ phức tạp bậc hai. | Rất dễ bảo trì; khi sang buổi bảng băm có thể nâng cấp phần gom nhóm lên $O(n)$ mà không đổi cấu trúc hàm. |
| Phù hợp lô 200.000 mã | **Không phù hợp**: với xu hướng $O(n^2)$, $n = 200.000$ gấp 50 lần $4.000$ nên thời gian ước tính tăng $50^2 = 2.500$ lần (~23 phút), không kịp trước giờ mở bán 11.11. | **Phù hợp**: xử lý 200.000 voucher trong `81.97 ms` (< 0,1 giây, vượt xa mức yêu cầu dưới 2 giây) mà vẫn tuân thủ ràng buộc chưa dùng `dict`/`set`. |

Phiên bản Python, máy đo: Python `3.14.5`, Windows 11 (`Windows-11-10.0.26200-SP0`), CPU `AMD64 Family 25 Model 68 Stepping 1, AuthenticAMD` (chạy bằng `timeit`, `number=1`).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 33.5 | 0.11 |
| 2.000 | 134.3 (x4.0) | 0.28 (x2.6) |
| 4.000 | 559.5 (x4.2) | 0.41 (x1.5) |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`find_duplicates_v2`)** cho lô 200.000 mã. Lý do là Giải pháp 2 đạt độ phức tạp $O(n \log n)$, không cần dùng `dict`, `set` hay `collections`, giữ nguyên dữ liệu đầu vào `vouchers`, và đo thực tế trên 200.000 voucher chỉ tốn `81.97 ms` (chưa tới 0,1 giây, đáp ứng tốt hạn mức 2 giây trước giờ mở bán 11.11), trong khi Giải pháp 1 ($O(n^2)$) đã mất `559.5 ms` ở `4.000` mã và sẽ mất hàng chục phút ở `200.000` mã.
