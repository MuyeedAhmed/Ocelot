# Ocelot - Determinism and Inconsistency Checker

This repository contains the official implementation of the paper:
**"Checking Unsupervised Learning for Nondeterminism and Inconsistency via SMT Solving"** (ICSE 2026).

[![Paper DOI](https://img.shields.io/badge/DOI-10.1145%2F3744916.3787844-blue.svg)](https://doi.org/10.1145/3744916.3787844)
[![Conference](https://img.shields.io/badge/ICSE-2026-orange.svg)](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/316/Checking-Unsupervised-Learning-for-Nondeterminism-and-Inconsistency-via-SMT-Solving)

### Steps
* **Step 1**: Dynamic Analysis: Identifying Nondeterministic (ND) Variables
* **Step 2**: Extracting the Nondeterministic Kernel
* **Step 3**: Checking as SMT Satisfiability



### Paper Citation
Muyeed Ahmed and Iulian Neamtiu. 2026. Checking Unsupervised Learning for Nondeterminism and Inconsistency via SMT Solving. In 2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE ’26), April 12–18, 2026, Rio de Janeiro, Brazil. ACM, New York, NY, USA, 13 pages. https://doi.org/10.1145/3744916.3787844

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

## Running Step 1 & 2

### Dynamic Analysis: Identifying Nondeterministic (ND) Variables

This step runs the target Python algorithm twice under the same inputs, tracking variables dynamically via AST-level instrumentation to detect variables that yield different values across runs.

### Extracting the Nondeterministic Kernel

This step isolates the Nondeterministic Kernel, i.e., the propagation path from the nondeterministic sources to the final program outputs, using Meta's [PySA](https://pyre-check.org/) static taint analysis engine.

### Running the Unified Workflow (Recommended)
You can run both Step 1 and Step 2 in a single unified script ```NDK.py```:

```bash
python3 NDK.py --target <dotted.function.name> --project-dir <project_directory>
```

#### Running the Sample Project
```bash
python3 NDK.py --target sample_module.target_function --project-dir sample_project
```

* **Output Location**: The annotated kernel file is written to `KernelOutput/` (e.g., `KernelOutput/sample_module_ndtrace.py`) with `# ndtrace:` inline comments outlining the propagation path.
* **Instrumentation**: Temporary instrumentation will be added to the target source code and will be reverted automatically at the end of the run.
* To run each phases individually, see [src/README.md](file:///Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/src/README.md).

### PySA Sink Requirement
To trace how nondeterminism propagates to program outputs/labels:
> **Your target output/label variable must be passed to a supported PySA sink function.**
> 
> By default, the tool treats `subprocess.getoutput(cmd)` as the Sink. You should temporarily modify your target code to pass the output variable to this call so PySA can trace the flow:
> ```python
> # Example: Force the output/label variable to act as a sink
> subprocess.getoutput(output_label)
> ```


---

## 3. Checking as SMT Satisfiability (Z3 Encodings)

Z3 SMT encodings for various unsupervised learning algorithms to verify nondeterminism and inconsistency bugs are implementated in the `Z3_Encodings/` directory.

### NonDeterminism Encodings
* Affinity Propagation (AP)
* Isolation Forest (IF)
* K-Means

### Inconsistency Encodings
* Density-Based Spatial Clustering of Applications with Noise (DBSCAN) 
* Hierarchical Agglomerative Clustering (HAC)
* Isolation Forest
* K-Means
* Local Outlier Factor (LOF)

### Verified Regression Tests & Issues

* `RegressionTesting_AP_22217.py`: [scikit-learn PR #22217](https://github.com/scikit-learn/scikit-learn/pull/22217/files)
* `RegressionTesting_AP_28121.py`: [scikit-learn PR #28121](https://github.com/scikit-learn/scikit-learn/pull/28121)
* `RegressionTesting_Kmeans_5d47.py`: [scikit-learn Commit 94d3bd](https://github.com/scikit-learn/scikit-learn/commit/94d3bd42f863e90fbd7ad3659cee17d8b79d931b)
* `RegressionTesting_Kmeans_201.py`: [R-2 Source (Version 2.0.1 - 2.1.0)](https://cran.r-project.org/src/base/R-2/)
* `RegressionTesting_Kmeans_0242.py`: [scikit-learn PR #20200](https://github.com/scikit-learn/scikit-learn/pull/20200/files)
* `RegressionTesting_LOF_e865c.py`: [dbscan Commit e865cd](https://github.com/mhahsler/dbscan/commit/e865cd3766a9a2c0c7220485aeaaf17a59c3c91c)


## Citation

If you find our research helpful, please cite our paper:

```bibtex
@inproceedings{ahmed2026checking,
  author    = {Ahmed, Muyeed and Neamtiu, Iulian},
  title     = {Checking Unsupervised Learning for Nondeterminism and Inconsistency via SMT Solving},
  booktitle = {Proceedings of the 2026 IEEE/ACM 48th International Conference on Software Engineering},
  series    = {ICSE '26},
  year      = {2026},
  pages     = {13},
  location  = {Rio de Janeiro, Brazil},
  publisher = {ACM},
  address   = {New York, NY, USA},
  doi       = {10.1145/3744916.3787844},
  url       = {[https://doi.org/10.1145/3744916.3787844](https://doi.org/10.1145/3744916.3787844)}
}