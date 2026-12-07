from player_character import PlayerCharacter

clear_screen = '''\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n'''

def main():
    print(clear_screen)
    while True:
        pc = PlayerCharacter()
        print(pc)
        # Creating menu
        menu = '''Menu:
        1) Attack
        2) TODO
        3) TODO
        4) Exit'''
        print(menu)
        selection = input('What do you want to do: ')
        
        # Verifying user input
        try:
            selection = int(selection.strip())
        except:
            print('Please enter an integer')
            input('(Press any key to continue)')
            continue # "continue" explicitely restarts the loop without executing the below code
        if selection > 0 and selection <= 4:
            pass # "pass" passes over the current block of code and continues on to what's below (mildly counter intuitive, but kinda makes sense)
        else:
            print('Please enter a valid option')
            input('(Press any key to continue)')
            continue

        # Utalizing user input
        match selection:
            case 1:
                print('TODO: attack')
                input('(Press any key to continue)')
            case 2:
                print('TODO')
                input('(Press any key to continue)')
            case 3:
                print('TODO')
                input('(Press any key to continue)')
            case 4:
                break

        print(clear_screen)

if __name__ == '__main__':
    main()
