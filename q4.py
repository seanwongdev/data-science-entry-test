#task1: create function reversing str
def string_reverse(s):
   #validate if its a string
   if type(s) != str:
      return ("s is not a str")
   
   #reverse string and return
   new = ""
   for char in s:
      new = char + new
   return new
   

#task2: invoke function for scenarios
print(string_reverse("Hello World"))
print(string_reverse("Python"))

   
   
   
   
   
   
"""
Task 1
- Create a function that reverses a given string (s).
- s must be a string.
- Return the reversed string.
"""

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
