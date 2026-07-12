def multi_tie(price):
	if 0 <= price < 1000:
		return price + 5/100 * price
	elif 1001 <= price < 5000:
		return price + 10/100 * price
	else:
		return price + 15/100 * price
print(multi_tie(1000))
print(multi_tie(2000))
print(multi_tie(6000))