# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (xem hàng đợi) | không nhập | in từng dòng MÃ \| SĐT \| TIỀN và dòng Đang chờ: n yêu cầu | rỗng in Đang chờ: 0 yêu cầu |
| 2 (gửi yêu cầu) | SĐT (str), số tiền (str) | Đã nhận MÃ: TIỀN. | sai SĐT báo Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; sai tiền báo Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000 |
| 3 (xử lý) | số k (str) | in từng dòng Đã xử lý MÃ: TIỀN | k <= 0 báo Lỗi: Số yêu cầu phải là số nguyên dương, hàng trống báo Lỗi: Không có yêu cầu đang chờ, k > n thì xử lý hết |
| 4 (đo) | không nhập | bảng thời gian của 3 cách (20k, 40k, 80k) và bộ nhớ 80k phần tử | không có |
| Menu | số 1 đến 5 (str) | chạy đúng chức năng, bấm 5 để thoát | nhập sai báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

Vào chương trình thì tạo sẵn hàng đợi mẫu 4 yêu cầu bằng `make_queue()`. Lặp menu 1 đến 5, chọn chức năng nào gọi hàm chức năng đó, có lỗi `ValueError` thì in Lỗi rồi quay lại menu. Bấm 5 thì in câu cảm ơn rồi thoát.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(n) (phải dời cả mảng về trái) | O(n^2) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n) |

Phiên bản Python, máy đo: Python 3.14, máy Windows

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 123.3 | 2.2 | 0.4 |
| 40.000 | 287.9 (x2.3) | 3.4 (x1.5) | 1.8 (x4.3) |
| 80.000 | 662.4 (x2.3) | 7.9 (x2.3) | 2.1 (x1.2) |

Nhận xét: với `list.pop(0)` chạy chậm hơn rất nhiều (tới hơn 660 ms ở 80.000 phần tử) so với `LinkedQueue` (~7.9 ms) và `deque` (~2.1 ms). Khi n tăng gấp đôi, `LinkedQueue` và `deque` tăng loanh quanh 2 lần (khớp O(n)), còn `list.pop(0)` ở đoạn n nhỏ vẫn bị ảnh hưởng cache nhưng càng lớn càng tụt xa.

## 4. Bộ nhớ

Đo trên máy với 80.000 phần tử: `list` tốn `640056` byte, `deque` tốn `660760` byte (tốn hơn khoảng 20 KB, chênh lệch rất nhỏ).

So sánh `LinkedQueue` tự cài với `deque`:
- Tốc độ: `deque` viết bằng C nên nhanh hơn `LinkedQueue` viết bằng Python khoảng 3-4 lần.
- Bộ nhớ: `LinkedQueue` phải tạo thêm object `Node` cho mỗi phần tử nên tốn bộ nhớ hơn `deque` nhiều.
- Bảo trì: `deque` có sẵn trong thư viện chuẩn Python, ít lỗi và không cần tự viết hay sửa code quản lý con trỏ.

## 5. Kết luận

Hệ thống hàng đợi thanh toán của MoMo nên dùng `collections.deque` vì lấy đầu hàng cực nhanh (O(1)), bộ nhớ gọn gần bằng `list` và không mất công tự bảo trì như `LinkedQueue`.
