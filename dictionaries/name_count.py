count = dict()
names = ['Alice', 'Bob', 'Charlie', 'Alice', 'Bob', 'Alice']
for name in names:
    if name not in count :
        count[name] = 1
    else:
        count[name] = count[name] + 1
print(count)