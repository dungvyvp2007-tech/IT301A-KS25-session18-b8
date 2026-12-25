# Hàng chờ xử lý yêu cầu hoàn hàng Lazada

## 1. Đầu vào và đầu ra

Hàng chờ lưu theo thứ tự gửi. Mỗi yêu cầu là một tuple gồm mã (str), trạng thái VIP (bool), số ngày chờ (int) và giá trị tính bằng nghìn đồng (int).

| Chức năng | Dữ liệu nhập | Kết quả | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem | Không nhập thêm | In danh sách mới theo ưu tiên, giữ nguyên hàng gốc | Hàng trống hiện `Không còn yêu cầu nào`. Nếu bằng ba tiêu chí đầu thì mã nhỏ hơn đứng trước. |
| 2. Thêm | Mã, VIP, số ngày, giá trị đều nhập dạng str | Nối yêu cầu hợp lệ vào cuối và in `Đã thêm RT1007` | Kiểm tra theo bảng bên dưới. Gặp lỗi thì dừng thêm, giữ nguyên dữ liệu. |
| 3. Xử lý | k nhập dạng str | In `Đã xử lý:`, k yêu cầu theo ưu tiên và `Còn <n> yêu cầu` | Khi rỗng báo `Lỗi: Không còn yêu cầu nào`. Nếu còn n yêu cầu và k sai, báo `Lỗi: Số yêu cầu phải từ 1 đến <n>`. |
| 4. Đổi giải pháp | "1" hoặc "2" (str) | In `Đang dùng giải pháp 1` hoặc `Đang dùng giải pháp 2` | Chọn sai báo `Lỗi: Giải pháp phải là 1 hoặc 2` và giữ cách xếp hiện tại. |
| 5. Đo | Các kích thước 5.000, 10.000, 20.000 (int) | In thời gian hai giải pháp theo ms | Dùng dữ liệu giả riêng để không ảnh hưởng hàng đang xử lý. |
| 6. Thoát | Chuỗi "6" | In `Tạm biệt!` rồi kết thúc | Ngoài 1–6 hiện `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Thứ tự kiểm tra khi thêm yêu cầu

| Bước | Điều kiện | Thông báo khi sai |
|---|---|---|
| 1 | Bỏ khoảng trắng hai đầu, viết hoa, kiểm tra RT và bốn chữ số | Lỗi: Mã yêu cầu phải có dạng RT và 4 chữ số |
| 2 | Mã chưa có trong hàng | Lỗi: Mã yêu cầu đã có: RT1001 |
| 3 | VIP là c hoặc k sau chuẩn hóa | Lỗi: Khách VIP phải nhập c hoặc k |
| 4 | Ngày chờ nguyên trong [0, 60] | Lỗi: Số ngày chờ phải từ 0 đến 60 |
| 5 | Giá trị nguyên trong [1, 100000] | Lỗi: Giá trị đơn phải từ 1 đến 100000 (nghìn đồng) |

## 2. Luồng chương trình

1. Tạo hàng mẫu và chọn giải pháp 1. Lặp menu chính.
2. Khi xem, gọi hàm xếp hiện tại rồi in kết quả. Khi thêm, chỉ nối vào hàng sau khi kiểm tra đủ năm điều kiện.
3. Khi xử lý, kiểm tra hàng trống trước k. Lấy k phần tử đầu từ bản đã xếp, tạo tập mã đã xử lý rồi duyệt hàng gốc để giữ lại các mã còn lại theo thứ tự gửi.
4. Khi đổi giải pháp, chỉ thay hàm xếp. Khi đo, tạo hàng giả rồi tính thời gian hai hàm trên cùng đầu vào.
5. Nếu nhập sai, in lỗi và quay lại menu. Chọn 6 để thoát.

Ví dụ xử lý hai yêu cầu đầu của hàng mẫu sẽ lấy RT1006 và RT1002. Hàng còn lại theo thứ tự gửi là RT1001, RT1003, RT1004, RT1005. Khi xem ưu tiên, RT1004 đứng đầu vì là yêu cầu VIP duy nhất còn lại.

## 3. Hai giải pháp

### Giải pháp 1 – Merge sort

Chia hàng thành hai nửa, xếp từng nửa rồi trộn bằng `comes_first`. Mỗi lần so, tiêu chí đầu tiên khác nhau quyết định kết quả. Nếu mã cũng bằng nhau thì lấy bên trái trước để giữ tính ổn định.

```text
comes_first(x, y):
    nếu trạng thái VIP khác nhau thì trả x là VIP
    nếu ngày chờ khác nhau thì trả x.ngày > y.ngày
    nếu giá trị khác nhau thì trả x.giá_trị > y.giá_trị
    trả x.mã <= y.mã

