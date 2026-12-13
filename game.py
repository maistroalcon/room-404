import time

RESET = "\033[0m"
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
PURPLE = "\033[95m"
BOLD = "\033[1m"

def slow_print(text, delay=0.012, color = RESET):
    print(color, end="")
    for ch in text:
        print(ch, end="", flush = True)
        time.sleep(delay)
    print(RESET)

def show_status(room, attempts, items):
    item_text = ", ".join(items) if items else "none"
    print(f"\n{BOLD}{CYAN}========================================={RESET}")
    print(f" ROOM: {room}   |   ATTEMPTS: {attempts}   | ITEMS: {item_text}")
    print(f"{BOLD}{CYAN}========================================={RESET}")

def show_choices(options):
    formatted = "  ".join(f"{YELLOW}{opt}{RESET}" for opt in options)
    print(f"Options: {formatted}")


room = 1
attempts = 5
got_note = False
inventory = []

print("===ROOM-404===")
print("you wake up inside a dark secret closet. a red keypad blinks on the door.")

while room == 1 and attempts > 0:
    print('\nyou see: [desk] [router] [poster] [door]')

    show_status(room, attempts, inventory)
    show_choices(["desk", "router", "poster", "door"])
    
    choice = input("what do you inspect? > ").lower().strip()

    if choice =="desk":
        print(f"{PURPLE}a sticky note says: 'PIN starts with the number of blinking lights on the router.'...")
        got_note = True
    elif choice == "router":
        print(f"{PURPLE}the router has 3 green lights blinking agressively")
    elif choice =="poster":
        print(f"{PURPLE}a crooked Avengers Doomsday poster. written in marker: '...and ends in 914.'")
    elif choice == "door":
        pin = input(f"{PURPLE}enter 4-digit PIN: ").strip()
        if pin == "3914":
            print(f"{PURPLE}CLICK! the heavy door swings open into room 2...")
            room = 2
        else:
            attempts -=1
            print(f"{PURPLE}BUZZ wrong pin. attempts left: {attempts}")
    else:
        print(f"{PURPLE}nothing happens. try typing one of the bracketed words..")

    if attempts ==0:
        print(f"\n{PURPLE}SYSTEM LOCKDOWN. GAME OVER!")

if room == 2 and attempts > 0:
    has_flashlight = False
    print('\n---ROOM 2: THE SMART KITCHEN---')
    print(f"{PURPLE}the lights are dead and the smart fridge is humming loudly...")

    while room == 2 and attempts > 0:
        show_status(room, attempts, inventory)
        show_choices(["drawer", "fridge", "note", "panel"])
        print('you can see the: [drawer] [fridge] [note] [panel]')
        choice = input(f"{PURPLE}what do you check? >").lower().strip()

        if choice == 'drawer':
            if not has_flashlight:
                print(f"{PURPLE}grab a pocket flashlight from the drawer...")
                has_flashlight = True
                inventory.append("flashlight")
            else:
                print(f"{PURPLE}just spare batteries and a tangled charging cable...")
        elif choice == 'fridge':
            if not has_flashlight:
                print(f"{PURPLE}too dark inside fridge to read label clearly")
            else:
                print(f"{PURPLE}shining your light inside: the milk carton has a sticker 'FIRST 2 = 72'.")
        elif choice == 'note':
            print(f"{PURPLE}a magnet on a fridge says:'Last 2 digits = days in a week + 3'...")
        elif choice == 'panel':
            code = input(f"{PURPLE}Enter 4 digit override code: ").strip().lower()
            if code == "7210":
                print(f"{PURPLE}THE SMART LOCK CLICKS GREEN. you step into room 3.")
                room = 3
            else:
                attempts -= 1
                print(f"{PURPLE}ALARM BLIP wrong code. attempts left {attempts}")
        else:
            print("nothing happens. try one of our bracketed words.")

if room == 3 and attempts > 0:
    print('you have reached the EXIT door! \n now its time for your final test...')
    print("the fan blows everything away, including paper and even cats!")
    print('underneath the vent, there is a surprise...')

    fan_off = False
    vent_cover = True
    while room == 3 and attempts > 0:
            show_status(room, attempts, inventory)
            show_choices(["monitor", "fan", "vent", "exit"])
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
                    room = 4
                else:
                    attempts -= 1
                    print(f"wrong password. attempts left: {attempts}")
            else:
                print("try one of our bracketed words")
if attempts ==0:
    print("\nSYSTEM LOCKDOWN. GAME OVER!")