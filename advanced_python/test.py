# a=37
# b=5
# print("remainder when a is divided by b is",a%b)
# print(a>b)

# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# print("a is greater than b:",a>b)

# e=0 or 1
# print(e)

# a=1 and 0
# print(a)

# r="rajnish"
# print(r[0:3])
# print(r[0:])
# print(r[:5])
# print(len(r))
# print(r[-7:-4])
# print(r[1:6:2])# after skipping the value
# print(r.endswith("isha"))
# print(r.startswith("ra"))
# print(r.find("ish"))#find words
# print(r.replace("nish","u")) #replace words


# name=input("enter name:")
# print("good morning,",name)
# print(f"good morning,{name}")

# name="ram is a good boy  but he is honest"
# print(name.find("  "))
# print(name.replace("ram","hari"))


# letter="Dear rajnish , this python course is nice.Thank you!!"
# print("Dear rajnish,\n\t this python course is nice.\nThank you!!! ")

# #list
# friends=["apple","banana",4,"oop",78]
# print("first fruits:",friends[0]) #display item in list
# friends[2]="grapes"#changing an element
# print(friends)
# print(friends.append("sonu")) # Adding item in list
# print(friends.remove("apple")) # removing item in list
# print(friends)


# # tuple
# colors=("red","green","yellow")
# print("first colours is:",colors[0])
# print(f"first color is:{colors[0]}")
# print("colours :",colors)

# l=[1,2,5,3,8]
# print(type(l))
# # print(l.sort())
# # print(l)
# # print(l.reverse())
# # print(l)
# l.insert(2,55)
# print(l)
# l.pop(3)
# print(l)


# t=(4,5,4,2,0)
# print(t.count(4))
# print(t)
# print(t.index(0))
# print(t[0]) 

# #dictionary
# student={
#     "name":"aadi",
#     "age":3,
#     "address":"loharpatty"
# }
# #accessing value
# print(student["name"])
# #accessing a new key value pair
# student["gender"]="male"
# print(student)
# #updating a value
# student["age"]=4
# print(student)
# #removing an item 
# print(student.pop("gender"))
# # print(student["gender"])


#set
# fruits={"apple","banana","mango"}
# print(fruits)
# print(type(fruits))
# fruits.add("littchi")
# fruits.remove("banana")
# print(fruits)
# print("watermelon" in fruits)

# a={1,2,3}
# b={3,4,5}
# print(a|b) #union
# print(a.union(b))
# print(a & b) # intersection
# print(a-b) #difference
# print(type(a))
# print(len(a))
# print(a.remove(2))
# print(a) 

# student={
# "pani":"water",
# "chini":"sugar",
# "khoo":"eat"
# }
# word=input("enter you want to meaning of english:")
# if(word in student):
#  print(student[word])
# else:
#     print("invalid meaning,try to next meaning:") 

# s=set()
# s.add(45)
# s.add("rajnish")
# print(s)


# s={[1,5,3,4]}
# s.add(7)
# print(s)


a=int(input("enter your age:"))
if(a%2==0):
    print("even number.")
if(a>=18):
    print("you are eligible to vote")
elif(a<0):
    print("invalid age")
else:
    print("you are young") 
print("end of program")               




