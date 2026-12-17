
# This is wrong
# data = [[0] * 5] * 5

data = [[0] * 5 for i in range(5)]

data[1][2] = 11

print(data)
