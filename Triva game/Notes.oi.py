### Output text in the console, we can use the print() function
print()


# The print function can print different types of data like strings and integers.
print("String")
print(10+30)

# We can print multiple things of one print statement by separate them with commas
# By default, The print function will separate the values with some space, nut we can change
#this by providing a seperator argument
print("String", 100+3)
print("String", 100+3, sep="-")
# Sometimes we may want to write quotes in our scripts, If we just put quotations marks, it will cause some errors.
# To fix this we must use escape character. Backspace \. backslash is located underneath tje backspace key.
print("now I can write quotes \"And they will not cause ant problems\"_")

# If we want our text to go to the next line we can use the near line character \n
# By default, the print function inserts a newline at the end, but we can change
# this by providing an ending argument.
print("line 1\n 2\nLine 3")
print("This line should be below Line 3.")

print("Line1" ,end="-")
print("this line should be next to Line 1.")

### Variables ###
#In order to store intersection tp use later in our code, we use variables.
# Variables can contain letters , numbers and underscores, but they must either start with a letter or
#an Underscore, They also cannot be any of the special keywords Like, If, For, def, ect
Bar_1 = "I am Bar _1 "
Bar_1 = "i am bar_1. Case matters"

# In python, we can use fasting to mae it easier to insert variations in the middle
# Of out strings, We create an fasting by placing rhe character (f) before the quotes
#in our string, We then use curly brackets to insert out information
Word=" This sting is stored in a variable word"
num= 7
print(f" Inserting the variable word here {Word} \n Inserting the variable num here")
print(f"We can also insert numbers although variables like this {29}\n0- equations")
print(f"We can also insert stings directly {"This is just extra work"}")

#If your strings are getting too long, you can see hit enter to go down to the next line
# This will only affect tje code. If you want to affect the output in the console.
#You will need to see the newline character.
print("this is long string, but we have to seperated the gray line and should probably be split multiple times and this. I should probably be split into multiple lines. The code would be easier to read. ")


print("Tjis line is really long, But we have separated it into multiple lines to help make reading"
 "our code a lot easier. We did place any new ling characters here, so it will look bad in the console.")

print("This line is also really long, But we seperated it into multiple lines to help kake reading \n"
"our code a lot easier. This time we did place newline character here, as it will look like it does \n")


