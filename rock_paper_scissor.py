import random
while True:
    choice=('r','p','s')
    your_choice=input('Rock Paper or Scissors?(r/p/s):').lower()
    if your_choice not in choice:
        print("Invalid choice")
        continue
    computer_choice=random.choice(choice)
    print(f'you choose : {your_choice}')
    print(f'computer choose : {computer_choice}')
    if your_choice==computer_choice:
        print('Tie!')
    elif (your_choice=='r' and computer_choice=='s') or(your_choice=='p' and computer_choice=='r') or (your_choice=='s' and computer_choice=='p'):
        print("You win!")
    else:
        print('Computer win!')
    should_continue=input('Do you want to continue? (y/n): ')
    if should_continue=='n':
        break
    