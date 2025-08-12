import random
secret_number = random.randint(1, 100)
while True:
    user_input = int(input("Guess the number(1-100): "))
    if user_input > secret_number:
        print ("Too High!")
    elif user_input < secret_number:
        print('Too low!')
    else:
        print('Number found')
        break


