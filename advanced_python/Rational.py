from math import gcd

class Rational:
    def __init__(self,numerator:int, denominator:int):
        if denominator == 0:
            raise ValueError("denominator cannot be zero.")
        common = gcd(numerator,denominator)
        self.numerator=numerator
        self.denominator=denominator
        
    def __eq__(self,other):
        if isinstance(other, Rational):
           return self.numerator * other.denominator == other.numerator* self.denominator
        return False
    
r1=Rational(1,2)
r2=Rational(2,5)
if(r1==r2):
    print("equals")
else:
    print("not equals")  




            