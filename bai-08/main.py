"""Chương trình menu dòng lệnh hàng chờ hoàn hàng Lazada. Chạy: python main.py"""
from hoan_hang import make_queue, choose, add_request, process, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - YÊU CẦU HOÀN HÀNG =====")
    print("1. Xem hàng chờ theo ưu tiên")
    print("2. Thêm yêu cầu")
    print("3. Xử lý k yêu cầu")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. RT1006 | VIP | chờ 4 ngày | 300k"."""
    for k, (code, vip, days, value) in enumerate(rows, 1):
        print("%d. %s | %s | chờ %d ngày | %dk" % (k, code, "VIP" if vip else "thường", days, value))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 1; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    rank = choose("1")
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                if not queue:
                    print("Không còn yêu cầu nào")
                else:
                    show_rows(rank(queue))
            elif choice == "2":
                code = input("Mã yêu cầu: ")
                vip = input("Khách VIP (c/k): ")
                days = input("Số ngày chờ: ")
                value = input("Giá trị đơn (nghìn đồng): ")
                added = add_request(queue, code, vip, days, value)
                print(f"Đã thêm {added}")
            elif choice == "3":
                selected = process(queue, input("Số yêu cầu cần xử lý: "), rank)
                print("Đã xử lý:")
                show_rows(selected)
                print(f"Còn {len(queue)} yêu cầu")
            elif choice == "4":
                print("1. Merge sort tự viết")
                print("2. sorted với khóa tuple")
                which = input("Chọn giải pháp (1-2): ").strip()
                rank = choose(which)
                print(f"Đang dùng giải pháp {which}")
            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, first, second in benchmark():
                    print(f"{n} | {first:.1f} | {second:.1f}")
            elif choice == "6":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
