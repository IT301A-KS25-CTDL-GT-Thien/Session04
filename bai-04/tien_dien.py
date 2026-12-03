"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    if kwh <= 0 or not tiers:
        return 0

    limit, price = tiers[0]
    # Tính hết phần còn lại nếu đã nằm trong bậc này.
    if limit is None or kwh <= limit:
        return kwh * price

    return limit * price + bill(kwh - limit, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    if kwh <= 0 or not tiers:
        return []

    limit, price = tiers[0]
    if limit is None or kwh <= limit:
        return [(level, kwh, kwh * price)]

    current_tier = (level, limit, limit * price)
    return [current_tier] + breakdown(kwh - limit, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    if not customers:
        return 0
    if len(customers) == 1:
        return bill(usage(customers[0]), tiers)

    # Chia đôi để giảm số tầng gọi khi có nhiều hộ.
    middle = len(customers) // 2
    left_total = total_bill(customers[:middle], tiers)
    right_total = total_bill(customers[middle:], tiers)
    return left_total + right_total


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    if not customers:
        return None
    if len(customers) == 1:
        return customers[0]

    middle = len(customers) // 2
    left_top = top_user(customers[:middle])
    right_top = top_user(customers[middle:])
    # Nếu bằng nhau thì hộ ở nửa trái đứng trước.
    if usage(left_top) >= usage(right_top):
        return left_top
    return right_top


def find_customer(customers, code):
    """Tìm hộ theo mã đã bỏ khoảng trắng hai đầu và đổi thành chữ hoa."""
    code = code.strip().upper()
    for customer in customers:
        if customer[0] == code:
            return customer
    raise ValueError(f"Không có khách hàng {code}")


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    customer = find_customer(customers, code)
    reading_text = reading_text.strip()
    message = "Chỉ số phải là số nguyên không âm"
    if not reading_text.isdecimal():
        raise ValueError(message)
    try:
        new_reading = int(reading_text)
    except ValueError:
        raise ValueError(message) from None

    old_reading = customer[2]
    if new_reading < old_reading:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")

    # Chỉ thay đổi dữ liệu sau khi kiểm tra xong.
    customer[3] = new_reading
    return customer
