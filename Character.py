# the Character class for the Adventure Arena game
# every object made from this class has its own name, role, attack power, health, and potions,
# so changing one character never changes another
class Character:

    # runs when a new character is made, like Character("Nova", "warrior", 20)
    # uses self to store the five attributes on this one object
    def __init__(self, name, role, attack_power):
        self.name = name  # the character's name
        self.role = role  # warrior, mage, or archer
        self.attack_power = attack_power  # how much damage one attack does
        if self.attack_power < 1:  # too low
            self.attack_power = 1  # use the smallest allowed value
        elif self.attack_power > 50:  # too high
            self.attack_power = 50  # use the biggest allowed value
        self.health = 100  # every character starts with full health
        self.potions = 2  # every character starts with 2 potions

    # prints all five attributes on one line, like: Nova | Warrior | Health 100/100 | Attack 20 | Potions 2
    def show_info(self):
        print(f"{self.name} | {self.role.capitalize()} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")  # one row

    # makes this character (self) hit another character (target)
    # target is a whole Character object, not just a name, so the method can read target.name and lower target.health
    # only the target's health changes, the attacker and every other character stay the same
    def attack(self, target):
        if self.health == 0:  # knocked out characters can't attack
            print(f"{self.name} is knocked out and cannot attack. {self.name} needs to rest first.")  # tell the player
        elif target.health == 0:  # can't hit someone who is already knocked out
            print(f"{target.name} is already knocked out and cannot be attacked.")  # tell the player
        else:
            target.health -= self.attack_power  # take the damage away from the target
            if target.health < 0:  # health can't go below 0
                target.health = 0  # throw away the extra damage
            print(f"{self.name} attacks {target.name} for {self.attack_power} damage.")  # show the attack
            print(f"{target.name} has {target.health}/100 health remaining.")  # show the target's new health
            if target.health == 0:  # this attack knocked them out
                print(f"{target.name} was knocked out!")  # tell the player

    # drinks one potion to get back 25 health, but never more than 100
    # it doesn't work if the character is knocked out, already at full health, or out of potions
    def use_potion(self):
        if self.health == 0:  # knocked out characters have to rest first
            print(f"{self.name} is knocked out and cannot use a potion. {self.name} needs to rest first.")  # tell the player
        elif self.health == 100:  # already full, don't waste a potion
            print(f"{self.name} is already at full health and doesn't need a potion.")  # tell the player
        elif self.potions == 0:  # nothing left to drink
            print(f"{self.name} has no potions left.")  # tell the player
        else:
            self.potions -= 1  # use up one potion
            self.health += 25  # heal 25 health
            if self.health > 100:  # health can't go above 100
                self.health = 100  # stop at full health
            print(f"{self.name} uses a potion. Health is now {self.health}/100 with {self.potions} potion(s) left.")  # confirm the potion

    # adds 5 to attack power, but never goes above 50
    # a knocked out character has to rest before they can train
    def train(self):
        if self.health == 0:  # knocked out characters have to rest before training
            print(f"{self.name} is knocked out and needs to rest before training.")  # tell the player
        elif self.attack_power == 50:  # already at the limit
            print(f"{self.name} is already at the maximum attack power of 50.")  # tell the player
        else:
            self.attack_power += 5  # get stronger
            if self.attack_power > 50:  # attack power can't go above 50
                self.attack_power = 50  # stop at the limit
            print(f"{self.name} trains hard. Attack power is now {self.attack_power}.")  # confirm the training

    # gives back 30 health, but never more than 100
    # this is the only way a knocked out character can get back into the game
    def rest(self):
        self.health += 30  # heal 30 health
        if self.health > 100:  # health can't go above 100
            self.health = 100  # stop at full health
        print(f"{self.name} rests and now has {self.health}/100 health.")  # confirm the rest

    # changes the name and returns True, or returns False and keeps the old name if the new one is blank
    def change_name(self, new_name):
        new_name = new_name.strip()  # remove extra spaces at the start and end
        if new_name == "":  # nothing was typed, or only spaces
            print("Error: the name can't be blank. The name was not changed.")  # tell the player what went wrong
            return False  # the old name is kept
        self.name = new_name  # save the new name
        return True  # the name changed

    # changes the role and returns True, or returns False and keeps the old role if it isn't warrior, mage, or archer
    # the role only shows in the profile, damage comes from attack_power
    def change_role(self, new_role):
        new_role = new_role.strip().lower()  # clean it up so " MAGE " still works
        if new_role not in ["warrior", "mage", "archer"]:  # not one of the allowed roles
            print("Error: the role must be warrior, mage, or archer. The role was not changed.")  # tell the player what went wrong
            return False  # the old role is kept
        self.role = new_role  # save the new role
        return True  # the role changed

    # changes attack power and returns True, or returns False and keeps the old value
    # if new_power isn't a whole number (int) from 1 to 50
    def change_attack_power(self, new_power):
        if isinstance(new_power, int) == False or new_power < 1 or new_power > 50:  # isinstance checks that it is an int first
            print("Error: attack power must be a whole number from 1 to 50. Attack power was not changed.")  # tell the player what went wrong
            return False  # the old attack power is kept
        self.attack_power = new_power  # save the new attack power
        return True  # attack power changed
