fname = input('Enter file: ')
if len(fname) < 1 : fname = 'clown.txt'

fhand = open(fname)
many = dict()

for line in fhand:
    line = line.rstrip()
    #print(line)

    words = line.split()
    #print('Words:', words)

    for word in words:
        #print('====>', word)
        #print('before', many)

        #oldvalue = 0
        #if word in many:
        many[word] = many.get(word, 0) + 1

        #print('after', many)
print(many)

#Find the word with largest count

largest = None
bigcount = None
for key,count in many.items():
    if bigcount is None or count > bigcount:
        largest = key
        bigcount = count
print(largest,bigcount)
