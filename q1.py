#Task 1
def swap(x, y):
    #check if x and y are int / floats 
    if not ((type(x) == int or type(x) == float) and (type(y) == int or type(y) == float)):
        return -1   
    
    # swap x and y
    else:
        x = x + y
        y = x - y
        x = x - y

    #print results
    print(x,y)   
        

#Task 2: invoke output   
print(swap("Apple",10))
swap(9,17)






"""
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
