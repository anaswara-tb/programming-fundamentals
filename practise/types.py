def inte(arr):
	hash_map = {}
	neg = 0
	pos = 0
	ze = 0
	for i in arr:
		hash_map[i] = hash_map.get(i, 0) + 1
		if i < 0:
			neg +=1
		elif i > 0:
			pos +=1
		else:
			ze +=1
	return neg/len(arr), pos/len(arr), ze/len(arr)
print(inte([1, -1, 0, 2, -2]))