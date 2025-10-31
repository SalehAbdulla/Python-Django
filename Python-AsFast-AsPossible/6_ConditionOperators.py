# True
# False
#
# ==
# !=
# >=
# <=

x = "Hello"
y = "World"
print(x == y)

# if we use > or < in a string, then it's going to check for the last char exists
str1 = "abc"
str2 = "abz"
print("str2 is greater than str1", str2 > str1)

# for testing Ascii
a = 'a'
z = 'z'
print("Ordinal of z =", ord(z), "and ordinal of a =", ord(a))

print(z > a)
# Of course, we can save this in a variable
result = z == z
print(result)