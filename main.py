class circle:
    def area(self):
        return 3.14*radius**2

    def perimeter(self):
        return 3.14*radius*2

    def __init__(self, radius):
        self.radius = radius
        
radius = int(input("Enter the radius of the circle: "))

c1 = circle(radius)

print(c1.radius)
print("the radius you entered: ", c1.radius)
print("the calculated area: ", c1.area())
print("the calculated perimeter: ", c1.perimeter())
    
