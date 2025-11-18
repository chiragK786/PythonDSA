def piReplace(s):
    if len(s) == 0 or len(s) == 1:
        return  s
    if s[0] == 'p' and s[1] == 'i':

        small = piReplace(s[2:])
        return  '3.14' + small
    else :

        return s[0] + piReplace(s[1:])

s = "apiapiapi"
print(piReplace(s))


