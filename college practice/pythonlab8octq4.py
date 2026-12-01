#######write a python program to check whether a given number is prime or not

print("My name is Mohd Abdul Muqeet gng")


sume=int(input("enter a value here: "))

if sume<=1:

    print("THE NUMBER ISN'T PRIME")

else:
    prime=True

    for i in range(2,sume):
        if sume % i == 0: 
            prime=False
    if prime:
        print("its prime")

    else:
        print("not prime")

print("muqeet bye")
        