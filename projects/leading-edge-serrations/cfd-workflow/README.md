# CFD campaign automation

These are the scripts and examples from my honours thesis. They illustrate how I scaled a geometry study across Workbench, Fluent and a PBS cluster. To explore a result on an ordinary computer, start with the [wind-tunnel data and standard-library example](../data/README.md).

| Stage | File | Role in the workflow |
|---|---|---|
| Define cases | [CREATE_DATA_TABLE.py](CREATE_DATA_TABLE.py) | Generate a workbook of geometry and flow combinations with tracking fields. |
| Prepare a batch | [NEW_JOB.py](NEW_JOB.py) | Prepare a working directory and associated files for a job. |
| Produce solver jobs | [ARRAY_JOB_GENERATOR.py](ARRAY_JOB_GENERATOR.py) | Generate Workbench journal and PBS submission files for the selected cases. |
| Collect output | [SCRAPE_RESULTS.py](SCRAPE_RESULTS.py) | Collect remote results over SSH/SCP for local processing. |
| Consolidate results | [PROCESS_RESULTS.py](PROCESS_RESULTS.py) | Read the per-case results and update the tracking workbook. |

[Example Workbench journal](ex.%2052_journal.wbjn) · [Example PBS job](ex.%20NACA2412_SIN_W2.5_A0.0025_T0.35_S2_C120mm_41-60_submit.sh) · [Example planning workbook](ex.%20DATA.xlsx)

## Software and execution environment

The workbook is a case plan. Its 67,280 named rows span 841 model names and 80 cases per model. The completion flags and empty result columns in that workbook are distinct from the completed simulations reported in the thesis.

The solver stages depended on the original geometry files, Workbench project, cluster paths, scheduler and ANSYS installation. Solver settings are preserved. Machine-specific paths and account settings are configurable. The workbook and generated journal also reflect different schedule revisions. For example, the third velocity block at index 45 uses 15° in the table generator and 14° in the journal generator. For a published operating condition, use the [thesis](../reports/honours-thesis.pdf) or conference paper. Several scripts write or move files on invocation.

[Back to the wing study](../README.md)

## Workspace settings

Set `CFD_WORKSPACE` to the local CFD directory containing MODELS, RESULTS and SIMULATIONS. Its default is the current directory. The collector reads `CFD_CLUSTER_USER`, `CFD_CLUSTER_HOST` and the remote absolute directory `CFD_CLUSTER_ROOT` from the environment. Pass `CFD_CLUSTER_ROOT` into the PBS job, for example with `qsub -v CFD_CLUSTER_ROOT` followed by the job filename. Workbench journals read the same variable.
