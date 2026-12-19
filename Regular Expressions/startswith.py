import re

#  ^ symbol helps to find the line starting with From:, anyother line that has from in between is not considered
# hand = open('mbox-short.txt')
# for line in hand:
    # line = line.rstrip()
    #if re.search('^From: ', line):
     # print(line)

# . symbol matches the start of the line and * symbol represents 'any no. of times'
# for line in hand:
#    line = line.rstrip()
#    if re.search('X.*:', line):
    #   print(line)

# /S symbol matches any non-whitespace character and + represents 'one or more times'
hand = open('mbox-short.txt')
for line in hand:
   line = line.rstrip()
   if re.search('^X-\S+:', line):
      print(line)