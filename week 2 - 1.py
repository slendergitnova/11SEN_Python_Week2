cost1 = float(input('Cost of packet 1? '))
biscuit1 = int(input('Cost of packet 1? '))
cost2 = float(input('Cost of packet 2? '))
biscuit2 = int(input('Cost of packet 2? '))
if cost1 / biscuit1 > cost2 / biscuit2:
    print('packet 1')
elif cost2 / biscuit2 > cost1 / biscuit1:
    print('packet 2')
else:
    print('packet 1 or 2')
