# =========================
# LAB 4 - BÀI 1
# =========================

# ======================================
# Hàm 1 – Activity Selection
# ======================================

def activity_selection(activities):
    """
    Chọn số lượng hoạt động tối đa không chồng lấp

    Chiến lược Greedy:
    Luôn chọn hoạt động kết thúc sớm nhất
    """

    if not activities:
        return []

    # Sort theo thời gian kết thúc
    activities.sort(key=lambda x: x[1])

    # Chọn hoạt động đầu tiên
    selected = [activities[0]]

    last_finish = activities[0][1]

    # Duyệt các hoạt động còn lại
    for i in range(1, len(activities)):

        start, finish = activities[i]

        # Nếu không chồng lấp
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


print("=== Test Activity Selection ===")

activities1 = [
    (1, 4),
    (3, 5),
    (0, 6),
    (5, 7),
    (3, 9),
    (5, 9),
    (6, 10),
    (8, 11),
    (8, 12),
    (2, 14),
    (12, 16)
]

result1 = activity_selection(activities1)

print("Hoạt động được chọn:", result1)
print("Số lượng:", len(result1))

activities2 = [
    (1, 3),
    (2, 4),
    (3, 5),
    (4, 6)
]

result2 = activity_selection(activities2)

print("\nHoạt động được chọn:", result2)
print("Số lượng:", len(result2))

# Độ phức tạp: O(n log n)
# Giải thích: Sort O(n log n), duyệt O(n)


# ======================================
# Hàm 2 – Coin Change Greedy
# ======================================

def coin_change_greedy(amount, coins):
    """
    Đổi tiền bằng Greedy

    Chiến lược:
    Luôn chọn mệnh giá lớn nhất có thể
    """

    coins.sort(reverse=True)

    count = 0

    result = []

    for coin in coins:

        while amount >= coin:

            result.append(coin)

            amount -= coin

            count += 1

    if amount == 0:
        return count, result

    return -1, []


print("\n=== Test Coin Change Greedy ===")

# Test 1
amount1 = 63
coins1 = [25, 10, 5, 1]

count1, result1 = coin_change_greedy(amount1, coins1)

print("Số tiền:", amount1)
print("Số xu:", count1)
print("Chi tiết:", result1)

# Test 2
amount2 = 370
coins2 = [500, 200, 100, 50, 20, 10]

count2, result2 = coin_change_greedy(amount2, coins2)

print("\nSố tiền:", amount2)
print("Số xu:", count2)
print("Chi tiết:", result2)

# Test 3 - Greedy sai
amount3 = 30
coins3 = [25, 10, 1]

count3, result3 = coin_change_greedy(amount3, coins3)

print("\nSố tiền:", amount3)
print("Số xu:", count3)
print("Chi tiết:", result3)

print("⚠️ Greedy cho kết quả chưa tối ưu!")
print("Tối ưu đúng là: [10, 10, 10]")

# Độ phức tạp: O(n log n)


# ======================================
# Hàm 3 – Fractional Knapsack
# ======================================

def fractional_knapsack(capacity, items):
    """
    Fractional Knapsack

    Chiến lược:
    Chọn vật có value/weight cao nhất trước
    """

    items_with_ratio = []

    # Tính ratio
    for weight, value in items:

        ratio = value / weight

        items_with_ratio.append((weight, value, ratio))

    # Sort giảm dần theo ratio
    items_with_ratio.sort(key=lambda x: x[2], reverse=True)

    total_value = 0.0

    remaining_capacity = capacity

    result = []

    for weight, value, ratio in items_with_ratio:

        if remaining_capacity == 0:
            break

        # Lấy toàn bộ vật
        if weight <= remaining_capacity:

            total_value += value

            remaining_capacity -= weight

            result.append((weight, value, 1.0))

        else:
            # Lấy một phần
            fraction = remaining_capacity / weight

            total_value += value * fraction

            result.append((weight, value, fraction))

            remaining_capacity = 0

    return total_value, result


print("\n=== Test Fractional Knapsack ===")

capacity1 = 50

items1 = [
    (10, 60),
    (20, 100),
    (30, 120)
]

total1, result1 = fractional_knapsack(capacity1, items1)

print("Sức chứa:", capacity1)
print("Giá trị tối đa:", total1)

for weight, value, fraction in result1:
    print(f"Vật (w={weight}, v={value}) -> lấy {fraction*100:.1f}%")

capacity2 = 60

items2 = [
    (10, 500),
    (20, 300),
    (30, 400)
]

total2, result2 = fractional_knapsack(capacity2, items2)

print("\nSức chứa:", capacity2)
print("Giá trị tối đa:", total2)

for weight, value, fraction in result2:
    print(f"Vật (w={weight}, v={value}) -> lấy {fraction*100:.1f}%")

# Độ phức tạp: O(n log n)


# ======================================
# Hàm 4 – Minimum Intervals Remove
# ======================================

def min_intervals_remove(intervals):
    """
    Tìm số khoảng ít nhất cần xóa
    để các khoảng còn lại không chồng lấp

    Chiến lược:
    Dùng Activity Selection
    """

    if not intervals:
        return 0

    max_keep = activity_selection(intervals.copy())

    return len(intervals) - len(max_keep)


print("\n=== Test Minimum Intervals Remove ===")

intervals1 = [
    (1, 2),
    (2, 3),
    (3, 4),
    (1, 3)
]

result1 = min_intervals_remove(intervals1)

print("Intervals:", intervals1)
print("Số khoảng cần xóa:", result1)

intervals2 = [
    (1, 2),
    (1, 2),
    (1, 2)
]

result2 = min_intervals_remove(intervals2)

print("\nIntervals:", intervals2)
print("Số khoảng cần xóa:", result2)

intervals3 = [
    (1, 100),
    (11, 22),
    (1, 11),
    (2, 12)
]

result3 = min_intervals_remove(intervals3)

print("\nIntervals:", intervals3)
print("Số khoảng cần xóa:", result3)

# Độ phức tạp: O(n log n)