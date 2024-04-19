import random

class BaseClass:
    def __init__(self, base_value):
        self.base_value = base_value

    def multiply(self, factor):
        return self.base_value * factor

class DerivedClass(BaseClass):
    def __init__(self, base_value, added_value):
        super().__init__(base_value)
        self.added_value = added_value

    def multiply(self, factor):
        base_product = super().multiply(factor)
        return base_product + self.added_value

def calculate_statistics(data):
    mean = sum(data) / len(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return mean, variance

def random_values(count, start=0, end=10):
    return [random.randint(start, end) for _ in range(count)]

def process_data(values):
    processed = [value * 2 for value in values if value > 5]
    stats = calculate_statistics(processed)
    return processed, stats

if __name__ == "__main__":
    base_obj = BaseClass(10)
    derived_obj = DerivedClass(10, 5)

    base_result = base_obj.multiply(3)
    derived_result = derived_obj.multiply(3)

    data = random_values(100, 1, 20)
    processed_data, statistics = process_data(data)

    print("Base Result:", base_result)
    print("Derived Result:", derived_result)
    print("Processed Data:", processed_data)
    print("Statistics (Mean, Variance):", statistics)
