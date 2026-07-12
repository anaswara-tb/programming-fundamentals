def fraud(n,send,rec,amount,time_st):
	hash_map = {}
	for i in range(n):
		send,rec,amount,time_st = send[i],rec[i],amount[i],time_st[i]
		amount = int(amount)
		time_st = float(time_st)
		key = 