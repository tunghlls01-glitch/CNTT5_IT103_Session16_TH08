"""Tìm k tài xế gần nhất cho một đơn giao hàng Ahamove: hai giải pháp cùng kết quả, đo so sánh."""

import random
import timeit


def make_drivers():
    """Có sẵn. Dữ liệu mẫu: list [mã tài xế, khoảng cách tới điểm lấy hàng (mét)]."""
    return [["AH201", 1800], ["AH202", 650], ["AH203", 3200], ["AH204", 650], ["AH205", 120], ["AH206", 940]]


def add_driver(drivers, code, distance_text):
    """Thêm tài xế đang rảnh; mã AH + 3 chữ số, không trùng; khoảng cách nguyên 0 đến 20000; trả mã."""
    code = code.strip().upper()
    if len(code) != 5 or code[:2] != "AH" or not (code[2:].isascii() and code[2:].isdigit()):
        raise ValueError("Mã tài xế phải có dạng AH và 3 chữ số")
    for driver in drivers:
        if driver[0] == code:
            raise ValueError(f"Tài xế đã có: {code}")

    distance_text = distance_text.strip()
    if not (distance_text.isascii() and distance_text.isdigit()):
        raise ValueError("Khoảng cách phải là số nguyên từ 0 đến 20000")
    distance = int(distance_text)
    if not 0 <= distance <= 20000:
        raise ValueError("Khoảng cách phải là số nguyên từ 0 đến 20000")
    drivers.append([code, distance])
    return code


def check_k(drivers, k_text):
    """Có sẵn. k là số nguyên từ 1 đến min(10, số tài xế); trả k."""
    m = min(10, len(drivers))
    t = k_text.strip()
    if not t.isdigit() or not 1 <= int(t) <= m:
        raise ValueError("Số tài xế phải từ 1 đến %d" % m)
    return int(t)


def nearest_v1(drivers, k_text):
    """Selection sort toàn bộ bản chép rồi trả k tài xế đầu; O(n²) thời gian, O(n) bộ nhớ."""
    k = check_k(drivers, k_text)
    working = drivers.copy()
    for start in range(len(working) - 1):
        nearest_index = start
        for index in range(start + 1, len(working)):
            if (working[index][1], working[index][0]) < (working[nearest_index][1], working[nearest_index][0]):
                nearest_index = index
        working[start], working[nearest_index] = working[nearest_index], working[start]
    return [driver[:] for driver in working[:k]]


def nearest_v2(drivers, k_text):
    """Selection một phần đến k vị trí đầu; O(nk) thời gian, O(n) bộ nhớ."""
    k = check_k(drivers, k_text)
    working = drivers.copy()
    for start in range(k):
        nearest_index = start
        for index in range(start + 1, len(working)):
            if (working[index][1], working[index][0]) < (working[nearest_index][1], working[nearest_index][0]):
                nearest_index = index
        working[start], working[nearest_index] = working[nearest_index], working[start]
    return [driver[:] for driver in working[:k]]


def benchmark(sizes=(1000, 2000, 4000), k="5"):
    """Đo toàn bộ selection và selection một phần trên dữ liệu ngẫu nhiên có seed 8."""
    rng = random.Random(8)
    results = []
    for size in sizes:
        drivers = [["AH%05d" % index, rng.randint(0, 20000)] for index in range(size)]
        v1_ms = timeit.timeit(lambda: nearest_v1(drivers, k), number=1) * 1000
        v2_ms = timeit.timeit(lambda: nearest_v2(drivers, k), number=1) * 1000
        results.append((size, v1_ms, v2_ms))
    return results
