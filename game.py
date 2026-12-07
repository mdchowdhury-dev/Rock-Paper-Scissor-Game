import random

player = 0
bot = 0
score = int(input('Wining score should be: '))

print('Pick one\n1.Rock\n2.Paper\n3.Scisor')

while player < score and bot < score:
    num = random.randint(1,3)
    you = int(input('You: '))

    print('Bot', num)

    if you == 1 and num == 2:
      bot += 1
    elif you == 1 and num == 3:
      player += 1
    elif you == 2 and num == 1:
      player += 1
    elif you == 2 and num == 3:
      bot += 1
    elif you == 3 and num == 1:
      bot += 1
    elif you == 3 and num == 2:
      player += 1
    print('Your score: ', player)
    print("Bot's score: ", bot)

if bot == score:
  print('Bot is Winner')
else:
  print('You Won')