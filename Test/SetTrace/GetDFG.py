import sys

# Data Flow Graph representation
dfg = {}

def safe_repr(value):
    """Safely represent a value for the DFG, avoiding errors on objects that
    can't be directly represented as strings."""
    try:
        return repr(value)
    except Exception:
        return "<unrepresentable object>"

def trace_calls(frame, event, arg):
    if event != 'call':
        return
    code = frame.f_code
    func_name = code.co_name
    if func_name == '<module>':  # Skip module-level since it's not a function
        return
    caller = frame.f_back
    caller_name = caller.f_code.co_name if caller else 'Global'
    dfg.setdefault(caller_name, []).append(func_name)
    return trace_lines

def trace_lines(frame, event, arg):
    if event != 'line':
        return
    code = frame.f_code
    func_name = code.co_name
    if func_name == '<module>':  # Skip module-level since it's not a function
        return
    line_no = frame.f_lineno
    vars = frame.f_locals.copy()  # Copy to avoid modification during iteration
    for var, value in vars.items():
        # Avoid tracing module and function objects to prevent errors
        if isinstance(value, (type(sys), type(trace_lines))):
            continue
        # Use safe_repr to avoid errors when representing values
        dfg.setdefault(func_name + f" (line {line_no})", []).append(f"{var} = {safe_repr(value)}")
    return trace_lines

def trace_program():
    sys.settrace(trace_calls)
    # Import the script you want to trace here; replace 'your_script' with the actual script name
    import Example_DFG  # Make sure 'your_script.py' is in the same directory or in sys.path
    sys.settrace(None)

trace_program()

# Print the Data Flow Graph
for key, value in dfg.items():
    print(f"{key} -> {value}")
