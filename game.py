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
                has_flashlight = True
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

if room == 3 and attempts > 0:
    print('you have reached the EXIT door! \n now its time for your final test...')
    print("the fan blows everything away, including paper and even cats!")
    print('underneath the vent, there is a surprise...')

    fan_off = False
    vent_cover = True
    while room == 3 and attempts > 0:
            print("you can see the [monitor] [fan] [vent] [exit]")
            choice = input("what do you check > ").strip().lower()

            if choice == "monitor":
                print("password is the woord on the sticky note, where the clue for the master password lays. password is spelt backwards")
            elif choice == "fan":
                print("\nthe fan will blow everything away. type 'switch it off' to switch it off or 'leave it on' to leave it on \n(its character sensitive)\n")
                while True:
                    choice1 = input("type what you want to do > ").strip().lower()
                    if choice1 =="switch it off":
                        print("the fan has been turned off")
                        fan_off = True
                        break
                    elif choice1 == "leave it on":
                        print("the fan is still on")
                        fan_off = False
                        break
                    else:
                        print("\ntype what one of the options\n")
            elif choice == "vent":
                if fan_off == False:
                    print("something is blowing... investigate what it is and turn it off")
                else:
                    print("\nthere appears to be a faded label on a sticky note.. it says 'HUMAN'")
            elif choice == "exit":
                master_password = input("\nenter the 5 character master password").strip().upper()
                if master_password == "NAMUH":
                    print("\nYOU HAVE ESCAPED")
                else:
                    attempts -= 1
                    print(f"wrong password. attempts left: {attempts}")
            else:
                print("try one of our bracketed words")
if attempts ==0:
    print("\nSYSTEM LOCKDOWN. GAME OVER!")