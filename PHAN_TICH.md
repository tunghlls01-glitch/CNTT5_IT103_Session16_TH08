# Phân tích và thiết kế: tài xế gần nhất Ahamove

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| Tìm k tài xế | List tài xế và k dạng chuỗi | List mới `[mã, mét]`, gần trước; cùng mét theo mã | k sai báo `Số tài xế phải từ 1 đến <m>`; list gốc không đổi |
| Thêm tài xế | List, mã, khoảng cách dạng chuỗi | Thêm `[mã chuẩn hóa, mét]` vào cuối, trả mã | Mã sai, mã trùng hoặc khoảng cách ngoài 0–20.000 báo đúng lỗi đề |
| Chọn giải pháp | 1 hoặc 2 | Đổi cách tìm; giữ nguyên tài xế | Lựa chọn khác báo `Giải pháp phải là 1 hoặc 2` |
| Đo | n = 1.000, 2.000, 4.000; k = 5 | Bảng thời gian hai giải pháp | Cả hai chạy trên dữ liệu cùng seed 8 |
| Thoát | 5 | In `Tạm biệt!` | Lựa chọn menu sai báo lỗi rồi tiếp tục |

Mã được trim và viết hoa, phải có `AH` cùng ba chữ số. Khoảng cách được trim, phải là số nguyên trong đoạn 0–20.000. k phải là số nguyên từ 1 đến `min(10, số tài xế)`.

## 2. Hai giải pháp

### Giải pháp 1: selection sort toàn bộ

Tạo bản sao rồi tìm phần tử nhỏ nhất trong phần còn lại cho từng vị trí. Khóa so sánh là `(khoảng cách, mã)`. Sau khi xếp toàn bộ, lấy k tài xế đầu.

```text
sao chép list
với mỗi vị trí đầu:
    tìm tài xế nhỏ nhất trong phần chưa xếp
    đổi tài xế nhỏ nhất lên vị trí đầu
trả k tài xế đầu
```

### Giải pháp 2: selection một phần

Tạo bản sao và chỉ chọn k vị trí đầu bằng cùng khóa `(khoảng cách, mã)`. Phần còn lại không được xếp, nên cách này tiết kiệm so sánh khi k nhỏ.

```text
sao chép list
lặp k lượt:
    tìm tài xế nhỏ nhất trong phần chưa xếp
    đổi lên vị trí hiện tại
trả k tài xế đầu
```

Hai giải pháp không sửa list gốc và trả bản sao của các dòng kết quả. Cùng khoảng cách thì mã nhỏ hơn đứng trước.

## 3. Chạy tay với sáu tài xế và k = 3

List ban đầu:

```text
AH201:1800, AH202:650, AH203:3200, AH204:650, AH205:120, AH206:940
```

| Lượt | Giải pháp 1: list sau lượt | Giải pháp 2: list sau lượt |
|---:|---|---|
| 1 | AH205:120, AH202:650, AH203:3200, AH204:650, AH201:1800, AH206:940 | AH205:120, AH202:650, AH203:3200, AH204:650, AH201:1800, AH206:940 |
| 2 | AH205:120, AH202:650, AH203:3200, AH204:650, AH201:1800, AH206:940 | AH205:120, AH202:650, AH203:3200, AH204:650, AH201:1800, AH206:940 |
| 3 | AH205:120, AH202:650, AH204:650, AH203:3200, AH201:1800, AH206:940 | AH205:120, AH202:650, AH204:650, AH203:3200, AH201:1800, AH206:940 |
| 4 | AH205:120, AH202:650, AH204:650, AH206:940, AH201:1800, AH203:3200 | Dừng; trả ba đầu |
| 5 | AH205:120, AH202:650, AH204:650, AH206:940, AH201:1800, AH203:3200 | — |

Ở lượt 2, AH202 thắng AH204 khi khoảng cách bằng nhau vì mã nhỏ hơn. Giải pháp 1 dùng 5 + 4 + 3 + 2 + 1 = 15 so sánh. Giải pháp 2 dùng 5 + 4 + 3 = 12 so sánh. Cả hai trả AH205, AH202, AH204.

## 4. Số phép so sánh theo n và k

- Giải pháp 1: selection sort toàn bộ dùng `(n-1) + ... + 1 = n(n-1)/2` so sánh.
- Giải pháp 2: chọn k vị trí đầu dùng `(n-1) + ... + (n-k) = kn - k(k+1)/2` so sánh.

Với k = 5:

| n | Giải pháp 1 | Giải pháp 2 |
|---:|---:|---:|
| 1.000 | 499.500 | 4.985 |
| 2.000 | 1.999.000 | 9.985 |
| 4.000 | 7.998.000 | 19.985 |

## 5. So sánh và số đo

Đo bằng `timeit` trên dữ liệu ngẫu nhiên seed 8, Python 3.15.0b1, Windows x64.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 1.000 | 69,2 | 0,6 |
| 2.000 | 300,2 | 1,3 |
| 4.000 | 1246,4 | 3,0 |

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n²) | O(nk); khi k nhỏ gần O(n) |
| Bộ nhớ phụ | O(n) do bản sao | O(n) do bản sao |
| Số phép so sánh | Luôn n(n-1)/2 | kn - k(k+1)/2 |
| Dễ đọc, bảo trì | Dễ hiểu, xếp toàn list | Dễ hiểu, cùng cách chọn min nhưng dừng sớm |
| Phù hợp bối cảnh | Hợp khi cần toàn bộ thứ tự | Hợp khi chỉ cần k nhỏ trên list lớn |

## 6. Lựa chọn

Menu bắt đầu với giải pháp 2. Khi k = 5, giải pháp này chỉ chọn năm vị trí đầu và nhanh hơn rõ rệt. Nếu k gần n hoặc cần nhiều truy vấn k khác nhau trên cùng danh sách, giải pháp 1 có thể hợp hơn vì đã xếp toàn bộ danh sách. Kiểm tra `python kiem_tra.py` đạt 5/5 mục, gồm 50.000 tài xế với k = 5 trong giới hạn một giây.
