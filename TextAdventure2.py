# Todo: 
# For the save you could set "save" variables equal to the real variables

import random

class player:
    def __init__(self, name, race, cls, level, strength, dexterity, constitution, intelligence, wisdom, charisma):
        self.name = name
        self.race = race
        self.cls = cls
        self.level = level
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.intelligence = intelligence
        self.wisdom = wisdom
        self.charisma = charisma
    def __str__(self):
        return f"Name: {self.name}, Race: {self.race}, Class: {self.cls}, Level: {self.level}, Strength: {self.strength}, Dexterity: {self.dexterity}, Constitution: {self.constitution}, Intelligence: {self.intelligence}, Wisdom: {self.wisdom}, Charisma: {self.charisma}"
    def finesse_mod_decider(self):
        finesse_mod = input("Use Strength or Dexterity for Finesse weapon? (S/D): ").strip().upper()
        if finesse_mod == 'S':
            finesse_mod = self.get_modifier(self.strength)
        elif finesse_mod == 'D':
            finesse_mod = self.get_modifier(self.dexterity)
        return finesse_mod
    
    def get_equipped_weapon_type():
        pass

    def get_modifier(self, stat_value):
        modifier = (stat_value - 10) // 2
        print(f"Modifier for stat {stat_value} is {modifier}")
    
'''    def get_attack_mod(self, weapon_type):
        global attack_mod
        weapon_type = get_equipped_weapon_type()
        if weapon_type == "melee":
            return self.get_modifier(self.strength)
        elif weapon_type == "ranged":
            return self.get_modifier(self.dexterity)
        elif weapon_type == "finesse":
            return finesse_mod_decider()
        else:
            return self.get_modifier(self.strength)'''

p1 = player("NAME", "RACE", "CLASS", 0, 0, 0, 0, 0, 0, 0)

def lines():
    print("--------------------------------------------------")
def text_0():
    print("Welcome to the Text Adventure Game 2!\nThe first step in this adventure is to create your character. And, the start of all good character creation is the race and class selection.")
def text_1():
    lines()
    print("Now that your race and class have been selected, it's time to roll for your character's stats. As standard to Dungeons & Dragons 5th Edition, you will roll 4d6 and drop the lowest die roll.\nThis will be done a total of 6 times and then you will have the option to assign the totals of each roll to each stat: Strength, Dexterity, Constitution, Intelligence, Wisdom, and Charisma.")
def text_2():
    lines()
    print("You have completed the race and class selection portion of character creation. Next up is rolling for your character's stats, you will be given the 6 totals and then you must enter each number into the given stat.")
def text_3():
    lines()
    print("Your character is complete except for one crucial aspect, the name, so what will you name your character?")
    character_name = input("Enter your character's name: ").title()
    p1.name = character_name
    lines()
    print(f"Your character's name is now: {p1.name}")

def race_selection():
    races = ["Human", "Elf", "Dwarf", "Halfling", "Orc", "Gnome", "Tiefling", "Dragonborn"]
    race_description = ["Human: Jack of all trades and master of none, the human can choose any path, getting bonuses in all stats", "Elf: A long living race with a dexterious build and multiple sub-races", "Dwarf: A stocky and sturdy race with boneses to constituion and strength or wisdom", "Halfling: A charming race with bonuses to dexterity and access to sub-races", "Orc: A large powerful race deserving of an increase to strength and constituion", "Gnome: A small and crafty race with bonuses to intelligence and 2 sub-races", "Tiefling: A mishcevious demonic race that get and increase in charisma and wisdom", "Dragonborn: A powerful race with increased strecngth and charisma"]
    lines()
    print("Available races:")
    for race in race_description:
        print(f"- {race}")
    lines()
    selected_race = input("Please select a race: ").title()
    if selected_race in races:
        print(f"You have selected: {selected_race}")
        p1.race = selected_race
    else:
        print("Invalid race selection, retry.")
        race_selection()

def class_selection():
    classes = ["Barbarian", "Bard", "Cleric", "Druid", "Ranger", "Rogue", "Fighter", "Monk", "Paladin", "Sorcerer", "Wizard", "Warlock"]
    class_description = ["Barbarian: A large tank with and even bigger additude", "Bard: A spellcaster who uses music to succed", "Cleric: A holy spellcaster utilizing magic to support their allies", "Druid: A shapeshifting spellcaster weilding the power of nature", "Ranger: A bowsman able to snipe down any opponent", "Rogue: A sly trickster using stealth to defeat opponents before they even knew what hit them", "Fighter: Jack of all trades and master of none, the fighter uses elegant techniques to put down foes", "Monk: A blissful warrior who tappes into their ki to deconstruct opponents", "Paladin: A holy warrior who combines both offense and support into a great warrior", "Sorcerer: A natural talent in the realm of magic, they use their powerful connecion to obliderate their foes", "Wizard: A studious scholar who has dedicated their life to the art of magic", "Warlock: A spellcaster who has made an otherworldly pact to make enchance their magic"]
    lines()
    print("Available classes:")
    for cls in class_description:
        print(f"- {cls}")
    lines()
    selected_class = input("Please select a class: ").title()
    if selected_class in classes:
        print(f"You have selected: {selected_class}")
        p1.cls = selected_class
    else:
        print("Invalid class selection, retry.")
        class_selection()

def stat_roll():
    rolls = [random.randint(1, 6) for _ in range(4)]
    rolls.remove(min(rolls))
    return sum(rolls)

def stat_assignment():
    true_stat_list = []
    player_stat_list = []
    for _ in range(6):
        x = stat_roll()
        true_stat_list.append(x)
    print(f"Your rolled stats are: {true_stat_list}")
    stat_name = ["Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma"]
    for stat in stat_name:
        assigned_stat = int(input(f"Assign this roll to {stat}: "))
        print(f"{stat} has been assigned a value of {assigned_stat}.")
        player_stat_list.append(assigned_stat)
    if sorted(true_stat_list) == sorted(player_stat_list):
        lines()
        print("Stat assignment complete, final stats are: ")
        print(f"Strength: {player_stat_list[0]}\nDexterity: {player_stat_list[1]}\nConstitution: {player_stat_list[2]}\nIntelligence: {player_stat_list[3]}\nWisdom: {player_stat_list[4]}\nCharisma: {player_stat_list[5]}")
        p1.strength = player_stat_list[0]
        p1.dexterity = player_stat_list[1]
        p1.constitution = player_stat_list[2]
        p1.intelligence = player_stat_list[3]
        p1.wisdom = player_stat_list[4]
        p1.charisma = player_stat_list[5]
        return player_stat_list
    else:
        lines()
        print("The assigned stats do not match the rolled stats, retry.")
        stat_assignment()


text_0()
race_selection()
class_selection()
text_1()
text_2()
stat_assignment()
text_3()


print(p1)
