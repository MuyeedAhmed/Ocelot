class TestClass:
    def __init__(self, value):
        self.value = value

    def double_value(self):
        s = self.value * 2
        return s

def compute_sum(a, b):
    result = a + b
    return result

def main():
    obj = TestClass(10)
    doubled = obj.double_value()
    total = compute_sum(doubled, 20)
    print(total)

if __name__ == "__main__":
    main()
