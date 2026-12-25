
"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo danh sách suất chiếu.
    shows = make_shows()

    # Vòng lặp menu chính.
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Xem lịch theo tiêu chí.
        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Nhiều ghế trống nhất")
            print("3. Theo tên phim")

            criterion = input("Chọn tiêu chí (1-3): ")

            try:
                rows = sort_shows(shows, criterion)
                show_rows(rows)
            except ValueError as error:
                print("Lỗi:", error)

        # Chức năng 2: Đặt vé.
        elif choice == "2":
            code = input("Mã suất: ")
            seats_text = input("Số vé: ")

            try:
                show_code, remaining = book(shows, code, seats_text)
                print("Đã đặt vé suất %s, còn %d ghế" % (show_code, remaining))
            except ValueError as error:
                print("Lỗi:", error)

        # Chức năng 3: Xem suất còn vé.
        elif choice == "3":
            rows = still_open(shows)
            show_rows(rows)

        # Chức năng 4: Thoát chương trình.
        elif choice == "4":
            print("Tạm biệt!")
            break

        # Xử lý lựa chọn menu không hợp lệ.
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
