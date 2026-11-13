##Test Cases
##Test Case 1:
##input: Yarr Har
##output: 1

##Test Case 2:
##input: Ahoy m'hearties
##Yo ho ho and a bottle of rrrum
##Tharrrr be th'treasure
##output: 2

##Test Case 3:
##input: hey buddy
##output: 0

##Test Case 4:
##input: 
##output: 0


counter = 0
r = input('')
while r != '':
    if 'rr' in r:
        counter += 1
    r = input('')
print(counter)
