class Complex:
    def __init__(self,real,img):
        self.__real=real
        self.__img=img
    def __add__(self,other):
        real=self.__real + other.__real
        img=self.__img + other.__img
        return Complex(real,img)
    # def getReal(self):
    #     return self.__real
    def __sub__(self,other):
        real=self.__real-other.__real
        img=self.__img-other.__img 
        return Complex(real,img)   
    def __str__(self):
        if self.__img>=0:
              return f"{self.__real} + {self.__img} i"
        else:
            return f"{self.__real} - {self.__img} i"
        
        
c1=Complex(4,2)
c2=Complex(2,1)

print(c1 + c2)
print(c1 - c2)

# sub_result=c1.subtract(c2)
# sub_result.display()          
            