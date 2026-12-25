# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí 1, 2 hoặc 3 (chuỗi) | Danh sách suất chiếu đã sắp xếp theo tiêu chí | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` |
| 2. Đặt vé | Mã suất (chuỗi), số vé (chuỗi) | `Đã đặt vé suất <mã>, còn <n> ghế` | `Lỗi: Không có suất <mã>`; `Lỗi: Suất <mã> đã hết vé`; `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| 3. Xem suất còn vé | Không cần nhập thêm | Danh sách suất còn ghế, xếp theo giờ tăng và phòng tăng | Không có suất nào thì danh sách rỗng |
| 4. Thoát | Lựa chọn 4 | `Tạm biệt!` | Không có |

### Các trường hợp đặc biệt

- Mã suất không phân biệt chữ hoa, chữ thường và bỏ khoảng trắng đầu cuối.
- Tiêu chí nhập sai hoặc để trống: báo lỗi tiêu chí.
- Suất có 0 ghế: không thể đặt vé.
- Số vé phải là số nguyên, lớn hơn hoặc bằng 1 và không vượt quá số ghế còn lại.
- Sau khi đặt vé, số ghế còn lại được cập nhật trực tiếp trong danh sách gốc.
- Khi xem lịch, danh sách gốc không bị thay đổi.
- Khi một suất hết vé, suất đó không xuất hiện trong chức năng xem suất còn vé.

## 2. Luồng chương trình

### Chương trình chính

1. Khởi tạo danh sách suất chiếu bằng `make_shows()`.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Xử lý theo chức năng:
   - Chọn 1: Hiển thị menu phụ, nhận tiêu chí và gọi `sort_shows()`.
   - Chọn 2: Nhận mã suất và số vé, gọi `book()`, in kết quả.
   - Chọn 3: Gọi `still_open()` và in danh sách suất còn vé.
   - Chọn 4: In lời chào và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lựa chọn không hợp lệ.
5. Nếu có lỗi dữ liệu, bắt `ValueError` và in `Lỗi: <thông báo>`.
6. Quay lại menu chính cho đến khi người dùng chọn thoát.

### Luồng hàm sort_shows()

1. Nhận danh sách suất chiếu và tiêu chí.
2. Gọi `check_criterion()` để kiểm tra tiêu chí.
3. Xác định khóa tuple tương ứng:
   - Tiêu chí 1: `(giờ, phòng)`.
   - Tiêu chí 2: `(-ghế trống, giờ, phòng)`.
   - Tiêu chí 3: `(tên phim, giờ)`.
4. Gọi `sorted()` đúng một lần với tham số `key`.
5. Trả về danh sách mới đã sắp xếp.
6. Không thay đổi danh sách gốc.

### Luồng hàm book()

1. Tìm suất bằng `find_show()`.
2. Nếu không tìm thấy, báo lỗi không có suất.
3. Nếu suất hết vé, báo lỗi hết vé.
4. Chuyển số vé nhập vào thành số nguyên.
5. Kiểm tra số vé nằm trong khoảng từ 1 đến số ghế trống.
6. Nếu hợp lệ, trừ số vé khỏi số ghế trống.
7. Trả về mã suất và số ghế còn lại.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

### 3.1. Cách Python so sánh tuple

Python so sánh tuple theo thứ tự từ trái sang phải.

- So sánh phần tử đầu tiên trước.
- Nếu hai phần tử đầu tiên bằng nhau, tiếp tục so sánh phần tử thứ hai.
- Nếu phần tử thứ hai cũng bằng nhau, tiếp tục so sánh phần tử thứ ba.
- Khi tìm được phần tử khác nhau đầu tiên, kết quả so sánh được quyết định tại đó.

Vì vậy, chỉ cần tạo khóa tuple đúng thứ tự ưu tiên là Python có thể sắp xếp theo nhiều tiêu chí mà không cần nhiều lần sắp xếp.

### 3.2. Khóa của từng tiêu chí

| Tiêu chí | Khóa tuple | Giải thích |
|---|---|---|
| 1 | `(show[2], show[3])` | Giờ tăng dần, cùng giờ thì phòng tăng dần |
| 2 | `(-show[4], show[2], show[3])` | Ghế trống giảm dần, cùng ghế thì giờ tăng, rồi phòng tăng |
| 3 | `(show[1], show[2])` | Tên phim A-Z, cùng phim thì giờ tăng |

### 3.3. Chạy tay tiêu chí 2 trên 6 suất

Khóa sử dụng:

`(-ghế trống, giờ, phòng)`

| Mã suất | Ghế trống | Giờ | Phòng | Khóa tuple |
|---|---:|---|---:|---|
| S01 | 42 | 19:30 | 3 | `(-42, "19:30", 3)` |
| S02 | 120 | 09:15 | 1 | `(-120, "09:15", 1)` |
| S03 | 42 | 09:15 | 2 | `(-42, "09:15", 2)` |
| S04 | 0 | 21:50 | 1 | `(0, "21:50", 1)` |
| S05 | 80 | 14:00 | 2 | `(-80, "14:00", 2)` |
| S06 | 42 | 19:30 | 1 | `(-42, "19:30", 1)` |

**Bước 1: So sánh ghế trống**

- S02 có 120 ghế: đứng đầu.
- S05 có 80 ghế: đứng thứ hai.
- S01, S03, S06 có 42 ghế: tiếp theo.
- S04 có 0 ghế: đứng cuối.

**Bước 2: So sánh giờ trong nhóm cùng 42 ghế**

- S03: 09:15.
- S01: 19:30.
- S06: 19:30.

S03 đứng trước vì giờ sớm hơn.

**Bước 3: So sánh phòng trong nhóm cùng giờ 19:30**

- S06: phòng 1.
- S01: phòng 3.

S06 đứng trước S01 vì phòng nhỏ hơn.

**Kết quả cuối cùng:**

`S02 → S05 → S03 → S06 → S01 → S04`

## 4. Vì sao reverse=True sai

Nếu sử dụng khóa:

`(ghế trống, giờ, phòng)`

và đặt `reverse=True`, Python sẽ đảo chiều toàn bộ các thành phần trong tuple.

Điều này khiến cả ghế trống, giờ và phòng đều được sắp xếp giảm dần.

Trong nhóm có 42 ghế:

- S01: 19:30, phòng 3.
- S06: 19:30, phòng 1.
- S03: 09:15, phòng 2.

Khi dùng `reverse=True`, kết quả nhóm này sẽ là:

`S01 → S06 → S03`

Đây là kết quả sai vì yêu cầu nghiệp vụ là:

`S03 → S06 → S01`

Nguyên nhân:
- Giờ phải tăng dần chứ không phải giảm dần.
- Phòng phải tăng dần chứ không phải giảm dần.

**Cách giải quyết:** Dùng khóa:

`(-ghế trống, giờ, phòng)`

Dấu âm chỉ làm đảo chiều phần ghế trống. Hai phần còn lại vẫn tăng dần theo yêu cầu.

## 5. Big-O, sorted và list.sort()

### 5.1. Độ phức tạp của sort_shows()

Sử dụng `sorted()` của Python với khóa tuple.

- Trường hợp tốt nhất: O(n) khi dữ liệu đã gần hoặc hoàn toàn được sắp xếp.
- Trường hợp trung bình: O(n log n).
- Trường hợp xấu nhất: O(n log n).
- Bộ nhớ phụ: O(n) cho danh sách kết quả mới.

Trong đó n là số lượng suất chiếu.

Với 20.000 suất, thuật toán sắp xếp hiệu quả hơn so với Bubble Sort có độ phức tạp O(n²).

### 5.2. Vì sao sorted() trả về list mới?

`sorted()` nhận một iterable và trả về một danh sách mới đã được sắp xếp.

Ví dụ:

```python
shows = [3, 1, 2]

new_shows = sorted(shows)

print(shows)      # [3, 1, 2]
print(new_shows)  # [1, 2, 3]
```

Danh sách ban đầu không thay đổi.

Điều này phù hợp với yêu cầu của bài vì khi xem lịch theo các tiêu chí khác nhau, thứ tự lên lịch ban đầu phải được giữ nguyên.

### 5.3. Vì sao list.sort() trả về None?

`list.sort()` sắp xếp trực tiếp trên danh sách hiện tại (in-place), không tạo danh sách mới.

Phương thức này trả về `None`.

Ví dụ:

```python
shows = [3, 1, 2]

result = shows.sort()

print(shows)   # [1, 2, 3]
print(result)  # None
```

Vì vậy, bài này sử dụng `sorted()` thay vì `list.sort()` để không làm thay đổi lịch gốc.

### Kết luận

Bài sử dụng `sorted()` kết hợp khóa tuple để xử lý ba tiêu chí sắp xếp. Cách làm này đảm bảo đúng thứ tự ưu tiên, không đảo nhầm các tiêu chí phụ, không thay đổi danh sách gốc và đáp ứng yêu cầu hiệu năng với 20.000 suất chiếu.