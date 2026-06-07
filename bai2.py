# =========================
# LAB 4 - BÀI 2
# =========================

import heapq
import time


# ======================================
# Minimum Meeting Rooms
# ======================================

def min_meeting_rooms(meetings):
    """
    Tìm số phòng họp tối thiểu

    Chiến lược:
    Sort theo start time + dùng Min Heap
    """

    if not meetings:
        return 0

    # Sort theo thời gian bắt đầu
    meetings.sort(key=lambda x: x[0])

    # Heap lưu end time
    heap = []

    # Thêm meeting đầu tiên
    heapq.heappush(heap, meetings[0][1])

    # Duyệt các meeting còn lại
    for i in range(1, len(meetings)):

        start, end = meetings[i]

        # Nếu phòng sớm nhất đã trống
        if start >= heap[0]:
            heapq.heappop(heap)

        # Dùng phòng
        heapq.heappush(heap, end)

    return len(heap)


print("=== Test Minimum Meeting Rooms ===")

meetings1 = [(0, 30), (5, 10), (15, 20)]
print(min_meeting_rooms(meetings1))  # 2

meetings2 = [(7, 10), (2, 4)]
print(min_meeting_rooms(meetings2))  # 1

meetings3 = [(1, 5), (2, 6), (4, 8)]
print(min_meeting_rooms(meetings3))  # 3


# ======================================
# Coin Change Dynamic Programming
# ======================================

def coin_change_dp(amount, coins):
    """
    Coin Change bằng Dynamic Programming
    """

    dp = [float('inf')] * (amount + 1)

    dp[0] = 0

    for i in range(1, amount + 1):

        for coin in coins:

            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == float('inf'):
        return -1

    return dp[amount]


print("\n=== Test Coin Change DP ===")

print(coin_change_dp(30, [25, 10, 1]))  # 3
print(coin_change_dp(67, [25, 10, 5, 1]))  # 6


# ======================================
# Greedy Coin Change
# ======================================

def coin_change_greedy(amount, coins):

    coins.sort(reverse=True)

    result = []

    count = 0

    for coin in coins:

        while amount >= coin:

            amount -= coin

            result.append(coin)

            count += 1

    if amount == 0:
        return count, result

    return -1, []


# ======================================
# So sánh Greedy vs DP
# ======================================

def compare_coin_change(amount, coins):

    print("\n" + "=" * 60)
    print(f"So sánh Coin Change: amount={amount}, coins={coins}")
    print("=" * 60)

    # Greedy
    print("\n[1] GREEDY")

    start = time.time()

    greedy_result, greedy_detail = coin_change_greedy(amount, coins.copy())

    greedy_time = time.time() - start

    print("Kết quả:", greedy_result)
    print("Chi tiết:", greedy_detail)
    print(f"Thời gian: {greedy_time:.6f}s")

    # DP
    print("\n[2] DYNAMIC PROGRAMMING")

    start = time.time()

    dp_result = coin_change_dp(amount, coins)

    dp_time = time.time() - start

    print("Kết quả:", dp_result)
    print(f"Thời gian: {dp_time:.6f}s")

    # So sánh
    print("\n[3] SO SÁNH")

    if greedy_result == dp_result:
        print("✅ Greedy đúng!")

    else:
        print("❌ Greedy sai!")
        print(f"DP tốt hơn {greedy_result - dp_result} xu")

    if greedy_time > 0:
        print(f"Greedy nhanh hơn khoảng {dp_time/greedy_time:.2f}x")


# Test
compare_coin_change(67, [25, 10, 5, 1])

compare_coin_change(30, [25, 10, 1])