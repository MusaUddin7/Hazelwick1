import random
retry=("YES")
numberofplayers=int(input("One or Two Players?(Enter as a number)"))
if numberofplayers==1:
    while retry==("YES"):
        retry=("NO")
        cpu=random.randint(1,3)
        playermove=input("Rock, Paper or Scissors? ").capitalize()
        if cpu==1 and playermove==("Paper"):
            print("You win CPU used Rock")
        if cpu==2 and playermove==("Scissors"):
            print("You win CPU used Paper")
        if cpu==3 and playermove==("Rock"):
            print("You win CPU used Scissors")
        if cpu==1 and playermove==("Rock"):
            print("You draw both used Rock")
            retry=input("Do you want to redo for a win/loss?").capitalize()
        if cpu==2 and playermove==("Paper"):
            print("You draw both used Paper")
            retry=input("Do you want to redo for a win/loss?")
        if cpu==3 and playermove==("Scissors"):
            print("You draw both used Scissors")
            retry=input("Do you want to redo for a win/loss?")
        if cpu==1 and playermove==("Scissors"):
            print("You lose CPU used Rock")
        if cpu==2 and playermove==("Rock"):
            print("You lose CPU used Paper")
        if cpu==3 and playermove==("Paper"):
            print("You lose CPU used Scissors")
        if playermove!=("Rock") and playermove!=("Paper") and playermove!=("Scissors"):
            print("not eligible move")
            retry=("Yes")
while retry==("YES"):
    retry=("NO")
    if numberofplayers==2:
        player1move=input("Rock,Paper or Scissors? ").capitalize()
        print("\n" * 50)
        player2move=input("Rock,Paper or Scissors? ").capitalize()
        if player1move!=("Rock") and player1move!=("Paper") and player1move!=("Scissors"):
            print("not eligible move")
            retry=("YES")
        if player2move!=("Rock") and player2move!=("Paper") and player2move!=("Scissors"):
            print("not eligible move")
            retry=("YES")
        if player1move==("Rock") and player2move==("Paper"):
                print("Player 2 wins paper>rock")
        if player1move==("Paper") and player2move==("Scissors"):
            print("Player 2 wins scissors>paper")
        if player1move==("Scissors") and player2move==("Rock"):
            print("Player 2 wins rock>scissors")
        if player1move==("Rock") and player2move==("Rock"):
            print("You draw both used rock")
        if player1move==("Paper") and player2move==("Paper"):
            print("You draw both used paper")
        if player1move==("Scissors") and player2move==("Scissors"):
            print("You draw both used scissors")
        if player2move==("Rock") and player1move==("Paper"):
            print("Player 1 wins paper>rock")
        if player2move==("Paper") and player1move==("Scissors"):
            print("Player 1 wins scissors>paper")
        if player2move==("Scissors") and player1move==("Rock"):
            print("Player 1 wins rock>scissors")