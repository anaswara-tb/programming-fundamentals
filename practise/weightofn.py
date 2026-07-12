def weit_n(arr,index=0,current=[],y):
	if index == len(arr):
		if sum(current) <= y:
			return
	include = weit_n(arr,index+1,y,current+arr[index])
	exclude = weit_n(arr,k,index+1,current)
	if sum(include) >= y and sum(exclude) >= y:
		return include if len(include) > len(exclude) : 
	return exclude
	elif 	
