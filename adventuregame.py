import os
import time
def johnmarston():
    os.system("clear")
    print("MY NAME IS JOHN MARSTONNNNN~ ~ ~ ~ !!!! This is an easter egg.") 
    again = input("Press enter to play again.")
    if again == '':
        start()
    else:
        clear_screen()
        johnmarston()
def pause(seconds):
    time.sleep(seconds)
def clear_screen():
    os.system("clear")
def intro():
    os.system("clear")
    print("""
    Hey you, you're finally awake. Listen, you have to go to the throne room.
    The king needs you! This village is in grave peril! You leave your house
    in the village and make your way toward the castle to speak with the king.
    At the castle, the king fills you in on the situation. Listen, the evil dragon 
    Death'Heim, from the Darklands to the west, is on its way to attack our village.
    I have arranged for you to have a weapon of your choice, but you can only choose
    one of them.
    """)
    choice1 = input("""
    Would you like a 'sword' or a 'bow'? """)    
    if choice1 == 'bow':
        elf_warrior()
    elif choice1 == 'sword':
        blacksmith()
    elif choice1 == '67':
        sixseven()
    elif choice1 == 'john marston':
        johnmarston()
    else:
        print("""
    Try again; you must type 'sword or 'bow'.""")
        pause(1)
        intro()
#Defines the intro function.
def elf_warrior():
    clear_screen()
    print(">**********************<")
    print("  🏹ELF WARRIOR SHOP🏹   ")
    print(">**********************<")
    print("""
    Welcome to the Elf Warrior Shop! What would you like to purchase? Oh, what's
    that? A letter from the King? Yes, yes... Everything seems to be in order.
    I'll gladly give you one of my specialty bows for free!""")
    pause(2)
    print("""
    However, I must warn you: this quest the King wants you to go on is
    extremely dangerous. You might not survive this mission. If you would like,
    I can give the King an excuse as to why you are not able to accomplish this
    task.""")
    choice2 = input("""
    The elf merchant is giving you a choice. Would you like to 'fight'
    or 'run'?""")
    if choice2 == 'fight':
        print("""
    A messenger from the King approches you and informs you to go to the
    kingdom. """)
        kingdom()
    elif choice2 == 'run':
        run = input("""
    Game over. You failed to stop the dragon and it took over the entire kingdom.
    Press enter to continue.""")
        if run == '':
            game_over()
        else:
            elf_warrior()
    elif choice2 == '67':
        sixseven()
    else:
        print("Try again; you must type 'fight' or 'run'.")
        pause(1)
        elf_warrior()
#Defines the elf merchant function.
def blacksmith():
    clear_screen()
    print(">**********************<")
    print("   🗡️BLACKSMITH SHOP🗡️   ")
    print(">**********************<")
    print("""
    Welcome to blacksmith shop. You want to buy sword. Me sell you sword. Oh you have
    letter from King. He tell me to give you free weapon. Me give you free sword.""")
    pause(2)
    print("""
    But you listen. What he want you do is very danger. Maybe you live. Maybe not.
    If you want I tell King you not in.""")
    
    choice3 = input("""
    The blacksmith is giving you a choice. Will you 'fight' or 'run'? """)
    if choice3 == 'fight':
        print("""
    A messenger from the King approaches you and informs you to go the the
    kingdom.""")
        kingdom()
    elif choice3 == 'run':
        run2 = input("""
    Game over. You failed to stop the dragon and it took over the whole kingdom.
    Press enter to continue.""")
        if run2 == '':
            game_over()
        else:
            blacksmith()
    elif choice3 == '67':
        sixseven()
    else:
        print("Try again; you must type 'fight' or 'run'.")
        pause(1)
        blacksmith()
#Defines the blacksmith function.
def kingdom():
    clear_screen()
    print(">**********************<")
    print("    👑THE KINGDOM👑      ")
    print(">**********************<")
    print("""
    At the kingdom, you realize Death'Heim is already here. It is ruthlessly slaughtering
    the horde of guards at the kingdom's entrance. It is extremely intimidating, with 
    poisonous spines all over its body, its spike-tipped wings flailing haphazardly.
    You start to realize how right that weapon vendor was when he warned you. However, 
    you're all in now. As you see its huge, lumbering body crushing every single guard, 
    you come to a conclusion.""")
    pause(2)
    choice4 = input("""
    You have a choice. Do you want to swallow you fear and 'attack'
    the dragon, or hide behind a boulder and come up with a 'plan'? """)
    if choice4 == 'attack':
        win = input("""
    You charge forward while Death'Heim is distracted by the final guards,
    managing to attack it right in a vulnerable area. It howls and roars for a minute
    before falling to the ground, defeated. You have killed Death'Heim and saved not
    just your village, but the entire kingdom! Press enter to continue.""")
        if win == '':
            victory()
        else:
            kingdom()
    elif choice4 == 'plan':
        lose = input("""
    As you try to plan out what to do next, Death'Heim carries out a sweeping fire 
    attack, burning you to death. Your lack of courage was your downfall. Press 
    enter to continue.""")
        if lose == '':
            game_over()
    elif choice4 == '67':
        sixseven()
    else:
        print("""
    Try again; you must type 'attack' or 'plan'""")
        pause(1)
        kingdom()
#Defines the kingdom function.
def game_over():
    clear_screen()
    print(">*********************<")
    print("     💀GAME OVER💀     ")
    print(">*********************<")
    try_again = input("""
    You lost the game! Try again? ['yes' or 'no'] """)
    if try_again == 'yes':
        start()
    elif try_again == 'no':
        print("""
    Thanks for playing!""")
        pause(2)
        clear_screen()
    else:
        print("""
    Try again, you must type 'yes' or 'no'.""")
        pause(1)
        game_over()
#Defines the Game Over function.
def victory():
    clear_screen()
    print(">**********************<")
    print("      🎉VICTORY🎉        ")
    print(">**********************<")
    print("""
    After your endeavor, you realize adventuring is kind of your thing. You look
    around the village to see if any other adventures are available. You come
    across a guild: The Adventurer's Guild, led by Fynn Raylenson. Stay tuned
    for Adventure 2: The Adventurer's Guild!""")
    print("""
    Great job! You beat the game and are the hero of the kingdom!""")
    play_again = input("""
    Would you like to play again? ['yes' or 'no']""")
    if play_again == 'yes':
        start()
    elif play_again == 'no':
        print("""
    Thanks for playing Adventure!""")
        pause(2)
        os.system("clear")
    else:
        print("""
    Try again; you must type 'yes' or 'no'.""")  
        pause(1)
        victory()
#Defines the victory function.
def sixseven():
    clear_screen()
    print("You found the secret 6-7 mode! This is an easter egg.")
    six_try_again = input("Press enter to play again.")
    if six_try_again == '':
        start()
    else:
        print("Nope, press enter to try again.")
        sixseven()
#Defines the secret 67 mode
def start():
    os.system("clear")
    print(">**********************<")
    print("      🗡️ADVENTURE🛡️      ")
    print("   THE PYTHON TEXT RPG  ")
    print(">**********************<")
    print("""
    Welcome to Adventure, the Python-based text RPG!
    Note: There is a portion of this game that includes a blacksmith. The
    blacksmith speaks with bad grammar. This is intentional. Please do not use
    it to knock points off the Writing Quality Category.""")
    begin = input("""
    Press Enter to start.""")
    if begin == '':
        intro()
    else:
        print('''
    You must press Enter to start.''')
        pause(1)
        start()  
#Defines the start screen function.
start()
#Runs the game in the terminal
