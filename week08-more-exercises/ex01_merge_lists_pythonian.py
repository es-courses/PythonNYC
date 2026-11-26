# Merge 2 lists, already sorted, in one list 
# You can use sort, sorted.

list01 = [1, 4, 6, 8]
list02 = [3, 5, 7, 9, 11, 15]

# list01 = [1, 4, 6, 8]
# list02 = []

# list01 = [1, 4, 6, 8, 10, 12, 14, 16, 18, 21]
# list02 = [3, 5, 7, 9, 11, 15]

# merged = [1, 3, 4, 5, 6, 7, 8, 9, 11, 15]

merged = []

merged.extend(list01)
merged.extend(list02)
merged.sort()

print(merged)