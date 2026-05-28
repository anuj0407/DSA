# print all factors/divisor of a number

# def print_factors(num:int)->list:
#     result = []
#     for i in range(1,(num//2)+1):
#         if num % i == 0:
#             result.append(i)
#     result.append(num) # since number is itself a divisor of itself
#     return result

# Time complexity : O(n/2) almost equal to O(n) 
# Space complexity : O(k) k would be total no. of factors

# Optimal solution 
def print_factors(num:int)->list:
    result = []
    for i in range(1, int(num**(0.5))+1): # or we can import sqrt from math
        if num%i == 0:
            result.append(i)
            if num//i != i:
                result.append(num//i)
    return result

# Time complexity : O(sqrt(n)) 
# Space complexity : O(k) k would be total no. of factors
    
# Execution
num = int(input("Enter the number:"))
print(f"Factors or Divisors of {num} is :{print_factors(num)}")
