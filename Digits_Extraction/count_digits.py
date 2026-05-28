# Count number of digits in a Integer/number.
from math import *
def count_digits_in_num(num:int)->int:
    count = 0
    while num>0:
        count += 1
        num = num//10 
    
    return count

# Alternate approach
# def count_digits_in_num(num:int)->int:
#     return floor(log10(num)+1)

# Execution
num = int(input("Enter the number:"))
print(f"{num} have {count_digits_in_num(num)} digits.")

# Time complexity :- O(log10(n))
# Space Complexity :- O(1)