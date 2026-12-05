from functools import reduce
# l=[1,2,3,4,5,6]
# square=lambda x:x*x
# sqlist=map(square,l)
# print(list(sqlist)) 


# l1=[2,4,6]
# square=lambda x:x*x
# slist=map(square,l1)
# print(list(slist))

# def square(n):
#     return n*n
# s=[2,3,4,5]
# sqlist=map(square,s)
# print(list(sqlist))


#filter function
# l=[5,9,8,1,4]
# def even(n):
#     if(n%2==0):
#         return True
#     return False
# onlyeven=filter(even,l)
# print(list(onlyeven))




#reduce function
l=[1,2,3,4,5,6]
def sum(a,b):
    return a+b
s=reduce(sum,l)
print(s)