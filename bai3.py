# =========================
# LAB 4 - BÀI 3
# =========================

import random
import time


# ======================================
# Assign Cookies
# ======================================

def find_content_children(greed, cookies):
    """
    Assign Cookies

    Chiến lược:
    Sort + Two Pointers
    """

    greed.sort()

    cookies.sort()

    child = 0
    cookie = 0

    while child < len(greed) and cookie < len(cookies):

        # Nếu bánh đủ lớn
        if cookies[cookie] >= greed[child]:
            child += 1

        cookie += 1

    return child


print("=== Test Assign Cookies ===")

print(find_content_children([1, 2, 3], [1, 1]))  # 1

print(find_content_children([1, 2], [1, 2, 3]))  # 2


# ======================================
# Manhattan Distance
# ======================================

def manhattan_distance(p1, p2):

    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


# ======================================
# Assign Bikes
# ======================================

def assign_bikes(workers, bikes):
    """
    Assign Bikes bằng Greedy

    Chiến lược:
    Tính mọi khoảng cách
    Sort tăng dần
    Chọn cặp gần nhất chưa dùng
    """

    distances = []

    # Tính khoảng cách
    for i in range(len(workers)):

        for j in range(len(bikes)):

            dist = manhattan_distance(workers[i], bikes[j])

            distances.append((dist, i, j))

    # Sort tăng dần
    distances.sort()

    assigned_workers = set()

    assigned_bikes = set()

    result = {}

    # Greedy chọn cặp gần nhất
    for dist, worker, bike in distances:

        if worker not in assigned_workers and bike not in assigned_bikes:

            result[worker] = bike

            assigned_workers.add(worker)

            assigned_bikes.add(bike)

    return result


print("\n=== Test Assign Bikes ===")

workers = [(0, 0), (2, 1)]

bikes = [(1, 2), (3, 3)]

result = assign_bikes(workers, bikes)

print("Kết quả ghép:", result)


# ======================================
# Performance Analysis
# ======================================

def generate_test_data(n):
    """
    Tạo dữ liệu test ngẫu nhiên
    """

    activities = []

    for _ in range(n):

        start = random.randint(0, 100)

        duration = random.randint(1, 20)

        end = start + duration

        activities.append((start, end))

    return activities


# Activity Selection dùng benchmark
def activity_selection(activities):

    if not activities:
        return []

    activities.sort(key=lambda x: x[1])

    selected = [activities[0]]

    last_finish = activities[0][1]

    for i in range(1, len(activities)):

        start, finish = activities[i]

        if start >= last_finish:

            selected.append((start, finish))

            last_finish = finish

    return selected


def benchmark_activity_selection(sizes):

    times = []

    print("\n=== Benchmark Activity Selection ===")

    for size in sizes:

        activities = generate_test_data(size)

        start = time.time()

        activity_selection(activities)

        elapsed = time.time() - start

        times.append(elapsed)

        print(f"n={size}: {elapsed:.6f}s")

    return times


# Test benchmark
sizes = [100, 500, 1000, 5000, 10000]

times = benchmark_activity_selection(sizes)