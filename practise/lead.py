def leader(arr):
	for i in range(len(arr)-1):
		if arr[i] > max(arr[i+1:]):
			print(arr[i], end=" ")
	print(arr[-1],end=" ")  # The last element is always a leader
print(leader([16, 17, 4, 3, 5, 2]))		