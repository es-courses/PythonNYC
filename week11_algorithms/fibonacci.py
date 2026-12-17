def fibonacci(n):
    if n == 0 or n == 1:
        return n 
    f = 1
    second = 1
    first = 1
    for i in range(3, n+1):
        f = second + first
        second = first
        first = f 
    return f


print(fibonacci(10))