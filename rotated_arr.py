
def Rotated_array(arr, key):
	low, high = 0, len(arr)

	while low <= high:
		mid = int((low+high)/2)

		if arr[mid] == key:
			return mid

		if arr[low] < arr[mid]:
			if key >= arr[low] and key < arr[mid]:
				high = mid-1
			else:
				low = mid+1

		else:
			if key>arr[mid] and key<arr[high]:
				low = mid+1
			else:
				high = mid-1
	return -1


arr = [20, 30, 40, 50, 60, 5, 3, 10]
print(Rotated_array(arr, 10))