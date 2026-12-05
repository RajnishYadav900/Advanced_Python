import phonenumbers
from phonenumbers import geocoder
phone_number1=phonenumbers.parse("+9779807891434")
phone_number2=phonenumbers.parse("+917294536271")
phone_number3=phonenumbers.parse("+97454687215")
phone_number4=phonenumbers.parse("+9779803019818")
print("\nphone numbers location\n")
print(geocoder.description_for_number(phone_number1,"en"))
print(geocoder.description_for_number(phone_number2,"en"))
print(geocoder.description_for_number(phone_number3,"en"))
print(geocoder.description_for_number(phone_number4,"en"))