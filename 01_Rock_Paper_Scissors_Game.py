import random
rock = "🪨"
paper = "📄"
scissors = "✂️"
game = [rock, paper, scissors]

print('''
        Welcome to the Rock Paper Scissors Game!!!

        Ready??
        Let's go!!

        Choose your weapon:
        1. Rock
        2. Paper
        3. Scissors
     ''')
selection = input(" ")
selection = int(selection) - 1

print(''' You chose ''')
print(game[selection])

print(''' CPU chose ''')
selection2 = random.randint(0,2)
print(game[selection2])

if selection == 0 and selection2 == 2:
  print("You win!")
elif selection == 1 and selection2 == 0:
  print("You win!")
elif selection == 2 and selection2 == 1:
  print("You win!")
elif selection == selection2:
  print("It's a draw!")
else:
  print("You lose!")