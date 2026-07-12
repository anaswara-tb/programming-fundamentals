def pri_name(n):
	if n == 0:
		return 
	print("anas",end=" ")
	pri_name(n-1)
pri_name(5)

print("-------------------------------------")
def print_number(n):
	if n == 0:
		return 
	else:
		print(n,end=" ")
	print_number(n-1)	
print_number(5)	
print("---------------")
def sum_of_n(n):
	if n == 0:
		return 0
	else:
		return n + sum_of_n(n - 1)

print(sum_of_n(5))
print("----------------------------")
def facto(n):
	if n ==0:
		return 1
	else:
		return n * facto(n-1)
print(facto(5))	
print("-----------")
def rev_arr(arr, start, end):
	if start >= end:
		return
	arr[start], arr[end] = arr[end], arr[start]
	rev_arr(arr, start + 1, end - 1)
arr = [1, 2, 3, 4, 5]
rev_arr(arr, 0, len(arr) - 1)
print(arr)