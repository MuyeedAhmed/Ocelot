import sys
import linecache
import pandas as pd
from sklearn.cluster import AffinityPropagation

# Initialize a list to store the trace information as dictionaries
trace_data = []

def trace_function(frame, event, arg):
    global trace_data  # Declare trace_data as a global variable

    if event == 'call' and frame.f_code.co_filename.endswith('.py'):
        filename = frame.f_code.co_filename
        lineno = frame.f_lineno

        try:
            line_content = linecache.getline(filename, lineno).strip()
        except Exception as e:
            line_content = f"Error retrieving line content: {e}"

        trace_data.append({'Filename': filename, 'LineNo': lineno, 'LineContent': line_content})

    return trace_function

def main():
    sys.settrace(trace_function)

    X = np.array([[1, 2], [1, 4], [1, 0],
               [4, 2], [4, 4], [4, 0]])
    clustering = AffinityPropagation(random_state=5).fit(X)
    
    sys.settrace(None)
    
    trace_df = pd.DataFrame(trace_data)
    trace_df.to_csv("AP.csv")


if __name__ == "__main__":
    main()


