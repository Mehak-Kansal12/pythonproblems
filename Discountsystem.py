#Q1. Product Discount System
#Create a class Product that stores:
#product name
#actual price
#discount percentage
#Task:
#Make a method that returns the final price after discount.  
class Discount:
    def __init__(self,product,price,discount_percent):
        self.product=product
        self.price=price
        self.discount_percent = discount_percent
    def dis(self):
        discount_amount = self.price * (self.discount_percent / 100)
        return  self.price - discount_amount
A=Discount("milk",40,10)
print(A.product,A.dis())