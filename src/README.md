# Running Individual Phases (CLI Wrapper)

You can run the different phases of Ocelot individually using the CLI wrapper `src/main.py`.

## 1. Nondeterminism Detection (Step 1)
To run only the nondeterminism detection phase:
```bash
python3 src/main.py detect <dotted.function.name>
```
Output is written in CSV format to `TraceOutput/Trace_<dotted.function.name>.csv`.

## 2. Taint Injection (Step 2 - Phase 1)
To inject taint tracking comments into the source files:
```bash
python3 src/main.py taint <dotted.function.name> Taint
```
To reset/restore the source files to their original state:
```bash
python3 src/main.py taint <dotted.function.name> Reset
```

## 3. Taint Path Tracing (Step 2 - Phase 2)
To trace taint paths from PySA's JSON outputs:
```bash
python3 src/main.py trace --taint-output <pysa-output-json> --project-root <project_root> --annotate
```
* Use `--annotate` to generate the annotated `*_ndtrace.py` source files alongside the original files.
