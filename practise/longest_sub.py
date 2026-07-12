import math
def find_largest(arr, k, index=0, current=[]):
    if index == len(arr):
        if sum(current) == k:
            return current
        return []
    exclude = find_largest(arr, k, index + 1, current)
    include = find_largest(arr, k, index + 1, current + [arr[index]])
    if sum(include) == k and sum(exclude) == k:
        return include if len(include) > len(exclude) else exclude
    elif sum(include) == k:
        return include
    elif sum(exclude) == k:
        return exclude
    else:
        return []

arr = [3, 1, 2, 4, 5]
k = 6
result = find_largest(arr, k)
print("Largest subsequence with sum", k, "→", result)
print("Length →", len(result))

def long_wi(arr,index=0,current=[]):
    if index == len(arr):
        return current
    exclude = long_wi(arr,index+1,current)
    include = long_wi(arr,index+1,current+ [arr[index]])
    if sum(include) > sum(exclude):
        return include
    else:
        return exclude
print(long_wi([3, 1, 2,3, 4, 5,-1,0]))    
print("")
def lar_pro(arr,index=0,current=[]):
    if index == len(arr):
        return math.prod(current) if current else 0 
    include = lar_pro(arr,index+1,current+ [arr[index]])
    exclude = lar_pro(arr,index+1,current)
    return max(include,exclude)
print(lar_pro([3, -1, 2, 4, -5]))   