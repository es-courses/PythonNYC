import random 


def calculate_alive_neighbors(gen, r, c, rows, cols):
    n = 0
    if r > 0 and c > 0:
        n += gen[r-1][c-1]
    if r > 0 and c < cols-1:
        n += gen[r-1][c+1]
    if r > 0:
        n += gen[r-1][c]
    if c > 0:
        n += gen[r][c-1]
    if c < cols-1:
        n += gen[r][c+1]
    if r < rows-1 and c > 0:
        n += gen[r+1][c-1]
    if r < rows-1 and c < cols-1:
        n += gen[r+1][c+1]
    if r < rows-1:
        n += gen[r+1][c]
    return n    
    

rows = 10
cols = 10
current = [[0] * cols for i in range(rows)]
next = [[0] * cols for i in range(rows)]

print(current)

for r in range(rows):
    for c in range(cols):
        v = random.randint(0, 1)
        current[r][c] = v 


for r in range(rows):
    for c in range(cols):
        symbol = 'x' if current[r][c] == 1 else '-'
        print(symbol, end=' ')
    print()

for r in range(rows):
    for c in range(cols):
        n = calculate_alive_neighbors(current, r, c, rows, cols)
        print(n, end=' ')
        if current[r][c] == 0 and n == 3:
            next[r][c] = 1
        else:
            next[r][c] = 0
        if current[r][c] == 1 and (n == 2 or n == 3):
            next[r][c] = 1
        else:
            next[r][c] = 0
    print()

# Copy next to current 
for r in range(rows):
    for c in range(cols):
        current[r][c] = next[r][c]

for r in range(rows):
    for c in range(cols):
        symbol = 'x' if current[r][c] == 1 else '-'
        print(symbol, end=' ')
    print()