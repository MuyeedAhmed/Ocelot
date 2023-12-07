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


import sys
import linecache

def trace_func(frame, event, arg):
    if event == 'line':
        filename = frame.f_code.co_filename
        line_number = frame.f_lineno
        line_content = linecache.getline(filename, line_number).strip()
        print(f"Executing line {line_number} in file {filename}: {line_content}")

    return trace_func

# Enable tracing
sys.settrace(trace_func)

# Your code here

# Disable tracing when done
sys.settrace(None)