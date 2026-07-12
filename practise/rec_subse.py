def all_subsequences(arr, index=0, current=[]):
    if index == len(arr) :
        print(current)
        return

    # Exclude current element
    all_subsequences(arr, index + 1, current)

    # Include current element
    all_subsequences(arr, index + 1, current + [arr[index]])

all_subsequences([3,1,2])

print("-------")
def lcs(s1, s2, i=0, j=0):
    if i == len(s1) or j == len(s2):   # either string exhausted
        return 0

    if s1[i] == s2[j]:                 # match → take it, move both
        return 1 + lcs(s1, s2, i+1, j+1)

    # no match → try skipping in s1 OR skipping in s2, take best
    return max(
        lcs(s1, s2, i+1, j),           # skip s1[i]
        lcs(s1, s2, i, j+1)            # skip s2[j]
    )

print(lcs("abcde", "ace"))   # 3
print(lcs("abcde", "abc"))   # 3
print(lcs("abc",   "def"))   # 0
