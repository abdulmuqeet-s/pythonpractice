num = int(input("Enter a number:"))
total = 0
s = num
if num % 10==0:
     while num%10==0:
       num = num//10
       print("new number because last digit(s) is/are zero is:",num)
while s>0:
    s = num % 10
    total = total + s
    num = num//10
print("sum of digits of the given number is",total)


