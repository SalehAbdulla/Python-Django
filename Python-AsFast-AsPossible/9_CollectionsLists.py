#    0    1     2
x = ["hi", 4, True]
y = []
print(x)  # Access an element x[0]

# we can append only one element

y.append("Something")

# We can append inside the array many element
list = [3, 3, 3, 3, 4, 3, 3, 3]
for i in list:
    y.append(list[i])
print(y)

# We can Extend the list by other list
y.extend(x)
print(y)

# We can remove the last element on the list
y.pop()  # or we can specify the index y.pop(0)
print(y)

# Specify the index
y.pop(0)
print(y)

# List is mutable

x = [4, True, "hi"]
y = x
y[0] = "hello"  # This will update both lists
print(x)
print(y)

# Solve mutable reference

x = [4, True, "hi"]
y = x[:]  # adding a column will make another copy instead of a reference
y[0] = "hello"  # This will update both lists
print(x)
print(y)
