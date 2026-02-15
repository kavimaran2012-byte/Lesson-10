print("Select your ride")
print("1.Bike")
print("2.car")

choice = int(input("Enter your choice:"))

if choice ==1:
    print("whar type of bike?")
    print("1.scooty\n")
    print("2.scooter\n")
    choice2= int(input("Enter your choice 2:"))

    if(choice2==1):
        print("You have chosen the scooty")
    else:
        print("You have chosen the scooter")

elif(choice==2):
    print("what type of car?")
    print("1.sedan\n")
    print("2.suv\n")
    choice3= int(input("Enter your choice 3:"))

    if(choice3==1):
        print("You have chosen the sedan")
    else:
        print("You have chosen the suv")

else:
    print("Wrong choice")
