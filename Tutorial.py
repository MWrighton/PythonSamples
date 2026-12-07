"""
This is a practice file
In which to learn Python
Here is a multiline comment.
"""
# Here is a single line comment

print('Hello World')

print("This will be concatonated with the next sentence without making a new line.", end=" STOP ")
print("This is the next sentence.")

print(1)
print(1+1)
print(1*3)
print(int(8/2)) # Needs to be converted to an integer or it defaults to a decimal

print("I have been looking for work for", 10000, "years.") # Adds spaces automatically

# Python has to import a module to do random numbers
import random

print(random.randrange(1, 100))

# Multi-line - can be """text""" OR '''text''' 
multiLine1 = """Oh say can you see
By the dawn's early light"""
multiline2 = '''What so proudly we hailed
At the twilight's last gleaming'''
print(multiLine1[3]) # Prints 's'

# No special characters for strings-within-strings as long as they don't match
string1 = "'Hello there!' he said."
string2 = '"Hello there yourself!" she replied.'

# If they do match, use an escape character
string3 = "\"I haven't seen you in a while!\""
string4 = '\'Likewise!\''

# String length
print(len(string1))

# Check for the existance of a substring:
print("Hello" in string2)

# Check for the NON-existance of a substring:
print("Pastry" not in string2)

# If statement
if "Pastry" not in string2:
  print("This is not about baking.")

# Slicing 
print(string2[1:6]) # Prints 'Hello'
# If there is no start index it will start at the beginning of the string
print(string2[:6]) # Prints '"Hello'
# If there is no end index it will go to the end of the string
print(string2[15:]) # Prints 'urself!" she replied.'

# All uppercase
print(string2.upper())

# All lowercase
print(string2.lower())

# Remove whitespace at the BEGINNING and END
string3 = " Someone remove the extra space! "
print(string3.strip())

# Replace part of the string
print(string2.replace("Hello", "Goodbye"))

# Split a string into an array of substrings
string4 = "squash,cucumbers,watermelons,musk melons"
print(string4.split(",")) #using the "," as the separator

# Concatenate strings with the + symbol]
print("These" + " " + "strings" + " " + "will" + " " + "be" + " " + "combined!")

# Text with variables
numOfApples = 1300
newString = f"You have this many apples remaining: {numOfApples}"
print(newString)

cost = 5
newString = f"The apples are ${cost:.2f} dollars per piece"
print(newString)

newString = f"The cost for all the apples combined is ${cost*numOfApples:.2f}"
print(newString)

# Boolean
print(5 > 6) # False
print(5 < 6) # True
print(5 == 6) # False
print(bool(0)) # False

# Test a string for boolean
print(bool("Hello")) # True
print(bool("")) # False
print(bool(" ")) # True (apparently a space counts)

# More empty things that evaluate to False
print(bool(None))
print(bool(()))
print(bool([]))
print(bool({}))

# Functions can return booleans
def returnsTrue() :
  return True

def returnsFalse() :
  return False

print(returnsTrue())
print(returnsFalse())