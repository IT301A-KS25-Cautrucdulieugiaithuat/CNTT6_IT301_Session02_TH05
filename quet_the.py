"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    loi = ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    if not isinstance(text, str):
        raise loi
    chuoi = text.strip()
    if len(chuoi) != 5 or chuoi[2] != ":":
        raise loi
    gio_str, phut_str = chuoi[:2], chuoi[3:]
    if not (gio_str.isdigit() and phut_str.isdigit()):
        raise loi
    gio = int(gio_str)
    phut = int(phut_str)
    if not (0 <= gio <= 23 and 0 <= phut <= 59):
        raise loi
    return gio * 60 + phut


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if k <= 0:
        return []
    so_luong = min(k, len(logs))
    return [logs[i][:] for i in range(len(logs) - 1, len(logs) - 1 - so_luong, -1)]


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    if not isinstance(card, str):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    ma_the = card.strip().upper()
    if len(ma_the) != 6 or not ma_the.startswith("VT") or not ma_the[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    so_phut = parse_time(time_text)

    if logs and so_phut < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")

    luot_moi = [ma_the, so_phut]
    logs.append(luot_moi)
    return luot_moi


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    if not isinstance(card, str):
        return 0
    ma_the = card.strip().upper()
    dem = 0
    for ban_ghi in logs:
        if ban_ghi[0] == ma_the:
            dem += 1
    return dem


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return (None, 0)
    dem_gio = [0] * 24
    for _, so_phut in logs:
        dem_gio[so_phut // 60] += 1

    gio_max = 0
    luot_max = dem_gio[0]
    for gio in range(1, 24):
        if dem_gio[gio] > luot_max:
            luot_max = dem_gio[gio]
            gio_max = gio
    return (gio_max, luot_max)


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    ket_qua = []
    for n in sizes:
        logs = make_big_logs(n)
        ms_count = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) * 1000 / number
        ms_busiest = timeit.timeit(lambda: busiest_hour(logs), number=number) * 1000 / number
        ket_qua.append((n, ms_count, ms_busiest))
    return ket_qua