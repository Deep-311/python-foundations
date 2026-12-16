fname = input('Enter file name: ')
try:
    fhandle = open(fname)
except:
    print('File cannot be opened:', fname)
    exit()
#for loop is to filter the lines in the file and print them in uppercase
for lx in fhandle:
    ly = lx.rstrip()
    print(ly.upper())
