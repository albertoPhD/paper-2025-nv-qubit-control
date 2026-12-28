# Full qubit control of the double quantum transition in NV centers for low-field or high-frequency sensing

Alberto López-García and Javier Cerrillo  
*EPJ Quantum Technology* **12**, 52 (2025) · [DOI](https://doi.org/10.1140/epjqt/s40507-025-00358-x)

[Published article (PDF)](article.pdf) · [Research notebooks (ZIP)](research-code.zip) · [Figure data (ZIP)](figure-data.zip) · [Zenodo](https://zenodo.org/records/23022739)

## Figure guide

The links below open runnable editions of the notebooks used during the research. They include intermediate calculations and alternative plots. The [research archive](research-code.zip) preserves the earlier versions with outputs and metadata removed. See the [change log](NOTEBOOKS.md) for the numerical and plotting changes.

| Figure | Calculation | Notebook |
| --- | --- | --- |
| 2 | Spin populations during a double-quantum NOT gate | [Three-state dynamics](three_state_dynamics.ipynb) |
| 4 | Transfer to the −1 state as the two pulse durations vary | [Pulse maps](heatmap.ipynb) |
| 5 | Electric-field dependence of the spin-zero population and characteristic times | [Electric field](electric_field.ipynb) |
| 6 | Drive polarization at fixed electric field, including cuts through the population map | [Drive ratio](drive_ratio.ipynb) · [Related sweeps](electric_field.ipynb) |
| 7 | Conventional Hahn echo as a function of signal frequency and waiting time | [Population map](conventional.ipynb) · [Reference curves](reference_lines.ipynb) |
| 8 | NV-ERC Hahn echo as a function of signal frequency and drive strength | [NV-ERC](nv_erc.ipynb) |

Figures 1 and 3 illustrate the control protocol. The archive contains no separate plotting notebook for either illustration.

The Figure 7 notebook plots the 62,500 deposited samples and calculates the reference curves. The Figure 8 notebook solves the dynamics again and checks all 8,400 populations against the deposited table.

## Run the notebooks

Use Python 3.12. To keep the figures, open one notebook in Jupyter with `figure-data.zip` beside it and run all cells. Use a separate directory for each notebook because several write files with the same name.

```bash
python -m pip install -r requirements-notebooks.txt
python check_notebooks.py
```

The [runner](check_notebooks.py) executes each notebook in a fresh kernel and discards temporary outputs. See [execution notes](NOTEBOOKS.md) for single-notebook commands and validation details.

The published PDF and the data archive are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), subject to the third-party credits in the article.
