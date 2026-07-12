from collections import Counter
s =input()
hash_map=Counter(s)
for char in s:
    if hash_map[char] == 1:
        print(char)
        break
