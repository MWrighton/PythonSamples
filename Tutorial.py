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

# Read = default setting for open
# Text = default setting for open
# No need to specify
file = open("TestTextFile.txt")
print(file.read())

# This displays a blank line because the pointer is at the end
print(file.readline())

# Done with the file, don't forget to close it
file.close()

# Using 'with' - should auto-close the file
with open("TestTextFile.txt") as file2:
  print(file2.read())

# Prints the first 5 characters
with open("TestTextFile.txt") as file2:
  print(file2.read(5))

# Create a new file
newFile = open("NewFile.txt", "x")

# Write content to the file
with open("NewFile.txt", "w") as newFile:
  newFile.write("Write content to the file")

with open("NewFile.txt") as newFile:
  print(newFile.read())

# Overwrite the content of the file
with open("NewFile.txt", "w") as newFile:
  newFile.write("Put different text in the file")

with open("NewFile.txt") as newFile:
  print(newFile.read())

# Delete the new file so the sample code can run on subsequent tests 
# without throwing a fit because the 'new' file already exists
# os needs to be imported to delete files
import os
if os.path.exists("NewFile.txt"):
  os.remove("NewFile.txt")
else:
  print("404 - file not found")

# Variables don't have any special declaration in Python
variable1 = 1
variableName = "Luke"

print(variable1)
print(str(variable1))
print(int(variable1))
print(float(variable1))

print(type(str(variable1)))
print(type(int(variable1)))
print(type(float(variable1)))

var1 = 'strings can use single or double quotes'
Var1 = 123456

# Variable names are case sensitive! var1 != Var1
print(var1)

# Multiple variables can be assigned at the same time
varOne, varTwo, varThree = 1,2,3
print(varOne)
print(varTwo)
print(varThree)

# Assign all variables to the same value at once
varOne = varTwo = varThree = 4
print(varOne)
print(varTwo)
print(varThree)

# Print multiple variables at the same time
print(varOne, varTwo, varThree) # Outputs 4 4 4
print(varOne + varTwo + varThree) # Outputs 12

varOne, varTwo, varThree = "one", "two", "three"
print(varOne + varTwo + varThree) # Outputs onetwothree

# Define a function
def newFunc():
  print("Blast off in " + varThree, varTwo, varOne)

# Run the function
newFunc()

# Display text from global and local function variable
testGlobal = 8

def testGlobalFunc():
  testGlobal = 9
  print(testGlobal)

testGlobalFunc() # prints 9

print(testGlobal) # prints 8

# global keyword
testGlobal2 = 7

def testGlobalFunc2():
  global testGlobal2
  testGlobal2 = 6
  print(testGlobal2)

testGlobalFunc2() # prints 6

print(testGlobal2) # prints 6

# Data types in Python
# Each of these has their own constructor
# String
# Strings are arrays
# There is NOT a char type, it's just a string with one character in it
a = "Hello" # str
# Number types in Python: int, float, complex
b = 1 # int
c = 2.0 # float - can also use e, EX: 6e4
d = 1j # complex - the 'j' is equivalent to the imaginary 'i' but is a j because of reasons outside the scope of this exercise

e = ["turkey", "mashed potatoes", "gravy"] # list
f = ("turkey", "mashed potatoes", "gravy") # tuple
g = range(6) # range of numbers between 0 and the number listed
h = {"day" : 1, "era" : "Year of Our Lord"} # dict - for key-value pairs
i = {"maxima", "moschata", "pepo", "mixta"} # set
j = frozenset({"maxima", "moschata", "pepo", "mixta"}) # frozenset - an immutable, hashable set
k = True # boolean
l = b"Cucurbita" # byte
m = bytearray(4) # bytearray
n = memoryview(bytes(5)) # Memoryview - provides direct access to an object's memory without copying it
o = None # Nonetype - indicates no value, similar to null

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

# String length
print(len(string1))

# Check for the existance of a substring:
print("Hello" in string2)

# Check for the NON-existance of a substring:
print("Pastry" not in string2)

# If statement
if "Pastry" not in string2:
  print("This is not about baking.")