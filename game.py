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

