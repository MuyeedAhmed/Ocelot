class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.year = 0

    def move(self):
        print("Move!")
    
    def set_year(self, y):
        self.year = y
        print(self.year)
        

    def get_year(self):
        print(self.year)
        return self.year
    