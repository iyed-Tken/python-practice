d = {}
for char in "aba":
    d[char] = d.get(char, 0) + 1
print(d)