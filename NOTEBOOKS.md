# Full qubit control · notebook verification

[Final paper](article.pdf) · [Figure data](figure-data.zip) · [Historical code archive](research-code.zip) · [Runner](check_notebooks.py)

The seven working notebooks now have runnable editions. All 183 archived code cells have corresponding cells in these editions. One new setup cell makes the conventional protocol self-contained. Each notebook runs in a fresh Jupyter kernel with a separate empty working directory and a copy of the figure archive. The checker rejects skipped cells, exceptions and missing or empty exports.

## Run the checks

Use a clean Python 3.12 environment from the repository root.

    python -m pip install -r requirements-notebooks.txt
    python check_notebooks.py

For a single notebook, pass its name without the extension.

    python check_notebooks.py nv_erc

The checker removes temporary outputs after each run. To keep plots, copy one notebook and **figure-data.zip** to an empty folder and run all cells in Jupyter there. Historical variants reuse output filenames. Use an empty folder to avoid overwriting previous plots.

## Execution record

A clean local run on Python 3.14.3 completed all seven notebooks, with 184 code cells and 55 distinct CSV, PNG or PDF files counted across the seven isolated directories. The pinned dependencies target the Python 3.12 CI environment. The working notebooks include alternatives explored during research. A passing execution alone does not establish a scientific match for each alternative.

| Runnable notebook | Code cells | Exports | Main change |
| --- | ---: | ---: | --- |
| [Drive ratio](drive_ratio.ipynb) | 76 | 13 | Fixed colorbar calls and selected cuts from the full 2D sweep |
| [Reference lines](reference_lines.ipynb) | 1 | 2 | Recreates the two analytical curves used for the conventional protocol |
| [Conventional protocol](conventional.ipynb) | 3 | 5 | Uses the 62,500 deposited Figure 7 rows and regenerates the reference curves |
| [Electric field](electric_field.ipynb) | 63 | 19 | Fixed the endpoint index and completed two exploratory loops that did not update the state |
| [Three-state dynamics](three_state_dynamics.ipynb) | 4 | 6 | Generates intermediate population tables before reading them |
| [Pulse maps](heatmap.ipynb) | 21 | 4 | Cached constant-segment propagators and removed a stray character |
| [NV-ERC](nv_erc.ipynb) | 16 | 6 | Solves the echo dynamics, checks all 8,400 Figure 8 values and uses fixed example queries |

## What changed numerically

- For selected time-independent sweeps, the code evaluates the fixed-step RK4 polynomial in the Hamiltonian eigenbasis. The grids retain their original sizes. The two-pulse maps and static field segments use cached matrix exponentials.
- The conventional protocol plots tabulated values from the numerical archive. It does not re-simulate Figure 7 from a microscopic model. The separate reference curves come from the formulas in the working notebook.
- In the historical NV-ERC integrator the signal is frozen during each RK step and the final step of each segment can overshoot its boundary. The revised calculation uses DOP853 with continuous signal phase, exact segment endpoints and all 140 frequencies per drive. The original scalar function is retained for comparison at two points. The plots use the newly calculated populations. An unused CSV read was removed and interactive prompts have default example values.
- In a local run the maximum absolute population difference from the [deposited Figure 8 table](https://zenodo.org/records/23022739) was **2.56 × 10⁻¹¹**. The executable check requires agreement to 10⁻⁹. Independently, **python verify_data.py** checks the characteristic times and normalization of archived population tables.

## Historical archive

The [ZIP](research-code.zip) is unchanged from the first repository release. It preserves the cleaned working versions, including intermediate file dependencies. On the initial clean execution, only the reference lines completed. There were five errors involving a missing CSV, a plotting method and external TeX rendering. The full scalar echo sweep exceeded a 90-second diagnostic window. The updated notebooks remove the external TeX requirement, close finished plots, and keep Spanish research comments and exploratory calculations.

