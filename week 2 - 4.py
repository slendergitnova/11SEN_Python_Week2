##get line1
##get line2
##get line3
##if line1 is the same as line2
##    print line3
##else if line 2 is the same as line3
##    print line1
##else
##    print line2

line1 = input()
line2 = input()
line3 = input()
if line1 == line2:
    print(line3)
elif line2 == line3:
    print(line1)
else:
    print(line2)
