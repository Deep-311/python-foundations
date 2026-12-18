numlist = list()
while True:
    val = input("Enter a number: ")
    if val == 'done':
        break
    value =float(val)
    numlist.append(value)

average = sum(numlist)/len(numlist)
print("Average:", average)
