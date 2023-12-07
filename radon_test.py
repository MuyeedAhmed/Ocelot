# test_script.py

class MyClass:
    def __init__(self, x, y, z, m, n):
        self.A = x + y + z
        self.B = x * m * n

    def method(self, a, b):
        result = self.A * a + self.B * b
        return result

def main():
    L = MyClass(1, 2, 3, 4, 5)
    result = L.method(2, 3)
    print(result)

if __name__ == "__main__":
    main()
