#for invalid url
import urllib.request, urllib.parse, urllib.error

url = input('Enter - ').strip()
try:
 fhand = urllib.request.urlopen(url)
 for line in fhand:
    print(line.decode(errors='replace').rstrip())
except(urllib.error.URLError, ValueError):
 print('Invalid URL')

#for no internet
import urllib.request, urllib.parse, urllib.error

url = input('Enter - ').strip()
try:
 fhand = urllib.request.urlopen(url, timeout=5)
 for line in fhand:
    print(line.decode(errors='replace').rstrip())
except(urllib.error.URLError):
 print('no internet connection')

