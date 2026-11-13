words_in_sentence = []
sentence = input('What sentence are you saying to Pirate Bob? ')
while sentence != '':
    sentence = sentence.split(' ')
    for word in sentence:
        rs = len(word) - 3
        rrr = f'Yar{rs * 'r'}'
        words_in_sentence.append(rrr)
    print(' '.join(words_in_sentence))
    sentence = input('What sentence are you saying to Pirate Bob? ')
    words_in_sentence = []
