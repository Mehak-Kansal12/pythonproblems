import mymodule
import math as a
from mymodule import greet,add #it means we are using 2 attributes from module (mymodule)
#syntax:from filename import specific function
import config
mymodule.greet("Mehak")
print(mymodule.message)
print(mymodule.add(5,12))
print(config.app_name)
print(config.version)
print(config.developer)
import random
print(random.randint(1,100))
names=["neeraj","Vikas","Aliysa","Falak"]
print(random.choice(names))
