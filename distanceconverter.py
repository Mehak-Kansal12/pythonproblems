#Q4. Distance Converter
#Create a class Distance storing a value in kilometers.
#Task:
#Write methods to convert it to:
#meters
#centimeters
#millimeters
class Distance_Converter:
    def __init__(self,Distance):
        self.Distance=Distance
    def convert(self):
        in_metres=self.Distance*1000   
        in_centimetres=in_metres*100 
        in_milimetres=in_centimetres*10  
        return in_metres,in_centimetres,in_milimetres
dist=Distance_Converter(10)
print(dist.convert())    

