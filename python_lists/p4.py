abc = 'From zqian@umich.edu Fri Jan 4 16:10:39 2008'
words = abc.split()
req = words[1].split('@')
print(words)
print(req[1])