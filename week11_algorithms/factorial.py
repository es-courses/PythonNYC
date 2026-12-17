def factorial(n):
    if n == 1 or n == 0:
        return 1
    f = 1
    for i in range(2, n+1):
        f = f * i
    return f


print(factorial(9))