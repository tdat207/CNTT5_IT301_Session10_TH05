"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            for ma, sdt, tien in queue.requests:
                print(f"{ma} | {sdt} | {money(tien)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")
        elif chon == "2":
            sdt = input("Số điện thoại: ")
            tien = input("Số tiền: ")
            try:
                yc = submit(queue, sdt, tien)
                print(f"Đã nhận {yc[0]}: {money(yc[2])}.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "3":
            k_text = input("Số yêu cầu: ")
            try:
                ds = process(queue, k_text)
                for ma, sdt, tien in ds:
                    print(f"Đã xử lý {ma}: {money(tien)}")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "4":
            rows = bench_drain(SIZES)
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, t1, t2, t3 in rows:
                print(f"{n} | {t1:.1f} | {t2:.1f} | {t3:.1f}")
            b_list, b_deque = memory_report(80000)
            print(f"80000 phần tử: list {b_list} byte, deque {b_deque} byte")
        elif chon == "5":
            print("MoMo cảm ơn bạn!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
