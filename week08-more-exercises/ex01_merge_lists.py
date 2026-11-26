# Merge 2 lists, already sorted, in one list 
# Don't use sort, sorted.

# list01 = [1, 4, 6, 8]
# list02 = [3, 5, 7, 9, 11, 15]

# list01 = [1, 4, 6, 8]
# list02 = []

list01 = [1, 4, 6, 8, 10, 12, 14, 16, 18, 21]
list02 = [3, 5, 7, 9, 11, 15]

# merged = [1, 3, 4, 5, 6, 7, 8, 9, 11, 15]

merged = []

p1 = 0
p2 = 0

while p1 < len(list01) or p2 < len(list02):
    # p1 reached the end, append remaining list02 if any
    if p1 == len(list01):
        if p2 < len(list02):
            while p2 < len(list02):
                merged.append(list02[p2])
                p2 += 1
    # p2 reached the end, append remaining list01 if any
    elif p2 == len(list02):
        if p1 < len(list01):
            while p1 < len(list01):
                merged.append(list01[p1])
                p1 += 1
    # still in both lists, compare and append the smaller value
    else:
        if list01[p1] < list02[p2]:
            merged.append(list01[p1])
            p1 += 1
        else:
            merged.append(list02[p2])
            p2 += 1

print(merged)
    