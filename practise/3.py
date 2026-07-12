def odd_tic():
	n = int(input("enter the no of ticket:"))
	arr = []
    sum = []
    count = 0
for i in range(n):
    ticket = int(input(f"Enter ticket {i+1}: "))
    arr.append(ticket)
for i in range(n):
    if arr[i] % 2 != 0:
        count += 1
        print(f"Ticket {i+1}: {arr[i]}")
        sum.append(arr[i])
print(f"Number of odd tickets: {count}")
print(f"Sum of odd tickets: {sum}")
if count > 0:
    average = sum / count
    print(f"Average of odd tickets: {average}")
else:
    print("No odd tickets found.")