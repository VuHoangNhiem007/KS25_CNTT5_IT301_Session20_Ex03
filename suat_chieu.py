
"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    # Chuẩn hóa dữ liệu nhập.
    criterion = str(text).strip()

    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    # Kiểm tra và chuẩn hóa tiêu chí.
    criterion = check_criterion(criterion)

    # Chọn khóa tuple cho từng tiêu chí.
    if criterion == "1":
        key_func = lambda show: (show[2], show[3])

    elif criterion == "2":
        key_func = lambda show: (-show[4], show[2], show[3])

    else:
        key_func = lambda show: (show[1], show[2])

    # sorted tạo danh sách mới, không thay đổi lịch gốc.
    return sorted(shows, key=key_func)


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    # Chuẩn hóa mã suất để so sánh.
    code = str(code).strip().upper()

    for show in shows:
        if show[0].upper() == code:
            return show

    raise ValueError("Không có suất " + code)


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    # Tìm suất chiếu cần đặt.
    show = find_show(shows, code)
    code = show[0]

    # Kiểm tra suất đã hết vé.
    if show[4] == 0:
        raise ValueError("Suất " + code + " đã hết vé")

    # Chuyển số vé sang số nguyên.
    try:
        quantity = int(str(seats_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số vé phải từ 1 đến " + str(show[4]))

    # Số vé phải lớn hơn 0 và không vượt quá số ghế còn lại.
    if quantity < 1 or quantity > show[4]:
        raise ValueError("Số vé phải từ 1 đến " + str(show[4]))

    # Cập nhật số ghế còn lại.
    show[4] -= quantity

    return code, show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    # Lọc các suất còn ghế.
    available_shows = [show for show in shows if show[4] > 0]

    # Xếp theo giờ tăng và phòng tăng.
    return sort_shows(available_shows, "1")
