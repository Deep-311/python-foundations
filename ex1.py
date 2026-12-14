entry_hours = (input("Enter Hours: "))
rate = 10

try :
 temp = int(entry_hours)
except:
    print("Error, please enter numeric input")
    quit()

entry_hours = temp
pay = entry_hours * rate
if entry_hours > 40:
     
      pay = 40*rate + (entry_hours-40) * rate * 1.5
      print('Pay: ', pay)
else:
     print('Pay: ', pay)

