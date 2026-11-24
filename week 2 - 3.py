listy = []
key = int(input('Key: '))
line = input('Line: ')
while line != '':
    listy.append(line)
    line = input('Line: ')
for i in listy:
    x = i[-key:]
    i = i[:-key]
    i = x + i
    print(i)
