def sum_n(n):
    if n == 0:
        return 0
    smallop = sum_n(n-1)
    output = smallop + n
    return output

def fact(n):
    if n == 0:
        return 1
    small = fact(n-1)
    f = small * n
    return f

n = int(input('Enter number'))
print(sum_n(n))
print(fact(n))



