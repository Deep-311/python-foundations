d ={'a':1, 'c':20, 'b':10 , 'd':5}
temp = list()
for k,v in d.items():
     temp.append((v,k))
print(sorted(temp))

temp = sorted(temp, reverse=True)
print(temp)