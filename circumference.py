class Circle:
    def __init__(self,radius):
        self.radius=radius
    def circum(self):
        return 2*3.14*self.radius
cir=Circle(7)
print("Circumference of circle is",cir.circum())