#!/usr/bin/env python3
"""
Created by: Nathan
Created on: Dec 10, 2026
This is a program that calculates the average of a list of numbers
"""


from os import name
import time
import random


def location() -> None:
    locations = ["forest", "desert", "Ice mountain"]  # different locations for the player to be in
    indice = 0  # just to keep track of the location index
    chance = random.randint(0, 100) # random number to determine the random location
    if chance < 50:
        print(f"You find yourself in a {locations[0]}. \U0001F343")
        indice = 1
        location_name = locations[0]
    elif chance < 80:
        print(f"You find yourself in a {locations[1]}. \U0001F3DC\uFE0F")
        indice = 2
        location_name = locations[1]
    else:
        print(f"You find yourself in a {locations[2]}. \U0001F976")
        indice = 3
        location_name = locations[2]
    return indice

def main() -> None:
   speech_1 = ["Welcome", " ", "To", " ", "B", "o",
           "o", "n", "W", "o", "r", "l", "d", "!", "\U0001f600", "\n"]
   wait_1 = [".", ".", ".", "\n"]
   ask_name = ["Sorry,", " ", "I", " ", "don't", " ", "know", " ", "your",
           " ", "name!", "\n", "What's", " ", "Your", " ", "name", " ",
           "again", "?", "\n"]


   print("Narrator: ", end="")
   for i in speech_1:
       print(i, end="", flush=True)
       time.sleep(0.09)
   for a in wait_1:
       print(a, end="", flush=True)
       time.sleep(0.6)
   for b in ask_name:
       print(b, end="", flush=True)
       time.sleep(0.09)
       continue

    # input name from user
   name = input("\nEnter your name: ")
   greetings = ["Nice", " ", "to", " ", "meet", " ", "you", ",", " ", name, "!", "\n"]
   for c in greetings:
       print(c, end="", flush=True)
       time.sleep(0.09)
   location_index = location()

   if location_index == 1:
       time.sleep(0.5)
       print("You are in a forest. You see trees and hear birds chirping.")
   elif location_index == 2:
       time.sleep(0.5)
       print("You are in a desert. You see sand dunes and hear the wind blowing.")
   else:
       time.sleep(0.5)
       print("You are in an ice mountain. You see snow-covered peaks and hear the wind howling.")


if __name__ == "__main__":
    main()

