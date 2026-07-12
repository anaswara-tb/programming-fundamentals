def mini_max(n):
	arr = []
	while n > 0:
		arr.append(n % 10)
		n //= 10
	return min(arr), max(arr)
print(mini_max(981203))
