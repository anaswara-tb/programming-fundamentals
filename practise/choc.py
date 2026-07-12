def choc(arr, m):
	n= len(arr)
	big = []
	for i in range(n):
		for j in range(i+1, m):
			if arr[i] < arr[j]:
				big.append[j]

