def example_function(x):
    if x > 0:
        y = x * 2
    else:
        y = x * 3
    return y

for i in range(5):
    result = example_function(i)
    print(f"Result for {i}: {result}")
