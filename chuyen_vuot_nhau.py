"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals.

    Ý tưởng: vét cạn, xét từng cặp (i, j) và so sánh giờ đến. Giờ "HH:MM" có đủ hai chữ số
    nên so sánh chuỗi cũng là so sánh thời gian. Đến cùng giờ (bằng nhau) không tính.
    Độ phức tạp: thời gian O(n^2) (đúng n(n - 1)/2 phép so sánh), bộ nhớ phụ O(1).
    """
    n = len(arrivals)
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arrivals[i] > arrivals[j]:   # chuyến i đến muộn hơn hẳn chuyến j
                pairs += 1
    return pairs


def merge_and_count(items):
    """Sắp xếp trộn list items (không sửa items); trả về (list đã xếp tăng dần, số cặp vượt nhau trong items).

    Ý tưởng: chia đôi, đếm đệ quy từng nửa, rồi trộn. Khi trộn mà lấy phần tử bên phải trước,
    mọi phần tử còn lại bên trái đều lớn hơn nó nên cùng tạo thành cặp vượt nhau.
    Độ phức tạp: thời gian O(n log n), bộ nhớ phụ O(n).
    """
    if len(items) <= 1:
        return list(items), 0
    middle = len(items) // 2
    left, left_pairs = merge_and_count(items[:middle])
    right, right_pairs = merge_and_count(items[middle:])
    merged, pairs = [], left_pairs + right_pairs
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:          # bên phải nhỏ hẳn: lớn hơn nó là left[i:], tất cả đều vượt
            merged.append(right[j])
            pairs += len(left) - i
            j += 1
        else:                           # bên trái nhỏ hơn hoặc bằng: bằng nhau không tính
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, pairs


def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng làm theo cách khác; không sửa arrivals.

    Ý tưởng: đếm nghịch thế bằng merge sort (xem merge_and_count). Không dùng hàm sắp xếp có sẵn của Python.
    Độ phức tạp: thời gian O(n log n), bộ nhớ phụ O(n).
    """
    return merge_and_count(arrivals)[1]


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn.

    Chọn giải pháp 2 (merge sort): báo cáo tháng có tới 20.000 chuyến, giải pháp 1 cần
    khoảng 2 * 10^8 phép so sánh nên không kịp 2 giây. Độ phức tạp O(n log n).
    """
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"
    pairs = count_overtakes_v2(arrivals)
    if pairs == 0:
        return "Không có cặp chuyến nào vượt nhau"
    return f"Số cặp chuyến vượt nhau: {pairs} trên {n * (n - 1) // 2} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
