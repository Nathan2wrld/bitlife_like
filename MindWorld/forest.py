
import time

print("\n\U0001F333You are surrounded by a dense forest.\U0001F333 \U0001F333")
time.sleep(1)
print("\n\U0001F343The trees tower above you, their leaves rustling in the wind.\U0001F343")
time.sleep(1)
print("\n\U0001F989You hear the distant sound of birds chirping and the occasional snap of a twig underfoot.\U0001F332")
time.sleep(1)
print("\n\U0001F33FThe air is fresh and filled with the scent of pine and earth.\U0001F33F")
time.sleep(1)
print("\n\U0001F33FYou feel a sense of calm and wonder as you take in the beauty of your surroundings.\U0001F989")
time.sleep(1)

action_1 = ["What", " ", "are", " ", "you", " ", "going", " ", "to", " ", "do", " ", "first", "?"]
print("\n")
for d in action_1:
    print(d, end="", flush=True)
    time.sleep(0.09)
