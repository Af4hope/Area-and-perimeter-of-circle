import math

class Circle:
    def __init__(self, r):
        self.r = r
    
    def area(self):
        print("Area of this circle:", math.pi * self.r * self.r)
    
    def per(self):
        print("Perimeter of this circle:", 2 * math.pi * self.r)

# Object creation
c = Circle(20)
c.area()
c.per()
