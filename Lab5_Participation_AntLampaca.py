"""
Program Name: Lab5_Participation_AntLampaca.py
Author: Antoni Labsz
Purpose: Assigning Stage of Life to user
Starter Code: None
Date: February 13, 2026
"""

#User asked for input, to determine age
#age = int(input("Please enter your age (Rounded values only): "))
#if/elif and else chain
#print("Stage of life will be for the given age: ")
#the part above is what I was going to use, but realized that the assigmnent asked for something else
#below is the code that the exercise asked for

age = 30

if age <2:
    print("Baby")
elif age <4:
    print("toddler")
elif age <13:
    print("Kid")
elif age <20:
    print("Teenager")
elif age <65:
    print("Adult")
else:
    print("elder")