from Character import Character  # the class is in Character.py, the capital C has to match the file name


# CREATE THE CHARACTERS
# each line makes a separate Character object with its own health, attack power, and potions
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]  # keeps all three together so the menu can loop through them and pick one by number


def show_menu():
    # prints the main menu
    print("""
ADVENTURE ARENA

1. View all characters
2. Attack another character
3. Use a potion
4. Train a character
5. Rest a character
6. Edit a character's profile
7. Exit
""")  # menu options


# VALIDATE CHARACTER SELECTIONS
def show_character_list():
    # prints a numbered list of the characters using their current names, so a renamed character shows its new name
    print()  # blank line
    number = 1  # counter used to number the characters
    for character in characters:  # loop over every character
        print(f"{number}. {character.name}")  # number and name
        number += 1  # move to the next number
    print()  # blank line


def pick_character(prompt):
    # asks for a character number and returns that Character object, or False if the number isn't valid
    choice = input(prompt).strip()  # input() always gives back text, like "2"
    if choice not in ["1", "2", "3"]:  # check it's on the list before using int(), so "abc" or "4" can't crash the game
        print("Error: that is not a valid character number.")  # tell the player what went wrong
        return False  # tells the menu to go back to the main menu
    # the menu starts counting at 1 but list indexes start at 0, so subtract 1 to get the right index
    # 1 is characters[0] (Nova), 2 is characters[1] (Ember), 3 is characters[2] (Ash)
    # without the - 1, picking 3 would look for characters[3], which doesn't exist and would crash the game
    index = int(choice) - 1
    return characters[index]  # send that character back


def choose_one_character(prompt):
    # shows the list and asks for one character, used by options 3-6
    show_character_list()  # show the choices
    return pick_character(prompt)  # the chosen character, or False if the number wasn't valid


# PROFILE EDITS
def edit_profile(character):
    # shows the edit menu for one character and calls the matching change method
    # only name, role, or attack power can change, so health and potions stay the same
    print("""
EDIT CHARACTER PROFILE

1. Change name
2. Change role
3. Change attack power
4. Return to main menu
""")  # edit menu options
    choice = input("Choose an option: ").strip()  # read the choice as text
    if choice == "1":  # change name
        new_name = input("Enter a new name: ")  # ask for the new name
        if character.change_name(new_name):  # True means the new name was accepted
            character.show_info()  # show the updated profile
    elif choice == "2":  # change role
        new_role = input("Enter a new role (warrior, mage, or archer): ")  # ask for the new role
        if character.change_role(new_role):  # True means the new role was accepted
            character.show_info()  # show the updated profile
    elif choice == "3":  # change attack power
        text = input("Enter a new attack power (1-50): ").strip()  # input() always gives back text
        if text.isdigit():  # every character is a digit, so it's a whole number and int() won't crash
            new_power = int(text)  # turn the text into a real number
            if character.change_attack_power(new_power):  # the method checks isinstance and the 1-50 range
                character.show_info()  # show the updated profile
        else:  # like abc, 2.5, -5, or nothing
            print("Error: attack power must be a whole number from 1 to 50. Attack power was not changed.")  # tell the player what went wrong
    elif choice == "4":  # go back
        print("Returning to the main menu.")  # nothing changes
    else:
        print("Error: that is not a valid option. Returning to the main menu.")  # tell the player what went wrong


# MAIN MENU
# the while loop keeps showing the menu after every action, and stops when the player picks 7
option = ""  # holds the menu choice

while option != "7":  # main menu loop
    show_menu()  # display the menu
    option = input("Choose an option: ").strip()  # read the choice as text so "abc" doesn't crash
    if option == "1":  # view all characters
        print()  # blank line
        for character in characters:  # loop over every character
            character.show_info()  # show their profile
    elif option == "2":  # attack another character
        show_character_list()  # show the choices
        attacker = pick_character("Choose an attacker: ")  # the one doing the attack
        if attacker != False:  # only keep going if the attacker number was valid
            target = pick_character("Choose a target: ")  # the one getting hit
            if target != False:  # only keep going if the target number was valid
                print()  # blank line
                if attacker == target:  # the same character was picked twice
                    print("Error: a character can't attack themselves.")  # tell the player what went wrong
                else:
                    attacker.attack(target)  # attacker is self, target is passed in
    elif option == "3":  # use a potion
        character = choose_one_character("Choose a character to use a potion: ")  # ask who drinks it
        if character != False:  # the number was valid
            print()  # blank line
            character.use_potion()  # heal that character
    elif option == "4":  # train a character
        character = choose_one_character("Choose a character to train: ")  # ask who trains
        if character != False:  # the number was valid
            print()  # blank line
            character.train()  # raise their attack power
    elif option == "5":  # rest a character
        character = choose_one_character("Choose a character to rest: ")  # ask who rests
        if character != False:  # the number was valid
            print()  # blank line
            character.rest()  # heal that character
    elif option == "6":  # edit a character's profile
        character = choose_one_character("Choose a character to edit: ")  # ask who to edit
        if character != False:  # the number was valid
            edit_profile(character)  # open the edit menu for that character
    elif option == "7":  # exit
        print("Thanks for playing Adventure Arena. Goodbye!")  # goodbye message
    else:
        print("Error: please choose an option from 1 to 7.")  # tell the player what went wrong


# REFLECTION QUESTIONS

# 1. What is the name of your class? Which three variables refer to objects
#    created from it?
#    The class is named Character. The variables nova, ember, and ash each
#    refer to a separate Character object.

# 2. In nova.attack(ember), which object is self and which object is target?
#    self is nova, because nova is the object the method is called on. target is ember, because ember is the object 
#    passed in the parentheses.

# 3. Why does Ash's health stay the same when Nova attacks Ember?
#    Each object has its own health attribute. attack() only subtracts from
#    target.health, and in this call target is ember, so only Ember's health
#    changes. Ash is a different object with a different self.health 

# 4. What happens if a character with 10 health takes 25 damage?
#    10 - 25 would be -15, but attack() checks for a result below 0 and sets
#    health to 0 instead. The character ends up with 0 health, is knocked
#    out, and has to rest before attacking, training, or using a potion.

# 5. After nova.change_name("Blaze"), why does the menu display Blaze even
#    though the variable is still called nova?
#    The variable name (nova) is a label pointing to the object. change_name
#    changes the self.name variable, not the label. character.name prints
#    the self.name, not the label name. so the object's name changes, 
#    but its callsign/label doesnt