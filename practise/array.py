def findi_la(arr):
	l=len(arr)
	arr.sort()
	return arr[l-1]
print(findi_la([3, 1, 4, 1, 5, 9, 2, 6, 5]))
def fin_se(arr):
	l=len(arr)
	arr.sort()
	return arr[l-2]
print(fin_se([3, 1, 4, 1, 5, 9, 2, 6, 5]))

def sorted_or_not(arr):
	for i in range(len(arr) - 1):
		if arr[i] <= arr[i+1]:
			i += 1
			if i == len(arr)-1:
				return True
		else:
			return False
print(sorted_or_not([1, 3, 2, 4, 5]))
print(sorted_or_not([1, 2, 3, 4, 5]))