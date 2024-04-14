from vehicle import Vehicle

class Boat(Vehicle):
    def move(self):
        print("Sail!")
        
    def set_year(self):
        self.year = input("Boat Year? ")