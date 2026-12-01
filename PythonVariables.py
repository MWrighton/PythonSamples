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