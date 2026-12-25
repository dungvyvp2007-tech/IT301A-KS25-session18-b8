"""Hàng chờ xử lý yêu cầu hoàn hàng của Lazada: hai giải pháp xếp ưu tiên nhiều tiêu chí, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_queue():
    """Có sẵn. Dữ liệu mẫu: list (mã, khách VIP, số ngày chờ, giá trị đơn nghìn đồng) theo thứ tự gửi yêu cầu."""
    return [("RT1001", False, 5, 450), ("RT1002", True, 2, 1200), ("RT1003", False, 5, 980),
            ("RT1004", True, 2, 1200), ("RT1005", False, 7, 150), ("RT1006", True, 4, 300)]


def comes_first(x, y):
    """True nếu yêu cầu x đứng trước hoặc ngang y: VIP trước, chờ lâu trước, giá trị lớn trước, mã nhỏ trước.

    So từng tiêu chí bằng if, không dựng tuple khóa.
    """
    if x[1] != y[1]:
        return x[1]
    if x[2] != y[2]:
        return x[2] > y[2]
    if x[3] != y[3]:
        return x[3] > y[3]
    return x[0] <= y[0]


def rank_v1(queue):
    """Giải pháp 1: Merge sort tự viết dùng comes_first; trả list MỚI theo thứ tự ưu tiên, không sửa queue."""
    if len(queue) <= 1:
        return queue.copy()
    mid = len(queue) // 2
    left = rank_v1(queue[:mid])
    right = rank_v1(queue[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Khi mọi trường bằng nhau, lấy bên trái trước để giữ thứ tự gửi.
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def rank_v2(queue):
    """Giải pháp 2: cùng kết quả với rank_v1 bằng một lần sorted với khóa tuple (không dùng reverse)."""
    return sorted(queue, key=lambda r: (not r[1], -r[2], -r[3], r[0]))


def choose(which):
    """Trả hàm xếp của giải pháp which ("1" hoặc "2")."""
    which = which.strip()
    if which == "1":
        return rank_v1
    if which == "2":
        return rank_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def _read_number(text, low, high, message):
    """Đọc số nguyên trong khoảng cho phép và báo lỗi theo trường nhập."""
    text = text.strip()
    if not text.isdecimal():
        raise ValueError(message)
    digits = text.lstrip("0") or "0"
    if len(digits) > len(str(high)) or not low <= int(digits) <= high:
        raise ValueError(message)
    return int(digits)


def add_request(queue, code, vip_text, days_text, value_text):
    """Thêm yêu cầu vào cuối; trả mã. Kiểm tra theo thứ tự: mã (RT và 4 chữ số), trùng mã, VIP (c/k), số ngày (0-60), giá trị (1-100000)."""
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("RT") or not code[2:].isdecimal():
        raise ValueError("Mã yêu cầu phải có dạng RT và 4 chữ số")
    if any(row[0] == code for row in queue):
        raise ValueError(f"Mã yêu cầu đã có: {code}")
    vip = vip_text.strip().lower()
    if vip not in ("c", "k"):
        raise ValueError("Khách VIP phải nhập c hoặc k")
    days = _read_number(days_text, 0, 60, "Số ngày chờ phải từ 0 đến 60")
    value = _read_number(value_text, 1, 100000, "Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)")
    queue.append((code, vip == "c", days, value))
    return code


def process(queue, k_text, rank):
    """Xử lý k yêu cầu đầu theo thứ tự ưu tiên (rank là rank_v1 hoặc rank_v2): xóa khỏi queue, trả list đã xử lý.

    Các yêu cầu còn lại giữ thứ tự gửi.
    """
    if not queue:
        raise ValueError("Không còn yêu cầu nào")
    n = len(queue)
    k = _read_number(k_text, 1, n, f"Số yêu cầu phải từ 1 đến {n}")
    selected = rank(queue)[:k]
    codes = {row[0] for row in selected}
    # Lọc trên hàng gốc để các yêu cầu còn lại vẫn theo thứ tự gửi.
    queue[:] = [row for row in queue if row[0] not in codes]
    return selected


def make_fake_queue(rng, count):
    """Có sẵn. Hàng chờ giả count yêu cầu."""
    return [("RT%06d" % k, rng.random() < 0.2, rng.randint(0, 30), rng.randint(1, 50) * 50) for k in range(count)]


def benchmark(sizes=(5000, 10000, 20000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): xếp hàng chờ giả n yêu cầu (hạt giống 8)."""
    rng = random.Random(8)
    results = []
    for n in sizes:
        queue = make_fake_queue(rng, n)
        first = timeit.timeit(lambda: rank_v1(queue), number=1)
        second = timeit.timeit(lambda: rank_v2(queue), number=1)
        results.append((n, first * 1000, second * 1000))
    return results
