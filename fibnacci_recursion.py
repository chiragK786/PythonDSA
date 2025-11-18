def fib(n):
    if n == 1 or n == 2:
        return 1
    fib_1 = fib(n-1)
    fib_2 = fib(n-2)
    fib_n = fib_1 + fib_2
    return fib_n



n = int(input("Number"))
print(fib(n))

