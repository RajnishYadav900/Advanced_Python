import random

def generate_otp(length):
    if length<=0:
        raise ValueError("otp length must be positive.")
    otp=''.join([str(random.randint(0,9)) for i in range(length)])
    return otp
#example usage
len=int(input("enter the length of otp:"))
otp=generate_otp(len)
# length=int(input("enter the length of otp:"))
print("your otp is otp:",otp)
