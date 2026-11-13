counter = 0 #initialising counter variable
num = 0 #initialising counter num
num = int(input('Which times table do you want? ')) #asking for an input
limit = int(input('How many times tables do you want? ')) #asking for a limit
while limit == 0: #setting a while loop to ensure that limit is a valid amount
    limit = int(input('Please print how many times tables you want. ')) #asks for a proper limit
while counter != limit: #setting a loop to print how many times tables was asked for
    counter += 1 #incrementing counter to multiply the num
    print(f'{num} x {counter} = {num * counter}') #printing and calculating thej final statement
