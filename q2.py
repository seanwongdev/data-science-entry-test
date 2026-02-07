#task 1: function to find and replace
def find_and_replace(lst, find_val, replace_val):
   
   #lst must be a list - i return a str here even tho not part of task for my own ease:
    if type(lst) != list:
      return ("lst is not a list")
      

   
   #replace list
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val   
    return lst
   
   
   
   
#task 2: invoke functions 
print(find_and_replace([1,2,3,4,2,2],2,5))
print(find_and_replace(["apple", "banana", "apple"], "apple", "orange"))

#just additional testing for fun
print(find_and_replace({"fruits":["apple","banana"]}, "apple", "orange"))
   


"""
Task 1
- Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
- lst must be a list.
- Return the modified list.
"""

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"
