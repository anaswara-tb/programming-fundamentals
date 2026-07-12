def star_pattern(n):
    for i in range(n+1):        
        for j in range(n-i):
            print(" ", end="")        
        for j in range(n-i, n):
            print("#", end="")        
        print()                   

star_pattern(4)                      