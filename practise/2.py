def calculate_speed(dist, time):
	if time>60 or time == 0:
		
		return "error"
	else:
		time = time/60
	
	return dist / time
print(calculate_speed(45,70))
print(calculate_speed(30,0))
