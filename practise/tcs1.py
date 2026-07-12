def fre(arr,k):
	hash_map = {}
	for i in arr:
		hash_map[i] = hash_map.get(i,0)+1
	for i in range(k):
		print (hash_map[i])
print(fre([1,2,3,4,5],3))		