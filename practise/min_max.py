def min_max(arr):
    total = sum(arr)
    min_sum = total - max(arr)  # remove largest → smallest sum
    max_sum = total - min(arr)  # remove smallest → largest sum
    print(min_sum, max_sum)

min_max([1, 2, 3, 4, 5])