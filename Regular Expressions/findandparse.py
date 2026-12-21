import re

# @ tells to look through the string until you find the '@' sign
# [^ ] looks for non-blank character and * represents many no. of times
fname = open('mbox-short.txt')
for line in fname:
    y = re.findall('@([^ ]*)', line.rstrip()) 
    if y == []: continue
    print(y)
