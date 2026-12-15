def computepay(hours, rate):
   if hours>40:
        reg = rate * 40
        otp = (hours - 40) * (rate * 1.5)
        pay = reg + otp
   else:
        pay = hours * rate
   return pay

sh = input("Enter Hours: ")
sr = input("Enter Rate: ")
fh = float(sh)
fr = float(sr)

print("Pay:", computepay(fh, fr))