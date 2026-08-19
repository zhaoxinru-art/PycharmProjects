def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid  # 找到目标值，返回索引
        elif arr[mid] < target:
            left = mid + 1  # 目标值在右侧
        else:
            right = mid - 1  # 目标值在左侧
    return -1  # 未找到目标值

# 示例数组和目标值
arr = [14, 17, 28, 36, 56, 64, 72, 85, 89, 94, 99, 114, 152, 185, 199, 304]
target = 99

# 执行二分查找
result = binary_search(arr, target)

# 输出结果
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found in the array")