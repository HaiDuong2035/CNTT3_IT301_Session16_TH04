
"""Thứ tự lên máy bay Vietjet Air."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]


def parse_seat(text):
    """Kiểm tra và chuẩn hóa ghế."""
    seat = text.strip().upper()

    if len(seat) < 2:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    row_text = seat[:-1]
    letter = seat[-1]

    if not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    row = int(row_text)

    if row < 1 or row > 40:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    return row, letter


def group_rank(name):
    """Trả về thứ tự ưu tiên của nhóm."""
    normalized = name.strip().casefold()

    for index, group in enumerate(GROUPS):
        if normalized == group.casefold():
            return index

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Kiểm tra dữ liệu và thêm hành khách."""
    ticket = ticket.strip().upper()

    # Kiểm tra mã vé
    if (
        len(ticket) != 6
        or not ticket.startswith("VJ")
        or not ticket[2:].isdigit()
    ):
        raise ValueError(
            "Mã vé phải có dạng VJ và 4 chữ số"
        )

    # Kiểm tra mã vé đã tồn tại
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    # Kiểm tra nhóm
    rank = group_rank(group)
    normalized_group = GROUPS[rank]

    # Kiểm tra ghế
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    # Kiểm tra ghế trùng
    for passenger in passengers:
        if passenger[2] == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([
        ticket,
        normalized_group,
        normalized_seat
    ])

    return ticket


def passenger_key(passenger):
    """Khóa so sánh: nhóm tăng, hàng giảm, chữ tăng."""
    row, letter = parse_seat(passenger[2])

    return (
        group_rank(passenger[1]),
        -row,
        letter
    )


def boarding_order(passengers):
    """Insertion sort trên bản sao, không sửa danh sách gốc."""
    result = [passenger[:] for passenger in passengers]

    for i in range(1, len(result)):
        current = result[i]
        current_key = passenger_key(current)
        j = i - 1

        # Dịch các phần tử có khóa lớn hơn sang phải
        while j >= 0 and passenger_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Mời k khách đầu danh sách lên máy bay."""
    try:
        k = int(k_text.strip())
    except (ValueError, AttributeError):
        k = 0

    n = len(passengers)

    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)

    invited = [passenger[0] for passenger in ordered[:k]]
    invited_set = set(invited)

    # Xóa khách đã lên máy bay khỏi danh sách chờ
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in invited_set
    ]

    return invited
