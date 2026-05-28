'''
Armstrong number example: number = 153, digits in number = 3
if sum of each digits powered by len or digits in number is equal to given num then the number is armstrong number.
1^3 + 5^3 + 3^3 = 153 
'''

def is_armstrong_number(num:int)->bool:
    digits_in_num = 0
    temp = num

    while temp>0:
        digits_in_num += 1
        temp = temp//10

    temp = num
    result = 0

    while temp>0:
        rem = temp%10
        result += (rem**digits_in_num)
        temp = temp//10

    if num == result:
        return True
    
    return False

# Execution:
num = int(input("Enter the number:"))
print(f"{num} is a armstrong number? :{is_armstrong_number(num)}")
    
# Time complexity :- O(log10(n))
# Space complexity :- o(1)