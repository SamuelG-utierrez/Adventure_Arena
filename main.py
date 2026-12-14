from Character import Character  # the class is in Character.py, the capital C has to match the file name

nova = Character("Nova", "warrior", 20)  # each line makes a separate Character object
ember = Character("Ember", "mage", 25)  # with its own health, attack power, and potions
ash = Character("Ash", "archer", 15)  # changing one never changes the others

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


def show_character_list():
    # prints a numbered list of the characters
    # it uses their current names, so a renamed character shows up with its new name
    print()  # blank line
    number = 1  # counter used to number the characters
    for character in characters:  # loop over every character
        print(f"{number}. {character.name}")  # number and name
        number += 1  # move to the next number
    print()  # blank line


def pick_character(prompt):
    # keeps asking until a valid character number is entered, then returns that Character object
    valid = False  # flag that controls the validation loop
    while valid == False:  # repeat until we get a good number
        choice = input(prompt).strip()  # read the choice as text so "abc" doesn't crash
        if choice in ["1", "2", "3"]:  # only these numbers are on the list
            valid = True  # good choice, stop looping
        else:  # anything else, like 0, 4, abc, or nothing
            print("Error: that is not a valid character number. Please choose 1, 2, or 3.")  # tell the player what went wrong
    # without the - 1, picking 3 would look for characters[3], which doesn't exist and would crash the game
    index = int(choice) - 1  # list indexes start at 0, so 1 is characters[0], 2 is characters[1], 3 is characters[2]
    return characters[index]  # send that character back


def choose_one_character(prompt):
    # shows the list and asks for one character, used by options 3-6
    show_character_list()  # show the choices
    return pick_character(prompt)  # send the chosen character back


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
        text = input("Enter a new attack power (1-50): ").strip()  # read it as text so "abc" doesn't crash
        new_power = 0  # stays 0 if the text isn't a number from 1 to 50
        for number in range(1, 51):  # check every allowed attack power
            if text == str(number):  # the player typed this number
                new_power = number  # save it as a real number
        if character.change_attack_power(new_power):  # 0 gets rejected with an error message
            character.show_info()  # show the updated profile
    elif choice == "4":  # go back
        print("Returning to the main menu.")  # nothing changes
    else:
        print("Error: that is not a valid option. Returning to the main menu.")  # tell the player what went wrong


option = ""  # holds the menu choice

while option != "7":  # main menu loop, stops when the player picks 7
    show_menu()  # display the menu
    option = input("Choose an option: ").strip()  # read the choice as text so "abc" doesn't crash
    if option == "1":  # view all characters
        print()  # blank line
        for character in characters:  # loop over every character
            character.show_info()  # show their profile
    elif option == "2":  # attack another character
        show_character_list()  # show the choices
        attacker = pick_character("Choose an attacker: ")  # the one doing the attack
        target = pick_character("Choose a target: ")  # the one getting hit
        print()  # blank line
        if attacker == target:  # the same character was picked twice
            print("Error: a character can't attack themselves.")  # tell the player what went wrong
        else:
            attacker.attack(target)  # attacker is self, target is passed in
    elif option == "3":  # use a potion
        character = choose_one_character("Choose a character to use a potion: ")  # ask who drinks it
        print()  # blank line
        character.use_potion()  # heal that character
    elif option == "4":  # train a character
        character = choose_one_character("Choose a character to train: ")  # ask who trains
        print()  # blank line
        character.train()  # raise their attack power
    elif option == "5":  # rest a character
        character = choose_one_character("Choose a character to rest: ")  # ask who rests
        print()  # blank line
        character.rest()  # heal that character
    elif option == "6":  # edit a character's profile
        character = choose_one_character("Choose a character to edit: ")  # ask who to edit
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
#    The variabel name nova is a label pointing to the object. change_name
#    changes the self.name variable, not the label. character.name prints
#    the self.name, not the label name. so the object's name doesnt change,
#    only the name variable inside the object.