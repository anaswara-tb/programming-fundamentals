def nth_prime(n):
	count=0
	num=2
	while True:
		is_prime = True
		for i in range(2,int(num**0.5)+1):
			if num%i==0 :
				is_prime = False
				break
		if is_prime:
			count +=1
			if count == n:
				return num
		num +=1	

def digital_sum(n):
	while n >= 10:  
		total = 0
		while n > 0:
			total += n % 10
			n //= 10
		n = total
	return n

def nth_prime_digital_sum(n):
    prime = nth_prime(n)
    d_sum = digital_sum(prime)
    product = prime * d_sum        
    return prime, d_sum, product
n = int(input("enter n:"))
prime, d_sum, product = nth_prime_digital_sum(n)
print(f"The {n}th prime is: {prime}")
print(f"Digital sum of {prime} is: {d_sum}")
print(f"Product of prime and digital sum is: {product}")