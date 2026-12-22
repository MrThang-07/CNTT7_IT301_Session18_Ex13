# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

Quy ước: n là số chuyến. Giờ đến có dạng `"HH:MM"` đủ hai chữ số, nên so sánh chuỗi cũng là so sánh thời gian. Cặp (i, j) với i < j **vượt nhau** khi `arrivals[i] > arrivals[j]` (hẳn; bằng nhau không tính).

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `arrivals`: list các chuỗi `"HH:MM"` theo thứ tự xuất bến | `int`: số cặp vượt nhau, ví dụ sáu chuyến ở đề trả `6` | Bẫy 1 (cùng giờ) `["11:40","12:05","12:05","13:00"]` -> `0`; bẫy 2 (đảo ngược) 13:00, 12:00, 11:00, 10:00 -> `6`; bẫy 3: `[]` và `["09:00"]` -> `0`; bẫy 4: không sửa `arrivals` |
| `count_overtakes_v2` | như trên | như trên (cùng kết quả với v1 trên mọi đầu vào) | như trên; thêm: sao chép list con khi chia nên không sửa `arrivals` |
| `overtake_report` | như trên | `str`: `Số cặp chuyến vượt nhau: <số cặp> trên <n(n-1)/2> cặp`, ví dụ `Số cặp chuyến vượt nhau: 6 trên 15 cặp` | `[]` -> `Không có chuyến`; một chuyến, hoặc không có cặp nào (kể cả bẫy 1) -> `Không có cặp chuyến nào vượt nhau`; bẫy 5: 20.000 chuyến xong trong khoảng 45 ms |

Thứ tự kiểm tra của báo cáo: rỗng, rồi số cặp bằng 0, rồi dòng đầy đủ.

## 2. Giải pháp 1: vét cạn

**Ý tưởng.** Xét lần lượt mọi cặp (i, j) với i < j và so sánh giờ đến; cặp nào có giờ đến của i muộn hơn hẳn giờ đến của j thì đếm. Đây là đúng định nghĩa của đề.

**Minh họa** (sáu chuyến, đánh số 1 đến 6: 11:40, 12:05, 11:55, 12:30, 12:05, 11:50): các cặp vượt nhau là (2,3), (2,6), (3,6), (4,5), (4,6), (5,6): 6 cặp trên 15 cặp. Cặp (2,5) cùng 12:05 nên không tính.

**Giải thuật.**

- B1: `pairs = 0`.
- B2: với i từ 0 đến n - 1:
- B3: với j từ i + 1 đến n - 1: nếu `arrivals[i] > arrivals[j]` thì `pairs += 1`.
- B4: trả `pairs`.

## 3. Giải pháp 2: merge sort kèm đếm

**Ý tưởng.** Chia list làm hai nửa, đếm cặp trong từng nửa bằng đệ quy, rồi đếm các cặp có chuyến i ở nửa trái và chuyến j ở nửa phải ngay lúc trộn hai nửa đã xếp tăng dần. Khi lấy một phần tử bên phải trước, mọi phần tử còn lại của nửa trái đều lớn hơn nó, nên cùng nó tạo ra đúng `len(left) - i` cặp, đếm một lần thay vì từng cặp. Bằng nhau thì lấy bên trái trước nên không bị tính.

**Giải thuật** `merge_and_count(items)` trả (list đã xếp, số cặp):

- B1: nếu `len(items) <= 1`: trả (bản sao của items, 0).
- B2: `middle = len(items) // 2`; chia thành nửa trái và nửa phải, gọi đệ quy cho mỗi nửa, được (left, left_pairs), (right, right_pairs).
- B3: `pairs = left_pairs + right_pairs`; `i = j = 0`; `merged = []`.
- B4: khi cả hai nửa còn phần tử: nếu `right[j] < left[i]` thì thêm `right[j]` vào merged, `pairs += len(left) - i`, `j += 1`; ngược lại (kể cả bằng nhau) thêm `left[i]`, `i += 1`.
- B5: nối phần còn lại của left và right vào merged; trả (merged, pairs).

`count_overtakes_v2(arrivals)` trả phần tử thứ hai của `merge_and_count(arrivals)`.

## 4. Số phép so sánh và số đo

**Công thức.** Giải pháp 1 luôn so sánh đúng n(n - 1)/2 lần, vì xét mọi cặp. Giải pháp 2: mỗi mức trộn so sánh tối đa n lần, có khoảng log₂ n mức, nên số phép so sánh nằm giữa (n/2)·log₂ n và n·log₂ n - n + 1 (n là lũy thừa của 2; n khác thì xấp xỉ).

**Kiểm chứng bằng biến đếm** (`do_so_sanh.py`: bọc mỗi chuỗi trong lớp con của `str` đếm số lần gọi `>`, `<`, rồi chạy đúng hai hàm của bài). Dữ liệu: n giờ đến ngẫu nhiên, `random.Random(13)`.

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.731 | 26,0 | 1,5 |
| 2.000 | 1.999.000 | 19.470 | 106,1 | 3,4 |
| 4.000 | 7.998.000 | 42.827 | 429,2 | 7,3 |

Đếm của giải pháp 1 đúng bằng n(n - 1)/2. Đếm của giải pháp 2 nằm trong khoảng công thức: với n = 4.000, từ khoảng 23.900 đến 43.900. Sáu chuyến ở đề: giải pháp 1 là 15 phép so sánh, giải pháp 2 là 9 phép.

