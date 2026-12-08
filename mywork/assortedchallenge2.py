import random

total = 0
for round in range (20):
    num1=random.randint(1,100)
    num2=random.randint(1,100)
    num3=random.randint(1,4)
    if num3==1:
        print (num1,"*",num2)
        correctans=num1*num2
    if num3==2:
        print (num1,"/",num2)
        correctans=float(num1/num2)
    if num3==3:
        print (num1,"+",num2)
        correctans=num1+num2
    if num3==4:
        print (num1,"-",num2)
        correctans=float(num1-num2)
    ans=float(input("Enter an answer"))
    if ans==correctans:
        print("correct")
        total += 1

print("Your score:", total, "/20")