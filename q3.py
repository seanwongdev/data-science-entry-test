#task1: create function to update dictionary
def update_dictionary(dct, key, value):
    #validate dct is dictionary, return str for my own ease of reading
    if type(dct) != dict:
        return "dct is not a dict"
    
    #if key exists in dct, then print 
    if key in dct:
        print(dct[key])
    #update value
    dct[key] = value
    #return dictionary 
    return dct
    

#task2: invoke function for following scenarios
print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))  
    
    
    
    
    
    
    



"""
Task 1
- Create a function that updates a dictionary (dct) with a new key-value pair.
- If the key already exists in dct, print the original value, then update its value.
- Return the updated dictionary.
"""

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