Với 20.000 chuyến (hạt giống 13): giải pháp 2 khoảng 45 ms; giải pháp 1 khoảng 12 giây (đo một lần), nhiều hơn rất xa 2 giây.

Phiên bản Python, máy đo: Python 3.13.18, Linux x86_64, Intel Xeon 2.30GHz, 2 nhân (máy ảo trên đám mây). Thời gian là lần nhanh nhất trong 3 lần đo bằng `timeit`; thời gian có dao động giữa các lần chạy, số phép so sánh thì cố định.

Nhận xét: n tăng gấp đôi thì giải pháp 1 tăng khoảng 4 lần số phép so sánh (O(n²)), giải pháp 2 chỉ hơn gấp đôi một chút (O(n log n)). Thời gian đo của giải pháp 1 ở đây hơi dao động vì là máy ảo.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²) trong mọi trường hợp | O(n log n) trong mọi trường hợp |
| Bộ nhớ phụ (Big-O) | O(1) | O(n) (các list con khi trộn) |
| Kết quả đo | n = 4.000: 7.998.000 phép, 429 ms; n = 20.000: khoảng 12 s | n = 4.000: 42.827 phép, 7 ms; n = 20.000: khoảng 45 ms |
| Dễ đọc, dễ bảo trì | Rất dễ: hai vòng for, đúng định nghĩa, khó sai | Khó hơn: đệ quy và trộn, dễ sai ở điều kiện bằng nhau và ở số cặp `len(left) - i` |
| Phù hợp bối cảnh | Kiểm tra nhanh một tuyến vài chục chuyến (vài trăm phép so sánh, không đáng kể) | Báo cáo tháng tới 20.000 chuyến |

## 6. Lựa chọn và lý do

`overtake_report` dùng **giải pháp 2**. Báo cáo tháng gộp mọi tuyến tới 20.000 chuyến phải xong trong 2 giây; giải pháp 1 cần khoảng 2·10⁸ phép so sánh (khoảng 12 giây khi đo), không đạt, còn giải pháp 2 chỉ khoảng 45 ms. Cái giá là bộ nhớ phụ O(n) và mã khó đọc hơn, chấp nhận được với 20.000 phần tử. Giải pháp 1 vẫn hữu ích để đối chiếu kết quả (test so cả hai) và cho kiểm tra nhanh một tuyến vài chục chuyến.

## 7. Chạy tay ví dụ sáu chuyến

Dữ liệu: 11:40, 12:05, 11:55, 12:30, 12:05, 11:50 (chuyến 1 đến 6).

**Giải pháp 1.** Với từng i, các j > i mà `arrivals[i] > arrivals[j]`:

| i | Giờ của i | Các j vượt nhau | Số cặp |
|---|---|---|---|
| 1 | 11:40 | không có | 0 |
| 2 | 12:05 | 3 (11:55), 6 (11:50); chuyến 5 cùng 12:05 không tính | 2 |
| 3 | 11:55 | 6 (11:50) | 1 |
| 4 | 12:30 | 5 (12:05), 6 (11:50) | 2 |
| 5 | 12:05 | 6 (11:50) | 1 |
| 6 | 11:50 | không có chuyến sau | 0 |

Tổng = 0 + 2 + 1 + 2 + 1 + 0 = **6** (15 phép so sánh).

**Giải pháp 2.** Cây chia (mỗi nút là list lúc chưa xếp; `middle = len // 2`):

```
[11:40, 12:05, 11:55, 12:30, 12:05, 11:50]
├── [11:40, 12:05, 11:55]
│   ├── [11:40]
│   └── [12:05, 11:55]
│       ├── [12:05]
│       └── [11:55]
└── [12:30, 12:05, 11:50]
    ├── [12:30]
    └── [12:05, 11:50]
        ├── [12:05]
        └── [11:50]
```

Trộn từ dưới lên:

| Lần trộn | Trái + phải | Kết quả | Số cặp đếm được | Số phép so sánh |
|---|---|---|---|---|
| 1 | [12:05] + [11:55] | [11:55, 12:05] | 1 (11:55 nhỏ hơn 12:05, còn 1 phần tử bên trái) | 1 |
| 2 | [11:40] + [11:55, 12:05] | [11:40, 11:55, 12:05] | 0 | 1 |
| 3 | [12:05] + [11:50] | [11:50, 12:05] | 1 | 1 |
| 4 | [12:30] + [11:50, 12:05] | [11:50, 12:05, 12:30] | 2 (11:50 và 12:05 đều nhỏ hơn 12:30) | 2 |
| 5 | [11:40, 11:55, 12:05] + [11:50, 12:05, 12:30] | [11:40, 11:50, 11:55, 12:05, 12:05, 12:30] | 2 | 4 |

Chi tiết lần trộn 5: 11:50 so với 11:40 (không nhỏ hơn) lấy 11:40; 11:50 nhỏ hơn 11:55 nên lấy 11:50 và cộng 2 (còn 11:55 và 12:05 bên trái); 12:05 (phải) so với 11:55 (trái) lấy 11:55; 12:05 (phải) so với 12:05 (trái) bằng nhau nên lấy bên trái, không cộng; bên trái hết, nối phần còn lại của bên phải.

Tổng = 1 + 0 + 1 + 2 + 2 = **6**, trùng giải pháp 1; tổng số phép so sánh = 1 + 1 + 1 + 2 + 4 = 9.
