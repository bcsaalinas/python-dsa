# assuming we get a sorted array of integers
def binary_search(arr, target):
    bottom = 0  # first index
    top = len(arr) - 1  # last index

    # loop until our bottom is less than or equal to our top
    while bottom <= top:
        mid = int((top + bottom) / 2)
        if arr[mid] == target:
            return f"[{mid}]"
        elif arr[mid] < target:
            bottom = mid + 1  # exclude all positions lower than mid
        elif arr[mid] > target:
            top = mid - 1  # exclude all positions higher than mid
    return "Not found", -1


# test cases
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 10
result = binary_search(arr, target)
print(f"Target {target} found at index: {result}")
