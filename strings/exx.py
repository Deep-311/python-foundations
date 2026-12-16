str = 'X-DSPAM-Confidence: 0.8475 '
nnn = str.find(':')
print(nnn)
substr = str[nnn+1:]
lll = substr.strip()
fh = float(lll)
print(fh)
