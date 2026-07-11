# if you want unlimited positional arguments in a function then use *args
# eg:- 
def add(*args):
  for n in args:
      print(n)
add(1,2,3,4)

#for keyword arguments use **kwargs
def cal(**kwargs):
    print(kwargs)

cal(add=1,multiply=2)

class Car:
   def __init__(self,**kw):
      self.make=kw["make"]
      self.model=kw["model"]

my_car=Car(make="Nissan",model="GT-R")
print(my_car.make)