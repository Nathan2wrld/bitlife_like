
import time
import random
import stats

print("\n\U0001F333You are surrounded by a dense forest.\U0001F333 \U0001F333")
time.sleep(1)
print("\n\U0001F343The trees tower above you, their leaves rustling in the wind.\U0001F343")
time.sleep(1.5)
print("\n\U0001F989You hear the distant sound of birds chirping and the occasional snap of a twig underfoot.\U0001F332")
time.sleep(1.5)
print("\n\U0001F33FThe air is fresh and filled with the scent of pine and earth.\U0001F33F")
time.sleep(1.5)
print("\n\U0001F33FYou feel a sense of calm and wonder as you take in the beauty of your surroundings.\U0001F989")
time.sleep(1.5)

action_1 = ["What", " ", "are", " ", "you", " ", "going", " ", "to", " ", "do", " ", "first", "?"]
print("\n")
for d in action_1:
    print(d, end="", flush=True)
    time.sleep(0.09)

wait_night = ["\U0001F303", " ", "\U0001F319", " ", "\U0001F31C", "\n"]
wait_wood = ["\U0001FAB5", " ", "\U0001FAB5", " ", "\U0001FAB5", "\n"]
wait_food = ["\U0001F356", " ", "\U0001F4A7", " ", "\U0001F41F", " ", "\U0001F34E", "\n"]
wait_forest = ["\U0001F9ED", " ", "\U0001F5FA\ufe0f", " ", "\U0001F6B6", "\n"]
wait_village = ["\U0001F3E0", " ", "\U0001F3D8\ufe0f", " ", "\U0001F3D9\ufe0f", "\n"]

print("\n\n1. Gather wood for a fire! \n2. Look for food and water! \n3. Explore the forest! \n4. Look for a village or other signs of civilization!")
choice = input("\nEnter your choice (1-4): ")

if stats.energy <= 10:  # if the player is too tired to do anything
    print("\n\U0001F62DYou are too tired to do anything. You need to rest and regain your energy.\U0001F62D")
    stats.energy += random.randint(25, 50)
    for e in wait_night:
        print(e, end="", flush=True)
        time.sleep(1)
else:
    while True:
        if choice == "1":  # gather wood
            print("\n\U0001F333You start gathering wood for a fire.\U0001F333")
            time.sleep(1)
            for e in wait_wood:
                print(e, end="", flush=True)
                time.sleep(1)
            mission_wood = random.randint(0, 1)
            if mission_wood == 1:  # successfully gather wood
                print("\n\U0001F333You gather enough wood to start a fire and keep warm.\U0001F333")
                stats.energy -= random.randint(15, 30)
                stats.wood += random.randint(5, 10)
                break
            else:  # fail to gather wood
                print("\n\U0001F62DYou search for wood but can't find enough to start a fire.\U0001F62D")
                stats.energy -= random.randint(10, 20)
                stats.wood += 0
                break

        elif choice == "2":  # look for food and water
            print("\n\U0001F343You start looking for food and water.\U0001F343")
            time.sleep(1)
            for e in wait_food:
                print(e, end="", flush=True)
                time.sleep(1)
            mission_food = random.randint(0, 1)
            if mission_food == 1:  # successfully find food and water
                print("\n\U0001F343You find some berries and a small stream of water to drink from.\U0001F343")
                stats.hunger += random.randint(10, 20)
                stats.energy -= random.randint(10, 20)
                stats.food += random.randint(5, 10)
                stats.stuffs.append("berries")
                stats.stuffs.append("water")
                stats.xp += random.randint(0, 5)
                break
            else:  # fail to find food and water
                print("\n\U0001F62DYou search for food and water but can't find any.\U0001F62D")
                stats.hunger += random.randint(10, 20)
                stats.energy -= random.randint(10, 20)
                break

        elif choice == "3":  # explore the forest
            print("\n\U0001F333You start exploring the forest.\U0001F333")
            time.sleep(1)
            for e in wait_forest:
                print(e, end="", flush=True)
                time.sleep(1)
            mission_explore = random.randint(0, 1)
            if mission_explore == 1:  # successfully explore the forest
                print("\n\U0001F333You find a hidden path that leads to a beautiful waterfall.\U0001F333")
                stats.energy -= random.randint(10, 20)
                stats.xp += random.randint(0, 5)
                break
            else:  # fail to explore the forest
                print("\n\U0001F62DYou get lost in the forest and can't find your way back.\U0001F62D")
                stats.energy -= random.randint(15, 30)
                break

        elif choice == "4":  # look for a village or other signs of civilization
            print("\n\U0001F333You start looking for a village or other signs of civilization.\U0001F333")
            time.sleep(1)
            for e in wait_village:
                print(e, end="", flush=True)
                time.sleep(1)
            mission_village = random.randint(0, 1)
            if mission_village == 1:  # successfully find a village
                print("\n\U0001F333You find a small village where you can rest and resupply.\U0001F333")
                stats.energy -= random.randint(10, 20)
                stats.xp += random.randint(0, 5)
                break
            else:  # fail to find a village
                print("\n\U0001F62DYou search for a village but can't find any signs of civilization.\U0001F62D")
                stats.energy -= random.randint(15, 30)
                break
        else:
            print("\n\u274CInvalid choice. Please enter a number between 1 and 4.\u274C")
            choice = input("\nEnter your choice (1-4): ")

        # might need to add a while loop to keep asking the player for a valid choice until they enter one