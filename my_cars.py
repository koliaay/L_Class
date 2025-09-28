#from car import Car, ElectricCar
import car
from electrik_car import ElectricCar

my_beetle = car.Car('volkswagen', 'beetle', 2019)
print(my_beetle.get_descriptive_name())

my_tesla = ElectricCar('tesla', 'roadstep', 2019)
print(my_tesla.get_descriptive_name())

my_beetle = car.Car('volkswagen', 'roadstep', 2020)
print(my_beetle.get_descriptive_name())

my_tesla = ElectricCar('tesla', 'roadstep', 2020)
print(my_tesla.get_descriptive_name())
