# import sys
# import linecache

# def trace_func(frame, event, arg):
#     if event == 'line':
#         filename = frame.f_code.co_filename
#         line_number = frame.f_lineno
#         line_content = linecache.getline(filename, line_number).strip()
#         print(f"Executing line {line_number} in file {filename}: {line_content}")

#     return trace_func

# # Enable tracing
# sys.settrace(trace_func)

# # Your code here

# def print_numbers(n):
#     for i in range(1, n+1):
#         print(i)

# # Example usage:
# print_numbers(5)


# # Disable tracing when done
# sys.settrace(None)



import sys
import networkx as nx

G = nx.DiGraph()
call_stack = []
prev_node = ""

def trace_function(frame, event, arg):
    if 'scikit-learn' not in frame.f_code.co_filename:
        return trace_function
    if '_affinity_propagation' not in frame.f_code.co_filename:
        return trace_function
    
    # if event == 'call':
    #     print(f"Calling {frame.f_code.co_name} at line {frame.f_lineno}")
    # elif event == 'return':
    #     print(f"Returning from {frame.f_code.co_name} at line {frame.f_lineno}")
    # elif event == 'line':
    #     print(f"Executing line {frame.f_lineno}: {frame.f_code.co_filename}")
        
    # return trace_function

    line = frame.f_lineno
    file = frame.f_code.co_filename
    function = frame.f_code.co_name
    
    current_node = f"{line}_{file}_{function}"
    
    current_node = f"{line}"
    
    if event == 'call':
        call_stack.append(current_node)
    elif event == 'return':
        if call_stack:
            previous_call = call_stack.pop()
            G.add_edge(current_node, previous_call)
    elif event == 'line':
        global prev_node
        G.add_edge(prev_node, current_node)
        prev_node = current_node
    G.add_node(current_node)
    
    return trace_function



def main():
    # Enable the trace function
    sys.settrace(trace_function)

    import numpy as np
    from sklearn.cluster import AffinityPropagation
    X = np.array([[1, 2], [1, 4], [1, 0],
               [4, 2], [4, 4], [4, 0]])
    clustering = AffinityPropagation(random_state=5).fit(X)

    # Example usage:

    # Disable the trace function
    sys.settrace(None)

if __name__ == "__main__":
    main()
    for edge in G.edges():
        print(edge)
