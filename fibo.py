def fibo(n):
    if n <= 1:
        return n
    a, b = 0, 1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
    print()
    return b

