words = input('Enter words: ')
x = 0
counter = 0
words = words.split(' ')
for i in words:
  if counter == 0:
    letterz = list(i)
    counter += 1
  else:
    letters = list(i)
for i in letterz:
  if i not in letters:
    x += 1
for i in letters:
  if i not in letterz:
    x += 1
if letters[0] == letterz[0] and letters[-1] == letterz[-1] and x == 0:
  print('Super Anagram!')
else:
  print('Huh?')
      
