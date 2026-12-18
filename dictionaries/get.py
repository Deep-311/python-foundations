count = dict()
names = ['Alice', 'Bob', 'Charlie', 'Alice', 'Bob', 'Alice']
for name in names:
    count[name] = count.get(name, 0) + 1
print(count)