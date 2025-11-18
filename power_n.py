def power_n(x,n):
    if n == 0:
        return 1
    smallOP = power_n(x,n-1)
    output = smallOP * x
    return output
n = int(input("enter power"))
x = int(input("enter number"))

print(power_n(x,n))

