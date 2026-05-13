import random
import time

def counting_sort_16bit(arr):
    if not arr:
        return arr
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    sorted_arr = []
    for num, cnt in enumerate(count):
        sorted_arr.extend([num] * cnt)
    return sorted_arr

def radix_sort_16bit(arr):
    if not arr:
        return arr
    arr = arr[:]
    for shift in (0, 8):
        count = [0] * 256
        temp = [0] * len(arr)
        for num in arr:
            digit = (num >> shift) & 0xFF
            count[digit] += 1
        for i in range(1, 256):
            count[i] += count[i-1]
        for num in reversed(arr):
            digit = (num >> shift) & 0xFF
            count[digit] -= 1
            temp[count[digit]] = num
        arr = temp
    return arr

def main():
    random.seed(42)
    print("生成 1,000,000 個 16-bit 整數...")
    data = [random.randint(0, 65535) for _ in range(1_000_000)]
    
    print("\n開始排序測試...")
    
    data_sorted = data[:]
    start = time.perf_counter()
    result_sorted = sorted(data_sorted)
    time_sorted = time.perf_counter() - start
    print(f"sorted()      : {time_sorted:.4f} 秒")
    
    data_counting = data[:]
    start = time.perf_counter()
    result_counting = counting_sort_16bit(data_counting)
    time_counting = time.perf_counter() - start
    print(f"Counting Sort : {time_counting:.4f} 秒")
    
    data_radix = data[:]
    start = time.perf_counter()
    result_radix = radix_sort_16bit(data_radix)
    time_radix = time.perf_counter() - start
    print(f"Radix Sort    : {time_radix:.4f} 秒")
    
    assert result_sorted == result_counting == result_radix
    print("\n驗證通過：三種排序結果相同。")

if __name__ == "__main__":
    main()