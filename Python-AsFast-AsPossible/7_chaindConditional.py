x = 7
y = 8
z = 0

result1 = x == y
result2 = x > y
result3 = x - 2 < x + 2

# Chain conditional are:
    # and
    # or
    # not

result4 = result1 or not result2 or result3
print(result4)
print(not True)

## make sure to know the priority of them
    # 1- not
    # 2- and
    # 3- or


print(not (False and True or False))

