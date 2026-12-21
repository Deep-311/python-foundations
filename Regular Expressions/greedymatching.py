import re

# it takes the longer phrase instead of just " From: " that's why 'Greedy'
x = 'From: Using the:'
y = re.findall('^F.+:', x)
print(y)

# ? tells to not be greedy
y = re.findall('^F.+?:', x)
print(y)