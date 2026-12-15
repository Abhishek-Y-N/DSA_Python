arr=[1,2,3,4,5,6,7,8,9,10]
low=0
high=len(arr)-1
key=int(input("Enter Key To Search:"))

while(low<=high):
	mid=(low+high)//2
	if arr[mid]==key:
		print("Element Fount At Index",mid)
		break
	elif arr[mid]<key:
		low=mid+1
	else:
		high=mid-1
else:
	print("Key Is Not Present In Array")
