# def http_status(status):
#     match status:
#         case 200:
#             return "ok"
#         case 404:
#             return "not found"
#         case 500:
#             return "internal server error"
#         case __:
#             return "unknown status"
# print(http_status(2001))  


dict1={'a':1,'b':2}  #dictionary merged
dict2={'b':3,'c':4}
merged=dict1 | dict2
print(merged)      
            