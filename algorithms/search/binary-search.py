# assuming we get a sorted array of integers
def binary_search(arr,target):
    first = 0 #first element in the list
    last = len(arr) -1 #last element in the list 

    while first <= last:
        midpoint = (first + last) // 2 # // rounds up to an int the division
        if arr[midpoint] == target : 
            return midpoint
        elif arr[midpoint] < target: 
            first = midpoint + 1
        elif [midpoint] > target: 
            last = midpoint - 1
    return None #return none 

# test cases
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 10
result = binary_search(arr, target)
print(f"Target {target} found at index: {result}")
