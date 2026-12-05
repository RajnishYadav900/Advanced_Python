class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Method to return area of rectangle
    def area(self):
        return self.length * self.width

    # Operator overloading for '>' to compare areas
    def __gt__(self, other):
        return self.area() > other.area()


# Creating two rectangle objects
r1 = Rectangle(10, 5) 
r2 = Rectangle(8, 7)

# Printing areas
print("Area of Rectangle 1:", r1.area())
print("Area of Rectangle 2:", r2.area())

# Comparing rectangles
if r1 > r2:
    print("Rectangle 1 is larger than Rectangle 2.")
else:
    print("Rectangle 2 is larger than Rectangle 1.")
