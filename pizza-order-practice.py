"""Instructions
Congratulations, you've got a job at Python Pizza. Your first job is to build an automatic pizza order program.

Based on a user's order, work out their final bill.

Pizza Pricing:
Small Pizza: $15

Medium Pizza: $20

Large Pizza: $25

Toppings:
Pepperoni for Small Pizza: +$2

Pepperoni for Medium or Large Pizza: +$3

Extra cheese for any size pizza: +$1"""

print('Welcome to Python Pizza Delivaries')
size = input('What size of pizza do you want?S, M or L: ')
pepparoni = input('Do you want pepparoni on your pizza? Y on N: ')
extra_cheese = input('Do you want extra cheese? Y or N: ')

amount = 0
if size == 'S':
    amount +=15
    if pepparoni == 'Y':
        amount+=2
elif size == 'M':
    amount +=20
    if pepparoni == 'Y':
        amount+=3
elif size=='L':
    amount += 25
    if pepparoni == 'Y':
        amount+=3
if extra_cheese == 'Y':
        amount += 1 

print(f'Your final bill is: ${amount}')