minm = None
for num in [9, 41 , 12 , 74, 3, 63]:
    
    if minm is None :
        minm = num
    elif num < minm:
        minm = num

    print('Smallest number is ', minm, num)