"""
Filename: trivia_game.py
Author: < Pedersen, Gert >
Created: <9/11/2025>
Instructor: Holtslander
"""
# score=0
# correct=0

# q1=input("What is the capital of France \n").lower()
# if q1 == "paris":
#     score= score +2
#     correct= correct + 1
# else:
#     if score > 0:
#         score = score -1
# print(score , correct)
print("!Welcome to the most impossible quiz in the world! Rules: DONT use google and if you dont know a answer type idk")
score = 0
correct=0

q1=input(" alright first question, if x+4=100, what is x? \n").lower()
if q1 == "96":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
     score = score -1
print(score,correct)

q2=input(" question 2, Who was the first ever person to climb mount everest? \n").lower()
if q2 == "hillary":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
     score= score -1
print(score,correct)

q3= input(" question 3, What is the name of this highschool that you are in? \n").lower()
if q3 == "osbourn":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
     score= score -1
print(score,correct)

q4= input("question 4, Who is the smartest person in the world? \n").lower()
if q4 == "albert einstein":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
     score= score -1
print(score,correct)

q5= input(" YOUR HALF WAY THERE OOOOOOOOH, question 5 Who made the cell theory \n").lower()
if q5 == "matthias schleiden":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
        score= score -1
print(score,correct)

q6= input(" question 6, What shape has no corners? Just a quick break. :) \n").lower()
if q6 == "circle":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
        score= score -1
print(score,correct)

q7= input(" question 7, What is 28921+45? \n").lower()
if q7 == "28966":
   score= score + 2
   correct= correct + 1
else:
    if score >0:
        score= score -1
print(score,correct)

q8= input(" question 8,How much pages are in the longest book in the world? \n").lower()
if q8 == "4215":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
        score= score -1
print(score,correct)

q9= input("question 9, How much characters (words) are in the longest book? \n").lower()
if q9 == "9.8 million":
    score= score + 2
    correct= correct + 1
else:
    if score >0:
        score= score -1
print(score,correct)
q10= input(" question 10, What is my name \n").lower()
if q10 == "gert":
    score= score + 2
    correct= correct + 1
else:
     if score >0:
         score= score -1
print(score,correct)
print(" Finally, Here is your final score. Congrats! You completed my impossible quiz.")
print(score,correct)

##input##
# to get imformation from the person using the program, we cam use input() function
# the input function will display what we write for it's prompt , then wait for the user to hit
# the enter key
input("Please hit enter")

#by default