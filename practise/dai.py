def daigon(arr):
	n = len(arr)
	s1 = 0
	s2 = 0
	for i in range(n):
		for j in range(n):
			if i == j:
				s1 = s1 + (arr[i][j])
			if i + j == n - 1:
				s2 = s2 + (arr[i][j])
	return n,s1, s2
print(daigon([[1, 2, 3], [4, 5, 6], [9, 8, 9]]))