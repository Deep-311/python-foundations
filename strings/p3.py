word = 'banana'
str = input("Enter a letter to count in the word 'banana': ")
for letter in word:
    if letter == str:
        print('true')
        break
else:
    print('false')
