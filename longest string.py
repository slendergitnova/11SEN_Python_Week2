a = input("first string? ")
b = input("second string? ")
c = input("third string? ")
longest = ''
if len(a) > len(b) and len(a) > len(c):
    longest = a
elif len(b) > len(c) and len(b) > len(a):
    longest = b
else:
    longest = c
print(f'The longest line was {longest}')


a = input("first string? ")
b = input("second string? ")
c = input("third string? ")
longest = a
if len(b) > len(longest):
    longest = b
if len(c) > len(longest):
    longest = c
print(f'The longest line was {longest}')

