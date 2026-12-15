count = 0
sum=0   
while True:
    line = input('Enter a number:')
    if line == 'done': 
            break
    try:
        ival = float(line)
    except:
        print('Invalid input')
        continue
    print(line)
    count = count + 1
    sum = sum + ival
   
print ('Count is ', count)
print('Sum is', sum)
print('Average is ', sum/count)