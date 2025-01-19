import inspect

class MyClass:
    def __init__(self, value):
        self.value = value

    def my_method(self):
        return self.value

def inspect_object(obj):
    # Using dir()
    print("Using dir():")
    print(dir(obj))

    # Filtering to remove private and special methods using dir()
    print("\nFiltered public attributes and methods:")
    public_attrs = [attr for attr in dir(obj) if not attr.startswith('_')]
    print(public_attrs)

    # Using inspect
    print("\nUsing inspect module:")
    members = inspect.getmembers(obj, lambda a: not(inspect.isroutine(a)))
    print("Attributes:")
    print([attr for attr in members if not attr[0].startswith('_')])

    print("Methods:")
    methods = inspect.getmembers(obj, predicate=inspect.ismethod)
    print([method for method in methods if not method[0].startswith('_')])

# Create an instance of MyClass
my_instance = MyClass(10)

# Inspect the instance
inspect_object(my_instance)
