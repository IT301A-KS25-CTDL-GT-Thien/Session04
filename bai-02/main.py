"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import (
    MAX_MONTHS,
    balance_after,
    money,
    months_to_reach,
    parse_money,
    parse_rate,
    yearly_table,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdecimal():
        raise ValueError(message)
    try:
        count = int(text)
    except ValueError:
        raise ValueError(message) from None
    if not low <= count <= high:
        raise ValueError(message)
    return count


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        try:
            choice = read_count(
                "Chọn chức năng (1-5): ", 1, 5,
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
            )

            if choice == 5:
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                return

            if choice == 1:
                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate_bp = parse_rate(input("Lãi suất (%/năm): "))
                # Chỉ lưu khi cả tiền gửi và lãi suất đều hợp lệ.
                principal, rate_bp = new_principal, new_rate_bp
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
            elif principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            elif choice == 2:
                months = read_count(
                    "Số tháng: ", 1, MAX_MONTHS,
                    "Số tháng phải là số nguyên từ 1 đến 600",
                )
                balance = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(balance)}")
            elif choice == 3:
                target = parse_money(input("Tiền mục tiêu (đồng): "))
                months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {months} tháng để đạt {money(target)}.")
            else:
                years = read_count(
                    "Số năm: ", 1, 50,
                    "Số năm phải là số nguyên từ 1 đến 50",
                )
                for year, balance in enumerate(yearly_table(principal, rate_bp, years), start=1):
                    print(f"Năm {year}: {money(balance)}")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
