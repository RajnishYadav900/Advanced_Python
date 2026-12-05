num=int(input("enter number:"))
if(num<=1):
    print("not prime number.")
else:
    for i in range(2,num):
        if(num%i==0):
            print("not prime number.")
            break
    else:
        print("prime number:",num)   


# for num in range(3,101):
#     for i in range(3,num):
#         if num % i==0:
#             break
#     else:
#         print(num)    