def char_mode_sy(s):
	count = 0
	for i in range(len(s) - 1):
		if s[i] == s[i+1]:
			count += 1
	if count > 3:
		return "spam"
	else:
		return "safe"			
print(char_mode_sy("hello"))	