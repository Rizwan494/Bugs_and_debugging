#def my_function():
#    for i in range(1, 21):  # this will loop from 1 to 20
#        if i == 20:
#            print("You got it")
#my_function()

#from random import randint
#vegetables = ["cabbage", "broccoli", "asparagus", "cauliflower", "corn"]
#veg_index = randint(0, 4)
#print(vegetables[veg_index])

#year = int(input("What's your year of birth?"))
#if year > 1980 and year <= 1994:
#    print("You are a millenial.")   
#elif year > 1994:
#    print("You are a Gen Z.")

# try and except blocks
#try:
#    age = int(input("How old are you?"))
#except ValueError:
#    print("you have entered invalid age, please add in integer.")
#    age = int(input("How old are you?"))
#    if age == 20:
#        print("You can ride over the roller coaster.")
#    else:
#        print(f"Sorry, your age is {age}, you can't ride over the roller coaster.")

#height = 2
#height == int(input("enter your height in cm: "))
#weight = int(input("enter your weight in kg: "))
#print(f"Your height is {height} cm and your weight is {weight} kg.")
#bmi = weight *height
#print(f"Your BMI is {bmi}")

import math
import random
def mutate(a_list):
    b_list = []
    new_item = 0
    for item in a_list:
        new_item = item * 2
        new_item += random.randint(1, 4)
        new_item = new_item +item
        b_list.append(new_item)
        print(b_list)
mutate([1, 2, 3, 5, 8, 13])
        
   