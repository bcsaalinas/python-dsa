#merge sort, sorts an array in ascending order

def merge_sort(arr):

    if len(arr) <= 1:
        return arr 

    left_side , right_side = split(arr)

    left = merge_sort(left_side)
    right = merge_sort(right_side)

    return merge(left,right)





#splits an array in halft, returns 2 arrays, left and right 
#logarithmic runtime 
def split(arr):
    mid = len(arr)//2
    left = arr[:mid]
    right = arr[mid:]

    return left, right


#merges two arrays 
def merge(left,right):
    i = 0
    j = 0
    new = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            new.append(left[i])
            i+=1
        else:
            new.append(right[j])
            j += 1
    while i < len(left):
        new.append(left[i])
        i += 1
    while j < len(right):
        new.append(right[j])
        j += 1
    return new





testing = [1,6,3,6,10,66,2,35]
print(merge_sort(testing))