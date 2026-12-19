fname = input('Enter file: ')
if len(fname)<1: fname = 'clown.txt'
fhan=open(fname)

many= dict()

for line in fhan:
    line = line.strip()
    words = line.split()
    for w in words:
        many[w] = many.get(w,0) + 1

lst = list()
for k,v in many.items():
    newtup = (v,k)
    lst.append(newtup)

lst = sorted(lst, reverse=True)

for v,k in lst[ :5]:
    print(k,v)