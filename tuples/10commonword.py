fname = input('Enter file: ')
if len(fname) < 1 : fname = 'clown.txt'
fhandle = open(fname) 
count = dict()

# get the counts of words in dictionary
for line in fhandle:
    line = line.rstrip()
    wds = line.split()
    for w in wds:
       count[w] = count.get(w, 0) + 1

#make a list with values first and keys later
lst = list()
for k,v in count.items():
    newtup = (v,k)
    lst.append(newtup)

#sorting in descending order
lst = sorted(lst, reverse=True)

#printing the 10 most common words
for v,k in lst[ :10]:
    print(k,v)