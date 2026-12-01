##dictionary = {}
##listy = []
##directions = input('')
##directions = directions.split()
##for i in directions:
##    if i not in dictionary:
##        dictionary[i] = 1
##    else:
##        dictionary[i] += 1
##for i in dictionary:
##    if dictionary[i] != 1:
##        for x in range(dictionary[i] - 1):
##            listy.append(i)
##print(' '.join(listy))

listy = []
listy2 = []
directions = input('')
directions = directions.split()
for i in directions:
    if i in listy:
        listy2.append(i)
    else:
        listy.append(i)
print(' '.join(listy2))
