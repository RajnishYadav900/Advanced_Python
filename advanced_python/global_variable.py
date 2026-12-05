# a=32  #global variaable
def myfun():
    global a
    a=3
    print(a)
myfun() 
print(a)   