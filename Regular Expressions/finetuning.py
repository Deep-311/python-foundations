import re
fname = open('mbox-short.txt')

# for line in fname:
    # line = line.rstrip()
    # y = re.findall('\S+@\S+', line)
    # if y == []: continue
    # print(y)

# () tells from where to start and where to end the extraction
for line in fname:
    y = re.findall('^From (\S+@\S+)', line.rstrip())
    if y==[]: continue
    print(y)