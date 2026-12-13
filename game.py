room = 1
attempts = 5
got_note = False

print("===ROOM-404===")
print("you wake up inside a dark secret closet. a red keypad blinks on the door.")

while room == 1 and attempts > 0:
    print('\nYou see: [desk] [router] [poster] [door]')
    choice = input("what do you inspect? > ").lower().strip()

    if choice =="desk":
        print("A sticky note says: 'PIN starts with the number of blinking lights on the router.'")
        got_note = True
    elif choice == "router":
        print("The router has 3 green lights blinking agressively")
    elif choice =="poster":
        print("A crooked Avengers Doomsday poster. Written in marker: '...and ends in 914.'")
    elif choice == "door":
        pin = input("Enter 4-digit PIN: ").strip()
        if pin == "3914":
            print("CLICK! The heavy door swings open into room 2...")
            room = 2
        else:
            attempts -=1
            print(f"BUZZ wrong pin. Attempts left {attempts}")
    else:
        print("nothing happens. try typing one of the bracketed words..")

    if attempts ==0:
        print("\nSYSTEM LOCKDOWN. GAME OVER!")

if room == 2 and attempts > 0:
    has_flashlight = False
    print('\n---ROOM 2: THE SMART KITCHEN---')
    print("The lights are dead and the smart fridge is humming loudly...")

    while room == 2 and attempts > 0:
        print('you can see the: [drawer] [fridge] [note] [panel]')
        choice = input("what do you check? >").lower().strip()

        if choice == 'drawer':
            if not has_flashlight:
                print("grab a pocket flashlight from the drawer...")
                has_flashlight==True
            else:
                print("just spare batteries and a tangled charging cable...")
        elif choice == 'fridge':
            if not has_flashlight:
                print("Too dark inside fridge to read label clearly")
            else:
                print("Shining your light inside: the milk carton has a sticker 'FIRST 2 = 72'.")
        elif choice == 'note':
            print("A magnet on a fridge says:'Last 2 digits = days in a week + 3'...")
        elif choice == 'panel':
            code = input("Enter 4 digit override code: ").strip().lower()
            if code == "7210":
                print("THE SMART LOCK CLICKS GREEN. you step into room 3.")
                room = 3
            else:
                attempts -= 1
                print(f"ALARM BLIP wrong code. attempts left {attempts}")
        else:
            print("nothing happens. try one of our bracketed words.")

