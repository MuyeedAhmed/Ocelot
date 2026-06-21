# Variable Determinism Checker & ND Kernel Extractor

This tool automates variable nondeterminism analysis and extracts the "ND Kernel" (the propagation path from nondeterministic sources to code output/sinks). It supports dynamic nondeterminism detection, automated taint injection, PySA static taint analysis, and clean sliced kernel source file generation.

---

## Installation & Setup

### Local Setup
Install the dependencies:
```bash
pip install -r requirements.txt
```

### Docker Setup
Build the Docker image:
```bash
docker build -t var-determinism-checker .
```

---

## Running the Unified Workflow (ND Kernel Extractor)

The tool provides an end-to-end runner (`NDK.py`) that orchestrates the entire analysis in one step:

```bash
python3 NDK.py --target <dotted.function.name> --project-dir <project_directory>
```

### Running the Sample Project
A sample target is provided in the `sample_project/` folder:

```bash
python3 NDK.py --target sample_module.target_function --project-dir sample_project
```

*   **Output Location**: The clean, annotated kernel file (with `# ndtrace:` inline comments outlining the propagation path from nondeterministic sources to the sink) will be written to the **`KernelOutput/`** folder (e.g., `KernelOutput/sample_module_ndtrace.py`).
*   **Temporary Cleanups**: All intermediate source code instrumentations and type/taint stubs are automatically reverted at the end of the run.

---

## CRITICAL: PySA Sink Requirement for Output/Label Tracing

To trace how nondeterminism propagates to the outputs/labels of your program:

> [!IMPORTANT]
> **You must ensure that your final output/label is passed to a supported PySA sink function.**
> 
> PySA is a static taint analysis engine that only tracks data flowing from a **Source** to a **Sink**. If your function returns a value or updates an output/label variable but never passes it to a sink, PySA's engine will consider the flow incomplete and will **not** find any propagation path.
> 
> By default, the checker is configured to treat the shell command execution `subprocess.getoutput(cmd)` as the Sink.
> To support the PySA search, you should temporarily modify your code to pass the target output or label variable to a sink call, such as:
> ```python
> # Example: Force the output/label variable to act as a sink
> subprocess.getoutput(output_label)
> ```

---

## Running Individual Phases (CLI Wrapper)

If you wish to run the phases individually, use `main.py`:

### 1. Nondeterminism Detection
```bash
python3 main.py detect <dotted.function.name>
```
Output is written to `TraceOutput/Trace_<dotted.function.name>.csv`.

### 2. Taint Injection
```bash
# Add taint instrumentation
python3 main.py taint <dotted.function.name> Taint

# Reset/restore original source files
python3 main.py taint <dotted.function.name> Reset
```

### 3. Taint Path Tracing
```bash
python3 main.py trace --taint-output <pysa-output-json> --project-root <project_root> --annotate
```
*   `--annotate` generates the annotated `*_ndtrace.py` source files alongside the original files.
