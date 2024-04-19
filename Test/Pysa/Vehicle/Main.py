from car import Car
from boat import Boat
from plane import Plane

car1 = Car("Ford", "Mustang") #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747") #Create a Plane object

year = input("Year? ")
print(car1.brand)
print(car1.model)
car1.set_year(year)
car1.get_year()

boat1.set_year()
b_y = boat1.get_year()
print(b_y)
    

'''
{
  "site_package_search_strategy": "pep561",
  "source_directories": [
    "."
  ],
  "taint_models_path": [
    "."
  ],
  "search_path": [
    "../../../stubs/"
  ],
  "exclude": [
    ".*/integration_test/.*"
  ]
}
'''