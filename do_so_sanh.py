"""Đếm số phép so sánh và đo thời gian của hai giải pháp. Chạy: python do_so_sanh.py (không bắt buộc nộp)."""
import platform
import random
import sys
import timeit

from chuyen_vuot_nhau import count_overtakes_v1, count_overtakes_v2

comparisons = 0


class Counted(str):
    """Chuỗi giờ đến; mỗi lần so sánh > hoặc < thì tăng biến đếm (dùng đúng mã của hai giải pháp)."""

    def __gt__(self, other):
        global comparisons
        comparisons += 1
        return str.__gt__(self, other)

    def __lt__(self, other):
        global comparisons
        comparisons += 1
        return str.__lt__(self, other)


def make_data(n):
    """n giờ đến ngẫu nhiên (hạt giống cố định)."""
    rng = random.Random(13)
    return ["%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)) for _ in range(n)]


def count_comparisons(func, data):
    """Số phép so sánh func thực hiện trên data."""
    global comparisons
    comparisons = 0
    result = func([Counted(x) for x in data])
    return comparisons, result


def main():
    print("Python", sys.version.split()[0], platform.platform(), platform.processor())
    print("n | v1 (đếm) | v2 (đếm) | v1 (ms) | v2 (ms) | kết quả")
    for n in (1000, 2000, 4000):
        data = make_data(n)
        c1, r1 = count_comparisons(count_overtakes_v1, data)
        c2, r2 = count_comparisons(count_overtakes_v2, data)
        assert r1 == r2
        t1 = min(timeit.repeat(lambda: count_overtakes_v1(data), number=1, repeat=3)) * 1000
        t2 = min(timeit.repeat(lambda: count_overtakes_v2(data), number=1, repeat=3)) * 1000
        print(f"{n} | {c1} | {c2} | {t1:.1f} | {t2:.1f} | {r1}   (n(n-1)/2 = {n * (n - 1) // 2})")
    sample = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print("Ví dụ 6 chuyến: v1", count_comparisons(count_overtakes_v1, sample), "v2", count_comparisons(count_overtakes_v2, sample))
    data = make_data(20000)
    print("20.000 chuyến: v2 %.1f ms" % (min(timeit.repeat(lambda: count_overtakes_v2(data), number=1, repeat=3)) * 1000))
    print("20.000 chuyến: v1 (đo 1 lần) %.1f s" % (timeit.timeit(lambda: count_overtakes_v1(data), number=1)))


if __name__ == "__main__":
    main()
