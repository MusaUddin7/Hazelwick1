wrongguesses=0
guesses=0
lives=6
import random

word = random.choice(["apple","grape","chair","table","plant","brick","cloud","storm","light","sound","water","earth","flame","stone","bread","sweet","honey","sugar","spice","knife","spoon","plate","glass","shirt","pants","dress","skirt","shoes","boots","clock","watch","radio","phone","mouse","cable","paper","pencil","brush","paint","metal","steel","copper","silver","brown","green","white","black","purple","orange","lemon","berry","mango","peach","melon","tiger","zebra","eagle","shark","whale","horse","sheep","goose","camel","snake","spider","crown","sword","arrow","magic","fairy","giant","robot","alien","space","orbit","solar","lunar","river","ocean","beach","field","forest","mount","valley","desert","islet","flock","group","party","music","dance","laugh","smile","dream","sleep","awake","think","write"])
while lives > 0:

    missing = 0
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")
            missing = missing + 1
    print()
    if missing == 0:
        print("You win!You got it in", guesses, "guesses!")
        break


guess = input("Guess a letter: ").lower()
guesses += 1
if guess not in word:
    lives = lives - 1
    print("Wrong! Lives left:", lives)