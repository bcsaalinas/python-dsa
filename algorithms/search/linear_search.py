def linear_search(arr, target):
    #returns the index position if found, otherwise throws None

   #the len function in python is constant time complexity O(1) so we can use it in the for loop
   #python keeps track of the length of the list so it doesnt have to iterate through the list to find the length
    for i in range(0, len(arr)):
        if arr[i] == target : 
            return i
    return None


def verify(index):
    if index is not None: 
        print("Target found at index : ", index)
    else: 
        print("Target not found in list")

numbers = [1,2,3,4,5,6,7,8,9,10]

result = linear_search(numbers, 12)
verify(result)

result = linear_search(numbers, 6)
verify(result)
