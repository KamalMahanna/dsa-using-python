def insertion_sort(arr):
    if len(arr)<2:
        return arr
    for i in range(1,len(arr)):
        for j in range(i):
            if arr[i]<=arr[j]:
                arr.insert(j,arr[i])
                arr.pop(i+1)
                break
    return arr

print(insertion_sort([12,1,-7,3,2,1,0]))

