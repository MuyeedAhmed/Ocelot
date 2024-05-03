import ast

class TypeAwareCallVisitor(ast.NodeVisitor):
    def __init__(self, lines_of_interest):
        self.lines_of_interest = set(lines_of_interest)
        self.calls = {}
        self.instance_types = {}

    def visit_Assign(self, node):
        if isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    self.instance_types[target.id] = node.value.func.id
        self.generic_visit(node)

    def visit_Call(self, node):
        if hasattr(node, 'lineno') and node.lineno in self.lines_of_interest:
            if isinstance(node.func, ast.Name):
                self.calls[node.lineno] = node.func.id
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                instance_var = node.func.value.id
                method_name = node.func.attr
                class_type = self.instance_types.get(instance_var, "UnknownClass")
                self.calls[node.lineno] = f"{class_type}.{method_name}"
        self.generic_visit(node)

# def analyze_specific_lines(code, lines):
#     tree = ast.parse(code)
#     visitor = TypeAwareCallVisitor(lines)
#     visitor.visit(tree)
#     return visitor.calls

# code = """
# from animal import Animal
# from dog import Dog
# from cat import Cat

# def main():
#     dog_name = takeInput()
#     my_dog = Dog(dog_name)
#     print(my_dog.speak())
    
#     cat_name = takeInput()
#     my_cat = Cat(cat_name)
#     my_cat_real_age = int(input("Age: "))
#     print(my_cat.age(my_cat_real_age))    
#     print(my_cat.status(my_cat_real_age))
    
#     animal_name = takeInput()
#     my_animal = Animal(animal_name)
#     print(my_animal.speak())
    
# def takeInput():
#     return input("Name: ")

# if __name__ == "__main__":
#     main()
# """

# # Line of interest
# lines_of_interest = [11, 14]
# calls_on_lines = analyze_specific_lines(code, lines_of_interest)
# print("Function/Method Calls on Specific Lines:")
# for line, call in calls_on_lines.items():
#     print(f"Line {line}: {call}")
