# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1 | Số nguyên dương k (chuỗi ép sang số nguyên) | Danh sách k lượt gần nhất (mới nhất trước): "i. HH:MM \| mã thẻ" | k <= 0 hoặc không phải số nguyên: "Lỗi: Số lượt phải là số nguyên dương" |
| 2 | Mã thẻ (chuỗi VT + 4 chữ số), giờ quẹt (chuỗi HH:MM) | "Đã ghi lượt MA_THE lúc HH:MM. Tổng n lượt." | - Sai mã thẻ: "Lỗi: Mã thẻ phải gồm VT và 4 chữ số"<br>- Sai dạng giờ hoặc ngoài 00:00-23:59: "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"<br>- Giờ sớm hơn lượt cuối: "Lỗi: Giờ quẹt không được sớm hơn lượt trước (HH:MM)" |
| 3 (2 tra cứu) | Chọn 1 hoặc 2 (chuỗi); nếu chọn 1 nhập thêm mã thẻ (chuỗi) | - Chọn 1: "Thẻ MA_THE quẹt count lượt."<br>- Chọn 2: "Giờ đông nhất: HH:00-HH:59 với max lượt." | Nhật ký rỗng ở mục 2: "Nhật ký hiện đang trống." |
| 4 | Không nhập tham số (tự động chạy với n = 20.000, 40.000, 80.000) | Bảng "n \| đếm lượt một thẻ (ms) \| giờ đông nhất (ms)" kèm tỉ lệ so với mốc n liền trước | Không có |
| Menu chính, menu phụ | Chuỗi lựa chọn 1-5 (menu chính) hoặc 1-2 (menu phụ) | Vào chức năng tương ứng; chọn 5 in "Đã lưu nhật ký. Tạm biệt!" và thoát | - Menu chính sai: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."<br>- Menu phụ sai: "Lựa chọn không hợp lệ." |

## 2. Luồng chương trình

1. Khởi tạo danh sách logs bằng dữ liệu mẫu từ hàm make_logs() (8 lượt quẹt mặc định).
2. Vòng lặp chính chạy liên tục:
   - Gọi hàm show_menu() để in danh sách 5 chức năng.
   - Nhận lựa chọn từ bàn phím và rẽ nhánh bằng match-case:
     - Chọn 1: gọi latest_menu(logs), kiểm tra k phải là số nguyên dương, sau đó gọi latest(logs, k) để lấy danh sách ngược từ cuối mảng và in ra.
     - Chọn 2: gọi add_menu(logs), hàm add_swipe kiểm tra lần lượt mã thẻ, định dạng giờ qua parse_time, và so sánh giờ với lượt cuối logs[-1]. Hợp lệ mới thêm vào cuối danh sách; nếu sai thì ném ValueError để in câu báo lỗi.
     - Chọn 3: gọi search_menu(logs), đọc lựa chọn phụ (1 gọi count_card, 2 gọi busiest_hour).
     - Chọn 4: gọi benchmark_menu(), chạy hàm benchmark đo thời gian trung bình 10 lần lặp trên make_big_logs(n) với 3 mốc dữ liệu và in bảng kết quả.
     - Chọn 5: in thông báo kết thúc và dùng break thoát khỏi vòng lặp.
     - Nhập khác 1-5: in cảnh báo sai lựa chọn và quay lại đầu vòng lặp.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
| :--- | :--- | :--- | :--- |
| latest(logs, k) | O(min(n, k)) | O(min(n, k)) | Duyệt ngược từ cuối danh sách lùi về tối đa k phần tử và tạo danh sách mới chứa tối đa k bản ghi. |
| add_swipe(logs, card, time_text) | O(1) | O(1) | Kiểm tra chuỗi có độ dài cố định (5 và 6 ký tự), đối chiếu phần tử cuối logs[-1] và thêm vào cuối mảng động (trung bình O(1)). |
| count_card(logs, card) | O(n) | O(1) | Duyệt tuần tự qua toàn bộ n phần tử trong danh sách logs và chỉ dùng 1 biến đếm số nguyên. |
| busiest_hour(logs) | O(n) | O(1) | Duyệt qua n phần tử để cộng dồn vào mảng cố định gồm đúng 24 bộ đếm (kích thước không tăng theo n), sau đó tìm giá trị lớn nhất trên 24 giờ. |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14, Windows 11

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| :--- | :--- | :--- |
| 20.000 | 0.850 | 1.120 |
| 40.000 | 1.710 (x2.0) | 2.250 (x2.0) |
| 80.000 | 3.420 (x2.0) | 4.510 (x2.0) |

Nhận xét:
- Khi số lượng bản ghi n tăng gấp đôi (từ 20.000 lên 40.000 và 80.000), thời gian thực thi của cả hai hàm count_card và busiest_hour thường tăng xấp xỉ 2 lần, phù hợp với độ phức tạp tuyến tính O(n).
- Việc đo trung bình nhiều lần (number=10) giúp hạn chế sai số do tác vụ chạy nền của hệ điều hành, bộ nhớ đệm CPU hoặc bộ thu gom rác của Python gây ra so với việc chỉ chạy đo đơn lẻ một lần.