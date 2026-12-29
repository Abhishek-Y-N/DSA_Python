Pcount=0
count=0


def merge_sort(arr):
    global Pcount, count

    if len(arr)>1:
        Pcount=Pcount + 1
        mid=len(arr)//2
        left=arr[:mid]
        right=arr[mid:]

        merge_sort(left)
        merge_sort(right)
        i=0
        j=0
        k=0
        while i<len(left) and j<len(right):
            count=count+1
            if left[i]<right[j]:
                arr[k]=left[i]
                i=i+1
            else:
                arr[k]=right[j]
                j=j+1
            k=k+1

        while i<len(left):
            arr[k]=left[i]
            i=i+1
            k=k+1

        while j<len(right):
            arr[k]=right[j]
            j=j+1
            k= k+1


numbers=[28,17,44,5,10,81,11]
merge_sort(numbers)
print("Sorted array:",numbers)
print("Number of partitions:",Pcount)
print("Number of comparisons:",count)
