print("You walk towardt the main office.")
print("There is a bot that asks you questions.")

medical_cause = input("Do you have a Medical cause for your visit? (Y/N):").strip().upper()

if medical_cause=='Y':
    print("The bot says you may enter.")
else:

    atten= int(input("The bot asks you for your atendance percentage."))

    if atten >75:
        print("The bot says you make enter.")
    else:

        print("LEAVE PROPERTY EMMEDIATLY!!!!!!!")
