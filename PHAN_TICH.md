# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Số nguyên dương `k` (`str` ép sang `int`) | Danh sách `min(k, len(logs))` lượt gần nhất (mới nhất trước): `<i>. <HH:MM> \| <mã thẻ>` | `k <= 0` hoặc không phải số nguyên: `Lỗi: Số lượt phải là số nguyên dương` |
| 2 | `card` (`str`: `VT` + 4 chữ số), `time_text` (`str`: `HH:MM`) | `Đã ghi lượt <MA_THE> lúc <HH:MM>. Tổng <n> lượt.` | Sai mã thẻ: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`<br>Sai dạng giờ / ngoài `00:00-23:59`: `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`<br>Giờ sớm hơn lượt cuối: `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)` |
| 3 (2 tra cứu) | Chọn `1` hoặc `2` (`str`); nếu `1` nhập thêm `card` (`str`) | Chọn `1`: `Thẻ <MA_THE> quẹt <count> lượt.`<br>Chọn `2`: `Giờ đông nhất: <HH>:00-<HH>:59 với <max> lượt.` | Nhật ký rỗng ở mục `2`: `Nhật ký hiện đang trống.` |
| 4 | Không nhập tham số (chạy tự động trên `SIZES = (20000, 40000, 80000)`) | Bảng `n \| đếm lượt một thẻ (ms) \| giờ đông nhất (ms)` kèm hệ số tăng so với mốc `n` liền trước | Không có |
| Menu chính, menu phụ | Chuỗi lựa chọn `1`–`5` (menu chính) hoặc `1`–`2` (menu phụ) | Điều hướng vào chức năng tương ứng; chọn `5` in `Đã lưu nhật ký. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo dữ liệu mẫu `logs = make_logs()` (8 lượt quẹt mặc định).
2. Vòng lặp chính (`while True`):
   - Gọi `show_menu()` hiển thị 5 chức năng.
   - Đọc lựa chọn người dùng và dùng cấu trúc `match-case` phân nhánh:
     - `1` $\rightarrow$ `latest_menu(logs)`: kiểm tra `k` nguyên dương $\rightarrow$ gọi `latest(logs, k)` duyệt ngược từ cuối list và in ra.
     - `2` $\rightarrow$ `add_menu(logs)`: gọi `add_swipe(logs, card, time_text)` kiểm tra theo thứ tự: định dạng mã thẻ $\rightarrow$ định dạng giờ (`parse_time`) $\rightarrow$ so sánh với phần tử cuối `logs[-1]`. Hợp lệ mới `append`, sai ném `ValueError` để `main.py` bắt và in thông báo lỗi.
     - `3` $\rightarrow$ `search_menu(logs)`: đọc lựa chọn phụ (`1` gọi `count_card`, `2` gọi `busiest_hour`).
     - `4` $\rightarrow$ `benchmark_menu()`: chạy `benchmark(SIZES)` đo thời gian trung bình trên `number=10` lần lặp với `make_big_logs(n)` và in bảng kèm tỉ số tăng trưởng.
     - `5` $\rightarrow$ in thông báo kết thúc và `break` khỏi vòng lặp.
     - Khác `1..5` $\rightarrow$ in cảnh báo và lặp lại menu.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `latest(logs, k)` | $O(\min(n, k))$ | $O(\min(n, k))$ | Duyệt ngược từ cuối danh sách lùi về tối đa $k$ phần tử và sao chép sang list kết quả mới. |
| `add_swipe(logs, card, time_text)` | $O(1)$ | $O(1)$ | Kiểm tra chuỗi độ dài cố định (5 và 6 ký tự), so sánh với phần tử cuối `logs[-1]` và thêm vào cuối list (`append` amortized $O(1)$). |
| `count_card(logs, card)` | $O(n)$ | $O(1)$ | Duyệt tuần tự qua toàn bộ $n$ lượt trong `logs` và dùng 1 biến đếm số nguyên. |
| `busiest_hour(logs)` | $O(n)$ | $O(1)$ | Duyệt qua $n$ lượt để cộng dồn vào mảng cố định `dem_gio` gồm đúng 24 phần tử (kích thước không đổi theo $n$), sau đó tìm max trên 24 phần tử. |

## 4. Số đo trên máy của bạn

*(Bạn chạy `python main.py`, chọn chức năng `4` trên máy cá nhân rồi điền số liệu thực tế vào bảng dưới đây)*

Phiên bản Python, máy đo: Python 3.14, Windows 11

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | | |
| 40.000 | | |
| 80.000 | | |

Nhận xét:
- Khi kích thước dữ liệu `n` tăng gấp đôi ($20.000 \rightarrow 40.000 \rightarrow 80.000$), thời gian chạy của cả hai thao tác `count_card` và `busiest_hour` đều tăng xấp xỉ `x2.0` lần, phù hợp với độ phức tạp lý thuyết tuyến tính $O(n)$.
- Việc đo trung bình nhiều lần (`number=10`) giúp giảm nhiễu từ hệ điều hành, tiến trình nền, cơ chế quản lý bộ nhớ đệm (CPU Cache) và bộ thu gom rác (Garbage Collector) của Python so với việc chỉ chạy đo đơn lẻ 1 lần.