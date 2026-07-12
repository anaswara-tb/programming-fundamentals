def gree(students,co):
	l = 0
	r = 0
	students.sort()
	co.sort()
	m = len(co)
	n = len(students)
	while l <m and r<n:
		if students[r] >= co[l]:
			l += 1
		r += 1
	return l
print(gree([1, 2, 3], [2, 3, 4]))
