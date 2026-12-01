"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    chuoi_k = input("Số lượt gần nhất cần xem: ").strip()
    try:
        k = int(chuoi_k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    danh_sach = latest(logs, k)
    for thu_tu, (ma_the, so_phut) in enumerate(danh_sach, start=1):
        print(f"{thu_tu}. {to_text(so_phut)} | {ma_the}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma_the = input("Mã thẻ: ")
    gio_str = input("Giờ quẹt (HH:MM): ")
    try:
        luot_moi = add_swipe(logs, ma_the, gio_str)
        print(f"Đã ghi lượt {luot_moi[0]} lúc {to_text(luot_moi[1])}. Tổng {len(logs)} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ")
    print("2. Giờ đông nhất")
    chon = input("Chọn kiểu tra cứu (1-2): ").strip()

    match chon:
        case "1":
            ma_the = input("Mã thẻ: ").strip().upper()
            so_luot = count_card(logs, ma_the)
            print(f"Thẻ {ma_the} quẹt {so_luot} lượt.")
        case "2":
            gio, so_luot = busiest_hour(logs)
            if gio is None:
                print("Nhật ký hiện đang trống.")
            else:
                print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    ket_qua = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    truoc_count = None
    truoc_busiest = None
    for n, ms_count, ms_busiest in ket_qua:
        cot_count = f"{ms_count:.3f}" if truoc_count is None else f"{ms_count:.3f} (x{ms_count / truoc_count:.1f})"
        cot_busiest = f"{ms_busiest:.3f}" if truoc_busiest is None else f"{ms_busiest:.3f} (x{ms_busiest / truoc_busiest:.1f})"
        print(f"{n} | {cot_count} | {cot_busiest}")
        truoc_count = ms_count
        truoc_busiest = ms_busiest


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        match chon:
            case "1":
                latest_menu(logs)
            case "2":
                add_menu(logs)
            case "3":
                search_menu(logs)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()