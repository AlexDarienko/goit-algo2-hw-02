def find_min_max(arr):

    if len(arr) == 1:
        return arr[0], arr[0]
    elif len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])

    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)

    return overall_min, overall_max


# Test
arr = [3, 8, 1, 5, 12, 7, -2, 9]
min_val, max_val = find_min_max(arr)
print(f"Мінімум: {min_val}, Максимум: {max_val}")