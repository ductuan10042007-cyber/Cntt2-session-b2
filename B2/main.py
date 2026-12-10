
import re
from hang_cho import make_line


def normalize_ticket(ticket):
    return ticket.strip().upper()


def is_valid_ticket(ticket):
    return re.fullmatch(r"VP\d{3,}", ticket) is not None


def show_line(line):
    print(line.to_text())
    print(f"Đang chờ: {line.size} khách")


def issue_ticket(line):
    ticket = line.get_number()
    print(f"Đã cấp số {ticket}. Phía trước có {line.size - 1} khách.")


def call_next(line):
    try:
        ticket = line.remove_first()
        print(f"Mời khách số {ticket} đến quầy.")
    except IndexError:
        print("Không còn khách trong hàng chờ.")


def check_position(line):
    ticket = normalize_ticket(input("Nhập số thứ tự cần tra: "))

    if not is_valid_ticket(ticket):
        print("Số thứ tự không hợp lệ.")
        return

    position = line.find_position(ticket)

    if position == -1:
        print(f"Không tìm thấy số thứ tự {ticket} trong hàng chờ.")
        return

    print(
        f"{ticket} đang ở vị trí {position}, "
        f"còn {position - 1} khách phía trước."
    )


def customer_leave(line):
    ticket = normalize_ticket(input("Nhập số thứ tự khách bỏ về: "))

    if not is_valid_ticket(ticket):
        print("Số thứ tự không hợp lệ.")
        return

    if line.remove(ticket):
        print(f"Đã xóa khách số {ticket} khỏi hàng chờ.")
    else:
        print(f"Không tìm thấy số thứ tự {ticket} trong hàng chờ.")


def show_menu():
    print("\n===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    line = make_line()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            show_line(line)

        elif choice == "2":
            issue_ticket(line)

        elif choice == "3":
            call_next(line)

        elif choice == "4":
            check_position(line)

        elif choice == "5":
            customer_leave(line)

        elif choice == "6":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()
