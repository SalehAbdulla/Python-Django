list = [3, 4, 42, 43, 34, 14, 4, 74]

for l in list:
    print(l, end=" | ")

# or we can loop through the index using len(list)
print("\n")

for i in range(len(list)):
    print(list[i], end=" | ")

print("\n")

# Another way of doing the same using enumerate
# Modern Loop
for i, elem in enumerate(list):
    print(i+1, "->", str(elem), end=" | ")
