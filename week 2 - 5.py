e_d = input('e to encode, d to decode: ')
if e_d == 'e':
    line = input('Enter the plaintext: ')
    line = line.replace('o', 'E')
    line = line.replace('e', 'O')
    line = line.replace('ray', 'YAR')
    line = line.replace('yar', 'RAY')
    split = len(line)//2
    line = line[split:] + line[:split]
    print(line.upper())
else:
    line = input('Enter the plaintext: ')
    line = line.replace('E', 'o')
    line = line.replace('O', 'e')
    line = line.replace('YAR', 'ray')
    line = line.replace('RAY', 'yar')
    split = len(line)//2
    line = line[:split] + line[split:]
    print(line.lower())
