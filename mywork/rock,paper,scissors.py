retry=("Yes")
numberofplayers=int(input("One or Two Players?(Enter as a number)"))
if numberofplayers==1:
    while retry==("Yes"):
        cpu=random.randint(1,3)
        playermove=input("Rock, Paper or Scissors")
        if cpu==1 and playermove==("Paper"):
            print("You win CPU used Rock")
        if cpu==2 and playermove==("Scissors"):
            print("You win CPU used Paper")
        if cpu==3 and playermove==("Rock"):
            print("You win CPU used Scissors")
        if cpu==1 and playermove==("Rock"):
            print("You draw both used Rock")
            retry=input("Do you want to redo for a win/loss?")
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