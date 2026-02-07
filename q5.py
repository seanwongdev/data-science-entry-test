#task1: function to check divisibility
def check_divisibility(num, divisor):
    
    #validate numeric for arguments
    if (type(num) != float and type(num) != int) or (type(divisor) != float and type(divisor) != int):
      return "Both num and devisor must be numeric"
    
    #if divisor is 0
    if divisor == 0:
        return False
    else:
    #check divisibility using modulus
        return num % divisor == 0
   
    
    

#task2: invoke function for scenarios
print(check_divisibility(10,2))
print(check_divisibility(7,3))

#checking for non numeric and zero
print(check_divisibility("hi",3))
print(check_divisibility(3,0))
    
"""
Task 1
- Create a function to check if the number (num) is divisible by another number (divisor).
- Both num and divisor must be numeric.
- Return True if num is divisible by divisor, False otherwise.
"""

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3
