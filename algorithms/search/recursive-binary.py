def recursive_binary_search(arr, target):
    if len(arr) == 0: 
        return False
    else : 
        mid = (len(arr)) // 2
        if arr[mid] == target: 
            return True
        else : 
            if arr[mid] < target:
                return recursive_binary_search(arr[mid +1:], target)
            else: 
                return recursive_binary_search(arr[:mid], target)


numbers = [1,2,3,4,5,6,7,8]

print(recursive_binary_search(numbers, 7))