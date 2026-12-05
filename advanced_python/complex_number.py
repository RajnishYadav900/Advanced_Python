class Complex:
    def __init__(self, a, b):
        self.real = a
        self.imag = b

    def __add__(self, other):
        return Complex(self.real + other.real,
                       self.imag + other.imag)

    def __mul__(self, other):
        r = self.real * other.real - self.imag * other.imag
        i = self.real * other.imag + self.imag * other.real
        return Complex(r, i)

    def __neg__(self):
        return Complex(-self.real, -self.imag)

    def __str__(self):
        if self.imag >= 0:
            return f"{self.real} + {self.imag}i"
        else:
            return f"{self.real} - {-self.imag}i"
        
c1=Complex(2,3)        
c2=Complex(1,4)

print("Addition:",c1+c2)        
print("Multiplication:",c1*c2)        
print("Negation:",-c1)        