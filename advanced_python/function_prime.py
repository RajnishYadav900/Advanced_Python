def prime(num1):
    if(num1<=1):
        #print("not prime number")
        return False
    else:
        for i in range(2,num1):
            if(num1%i==0):
                return False
                # print("not prime.")
                break
        else:
            # print("number is prime")
            return True
            
a=int(input("enter any number to check prime or not:")) 
if(prime(a)):
    print("prime number:")
else:
    print("not a prime number.")    
                   