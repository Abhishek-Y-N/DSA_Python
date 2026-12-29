Pcount=0
Scount=0


def quick_sort(arr,low,high):
    global Pcount,Scount

    if low<high:
        Pcount=Pcount+1
        pivot=arr[low]
        i=low + 1
        j=high

        while True:
            while i<=high and arr[i]<=pivot:
                i=i+1

            while j>low and arr[j]>=pivot:
                j=j-1

            if i>j:
                break

            arr[i],arr[j]=arr[j],arr[i]
            Scount=Scount+1

        arr[low],arr[j]=arr[j],arr[low]
        Scount=Scount+1
        pivot_pos=j

        quick_sort(arr,low,pivot_pos-1)
        quick_sort(arr,pivot_pos+1,high)


n=int(input("Enter number of elements:"))
arr=[]

for i in range(n):
    num=int(input("Enter element: "))
    arr.append(num)

quick_sort(arr,0,n-1)
print("Sorted array using Quick Sort:",arr)
print("Number of partitions:",Pcount)
print("Number of swaps:",Scount)
