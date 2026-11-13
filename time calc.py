bps = int(input('How many bytes were downloaded in the past second? '))
btg = int(input('How many bytes still to go? '))
seconds = btg / bps
seconds = int(seconds)
if seconds == 1.0:
    print('The download will take approximately 1 second')
else:
    print(f'The download will take approximately {seconds} seconds')
