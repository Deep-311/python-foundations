import re

# findall finds every string containing the rquired and [0-9]+ represents one or more digits
x= 'My 2 favourite numbers are 3 and 45'
y = re.findall('[0-9]+', x)
print(y)
