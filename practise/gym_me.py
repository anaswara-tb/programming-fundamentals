n= int(input())
plans = {
	1 : 2000,
	3 : 5000,
	6 : 8000,
	9 : 11000,
	12 : 12000

}
print(plans[n] if n in plans else "error")
