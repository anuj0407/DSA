# Checking a number is a pallindrome or not

def is_pallidrome(num: int)->bool:
    reverse_num = 0
    temp = num
    while temp>0:
        reverse_num = (reverse_num*10) + (temp%10)
        temp = temp//10

    if num == reverse_num:
        return True
    return False

# Execution:
num = int(input("Enter the number:"))
print(f"{num} is a pallindrome? :{is_pallidrome(num)}")

# Time complexity :- O(log10(n))
# Space complexity :- O(1)