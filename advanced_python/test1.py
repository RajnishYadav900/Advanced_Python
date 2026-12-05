
# for i in range(1,9):
#     print(i)

# l=[1,5,4,6,2]
# for i in l:
#     print(i)
# else:
#     print("done") 
       

# s="rajnish"
# for i in s:
#     print(i)

# i=1
# while i<=5:
#     print(i)
#     i+=1

# l=[1,"harry",False,"this","raznish",7]
# i=0
# while(i<len(l)):
#     print(l[i])
#     i+=1

# for i in range(100):
#     if(i==9):
#         break
#     print(i)


#multiplication table
# n=int(input("enter a number for multiplicaton:"))
# i=1
# while(i<=10):
#     print(f"{n}*{i}={n*i}")
#     i=i+1


# n=int(input("enter a number to check prime or not:"))
# for i in range(2,n):
#     if(n%i==0):
#           print("not prime")
#           break
# else:
#     print("prime number")


#sum of first n natural number
# n=int(input("enter a number:"))
# i=0
# sum=0
# while(i<=n):
#     sum=sum+i
#     i+=1
# print(sum)


# s="rajnish"
# print(s.replace("nish","u"))

# print(int("32"))
# print(type(str(21.5)))

# def greatest(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     elif(c>a and c>b):
#         return c
# # greatest(5,1,9)
# a=1
# b=4
# c=5
# print(f"greatest number: {greatest(a,b,c)}")


# print("a")
# print("b")
# print("c",end=" ")
# print("d")


# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1)+n
# # sum=5
# n=int(input("enter number:"))
# print(f"sum:{sum(n)}")


# def function(country="nepal"):
#     print("i am from "+country)
# function("australia")
# function()    


# def  my_func(food):
#     for x in food:
#         print(x)
# fruits=["apple","banana","orange"]
# my_func(fruits)        

    
# def function(x):
#     return 5*x
# print(function(3))
# print(function(2))
# print(function(7))

# class employee:
#     name="rajnish"
#     language="python"
#     salary=200000
# ram=employee()
# print(ram.name)

# shyam=employee()
# shyam.name="ritesh"
# print(shyam.salary,shyam.name)  


# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# p=person("rajnish",20)
# print(p.name)
# print(p.age)        


# class employee:
#     language="python"
#     salary=500000
   
#     def getinfo(self):
#        print(f"the language is {self.language}.the salary is {self.salary}")
#     def greet(self):
#         print("good morning.")
#     def re(self):
#         print("welcome to python world")    
# rajnish=employee()
# rajnish.greet()
# rajnish.getinfo()
# rajnish.re()    
 
 
# class employee:
#     language="python"
#     salary=200000
      
#     def __init__(self):
#         print("welcome o dsa life")
#         print("its is one of the best subject")  
    
#     @staticmethod
#     def greet():
#       print("good morning")
    
# rajnish=employee()
# rajnish.greet()
# print(employee.language)
# print(employee.salary)
    
    
# class math:
#     @staticmethod
#     def add(num1,num2):
#         return num1 + num2
# print(math.add(5,8)) 

# class employee:
#     language="python"
#     salary=1000000
#     def getinfo(self):
#         print(f"the language is {self.language}. the salary is {self.salary}")
#     def greet(self):
#         print("good morning , rajnish") 
# rajnish=employee()
# rajnish.getinfo()
# rajnish.greet()  

# class person:
#     def __init__(self,name,age):
#         print("its me rajnish")
#         self.name=name
#         self.age=age
#         # print("object-{self.name} {self.age}")
        
#     def __str__(self):
#         return f"{self.name} {self.age}"
#         # print(f"object-{self.name} {self.age}")
# p=person("aadi yadav",3)
# print(p)


class train:
    def __init__(self,trainNo):
        self.trainNo=trainNo
    def book(self,fro,to):
        self.fro=fro
        self.to=to 
        print(f"ticket is booked in trainNo:{self.trainNo} from {fro} to {to}")
    def status(self):
        print(f"tain no :{self.trainNo} is running on time") 
    def getfare(self,fro,to):
        print(f"ticket fare in train no:{self.trainNo} from {fro} to {to} is {randint(222,5555)}")       
t=train(12568)
t.book("janakpur","jaYnagar") 
t.status()  
t.getfare()     

    
                       
               
    