rank_v1(hàng):
    nếu độ dài dưới 2 thì trả bản sao
    trái = rank_v1(nửa đầu)
    phải = rank_v1(nửa sau)
    khi cả hai nửa còn phần tử:
        nếu comes_first(đầu trái, đầu phải) thì lấy bên trái
        ngược lại lấy bên phải
        đưa phần tử vừa lấy vào kết quả và tiến chỉ số tương ứng
    nối phần dư và trả kết quả
```

Sơ đồ trộn dùng phần số của mã yêu cầu.

```text
[1001, 1002, 1003]                 [1004, 1005, 1006]
[1001] + [1002, 1003]              [1004] + [1006, 1005]
         ↓                                  ↓
[1002, 1003, 1001]                 [1006, 1004, 1005]
                  ↘               ↙
          [1006, 1002, 1004, 1005, 1003, 1001]
```

### Giải pháp 2 – Một lần sorted với khóa tuple

```text
khóa(r) = (not r[1], -r[2], -r[3], r[0])
rank_v2(hàng) = sorted(hàng, key=khóa)
```

Với VIP, `not True` là False, đứng trước True khi xếp tăng. Đổi dấu ngày chờ và giá trị đưa số lớn lên trước. Giữ nguyên mã để mã nhỏ đứng trước khi ba trường đầu bằng nhau.

| Hạng | Mã | Khóa xếp tăng |
|---:|---|---|
| 1 | RT1006 | (False, -4, -300, RT1006) |
| 2 | RT1002 | (False, -2, -1200, RT1002) |
| 3 | RT1004 | (False, -2, -1200, RT1004) |
| 4 | RT1005 | (True, -7, -150, RT1005) |
| 5 | RT1003 | (True, -5, -980, RT1003) |
| 6 | RT1001 | (True, -5, -450, RT1001) |

Hai cách cho cùng kết quả trên sáu yêu cầu mẫu và 200 hàng ngẫu nhiên trong bộ kiểm tra.

## 4. So sánh và số đo

Đo bằng chức năng 5 trên Python 3.14.5, Windows 10, CPU Intel64 Family 6 Model 142. Dùng `random.Random(8)` và tạo hàng giả trước khi tính giờ. Mỗi hàm xếp một lần bằng `timeit` cho từng kích thước.

| n | Merge sort (ms) | sorted (ms) |
|---:|---:|---:|
| 5.000 | 34,7 | 3,3 |
| 10.000 | 105,4 | 7,6 |
| 20.000 | 158,3 | 22,7 |

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n log n), 158,3 ms cho 20.000 yêu cầu | O(n log n) trong trường hợp xấu nhất, 22,7 ms cho cùng dữ liệu |
| Bộ nhớ phụ | O(n) cho các nửa và kết quả trộn, ngăn xếp O(log n) | O(n) cho danh sách mới, khóa và vùng nhớ sắp xếp |
| Dễ đọc | Có thể đọc từng điều kiện ưu tiên riêng | Khóa ngắn, cần hiểu phép phủ định và đổi dấu |
| Bảo trì khi thêm luật | Dễ thêm điều kiện phụ thuộc đồng thời vào hai yêu cầu | Dễ thêm một trường độc lập vào tuple |
| Phù hợp bối cảnh | Dùng để kiểm chứng và thử quy tắc so sánh phức tạp | Phù hợp khi thường xuyên xem và xử lý hàng lớn |

Trong CPython, phần lớn công việc của `sorted` chạy trong mã C và hàm tạo khóa chỉ chạy một lần trên mỗi yêu cầu. Merge sort tự viết thực hiện các vòng lặp và gọi hàm so sánh nhiều lần trong Python. Hai cách cùng bậc độ phức tạp nhưng chi phí mỗi bước khác nhau.

## 5. Lựa chọn

Đề xuất giải pháp 2 cho ca làm việc thực tế vì quy tắc hiện tại biểu diễn gọn bằng bốn trường và thời gian xếp 20.000 yêu cầu nhanh hơn khoảng 7 lần trong lần đo này. Chương trình vẫn bắt đầu bằng giải pháp 1 theo đề và cho phép đổi qua mục 4.
