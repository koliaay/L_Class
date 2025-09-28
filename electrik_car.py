from L_Class.car import Car

import os
import sys
from pprint import pprint 

class Battery():
	def __init__(self, battery_size=75):
		self.battery_size = battery_size

	def describe_battery(self):
		print(f"The car has a {self.battery_size} -kWh battery.")

	def get_range(self):
		if self.battery_size == 75:
			range = 260
		elif self.battery_size ==100:
			range = 315
		else:
			range = 300

		print(f"This car can go about {range} miles on a full charge.")

	def upgrade_battery(self):
		if self.battery_size!=85:
			self.battery_size=85
			print(f'Ємність акамулятора рівна {self.battery_size}')

		else:
			print(f'Ємність акамулятора рівна {self.battery_size}')


class ElectricCar(Car):
	def __init__ (self, make, model, year):
		super().__init__(make, model, year)
		self.battery = Battery()

	def fill_gas_tank(self):
		'''В електромобіля не має бензобака'''
		print("This car doesn`t need gas tank!")

pprint(sys.path) #Показує пілключкеі шляхи і модулі