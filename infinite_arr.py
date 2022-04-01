def binary_search(a, key, low, high):
	while (low<=high):
		mid = int((low+high)/2)

		if a[mid]==key:
			return a[mid]

		if a[mid]>key:
			high = mid-1
		else:
			low= mid +1

	return -1
    

def Search_Infinite(arr, key):
	low = 0
	high = 1
	try:
		while (arr[high]<key):
			low = high
			high = 2*high

		return binary_search(arr, key, low, high)
	except:
		return Search_Infinite(arr[low:], key)



s = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(Search_Infinite(s, 9))