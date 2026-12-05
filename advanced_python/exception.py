# try:   
#   a=int(input("enter number:"))
#   print(a)
# except Exception as e:
#     print(e)
#     print("thank you")
# except ValueError as v:
#     print(v)    


# try:
#     a=int(input("enter number"))
#     b=int(input("enter second number"))
#     c=a/b
#     print(c)
# except Exception as e:
#     print(e)
#     print("number cant divided by zero")



# a=int(input("enter a number"))  #raising exception
# b=int(input("enter second number"))
# if (b==0):
#     raise ZeroDivisionError("hey user b can't be zero")
# else:
#     print(f"division of a/b is {a/b}")
    
  
  
try:
    a=int(input("enter number"))
    b=int(input("enter second number"))
    c=a/b
    print(c)
except Exception as e:
    print(e)
    print("number cant divided by zero") 
finally:
    print("hey,end the program")      
    
    