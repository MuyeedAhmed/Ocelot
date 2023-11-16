# example_code.py

def calculate_square(x):
    result = x ** 2
    return result

def calculate_cube(y):
    squared = calculate_square(y)
    result = y * squared
    return result

def main():
    num = 5
    X= 0
    e = 8
    num = num+X
    num= num*e
    cube_result = calculate_cube(num)
    print("Cube result:", cube_result)

if __name__ == "__main__":
    main()

# pyan DDG_Test.py --dot > dependencies.dot
# dot -Tpng dependencies.dot -o dependencies.png
