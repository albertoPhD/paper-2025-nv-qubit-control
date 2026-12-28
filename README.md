# Quantum control simulator · NV centers

**When does a microwave pulse stop selecting a single spin transition?** This three-level simulation compares two rectangular pulses in the ground state of a nitrogen-vacancy center in diamond. It includes an offline interactive figure, an analytic cross-check and a timing optimization under amplitude uncertainty.

![Simulated spin populations at a drive of 3 MHz and a Zeeman shift of 1 MHz](preview.svg)

[Download the interactive explorer](https://raw.githubusercontent.com/albertoPhD/quantum-control-simulator/main/explorer.html) · [Model](nv_control.py) · [Tests](test_control.py) · [Publication](https://doi.org/10.1140/epjqt/s40507-025-00358-x)

Save the HTML file and open it locally. Adjust the nominal drive from 2 to 5 MHz and the amplitude error from −10% to +10%. All 147 settings are precomputed with NumPy. The explorer makes no network requests.

## Published paper and original research materials

**A. López-García & J. Cerrillo** · *Full qubit control of the double quantum transition in NV centers for low-field or high-frequency sensing*. EPJ Quantum Technology **12**, 52 (2025).

[Final article · PDF](article.pdf) · [Publisher](https://doi.org/10.1140/epjqt/s40507-025-00358-x) · [Seven runnable notebooks](NOTEBOOKS.md) · [Historical archive](research-code.zip) · [Figure data](figure-data.zip) · [Zenodo record](https://zenodo.org/records/23022739)

The article and figure-data archive are unmodified, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the article for individual third-party credits. The research-code archive contains seven historical notebooks from the project. Filenames were normalized and outputs, metadata, prose, empty cells and a syntactically incomplete cell were removed. The seven [runnable editions](NOTEBOOKS.md) completed **184 code cells** in isolated Jupyter kernels. They include one new setup cell. The revised NV-ERC solver checks all **8,400** populations in Figure 8 against the deposited table. See the [execution record and numerical changes](NOTEBOOKS.md#execution-record) for scope and limitations.

    python -m pip install -r requirements-notebooks.txt
    python check_notebooks.py

Run **python verify_data.py** with the archive beside it to check the Fig. 5 timing identity and normalization of three population tables. Across 104,565 population rows the maximum residual is about 0.000001, consistent with CSV rounding. This is a data consistency check, not an independent reproduction of all figures.

## What the curves measure

At a Zeeman shift of 1 MHz and a nominal drive of 3 MHz, both protocols start in the spin-zero state. A selective π pulse targets the +1 transition using its isolated two-level calibration. NV-ERC drives at the zero-field splitting D and aims to empty the spin-zero state into a coherent superposition.

| Pulse | Duration | P(0) | P(+1) | P(−1) |
| --- | ---: | ---: | ---: | ---: |
| Selective π at D + b | 235.702 ns | 20.79% | 59.71% | 19.51% |
| NV-ERC at D | 179.334 ns | 0% | 50% | 50% |

The selective pulse also populates the neighboring transition because the drive is comparable to the splitting. For NV-ERC both projections are intentional. The green trace sums their populations. **Population transfer alone cannot establish gate fidelity or verify the relative phase.**

## Model and units

In the rotating-wave approximation, the basis is spin zero followed by the symmetric and antisymmetric combinations of the two outer states. With drive phase zero,

$$
H/\hbar=2\pi\begin{pmatrix}
0 & f/2 & 0\\
f/2 & -\delta & b\\
0 & b & -\delta
\end{pmatrix}.
$$

Here $b=\mu B/(2\pi)$, $f=\Omega/(2\pi)$ and $\delta$ is the carrier frequency minus the zero-field splitting, all in MHz. Time is in microseconds. For $\delta=0$ the first complete transfer occurs at

$$
T'=\frac{\arccos(-4b^2/f^2)}{2\pi\sqrt{b^2+f^2/4}},\qquad f\ge 2|b|,\quad f>0.
$$

The selective reference uses $\delta=b$ and $T_\pi=1/(\sqrt{2}f)$. Both curves use the full three-state rotating-frame propagator. The reference duration alone uses the two-level approximation.

## Does retiming help under amplitude errors?

The scan evaluates 4,001 durations from 80% to 120% of the analytic duration. Each score averages transfer over 101 equally weighted amplitude offsets from −5% to +5%, held constant within each pulse.

| Timing rule | Duration | Mean population outside spin zero |
| --- | ---: | ---: |
| Nominal analytic duration | 179.334 ns | 99.812189% |
| Best sampled duration | 179.245 ns | 99.812227% |

The gain is below 0.00004 percentage points. For these parameters the nominal formula is adequate. The optimization concerns one pulse duration and one error model. It does not include decoherence, hyperfine structure, finite rise times or counter-rotating terms.

## Reproduce

Use Python 3.11 or 3.12 in a virtual environment.

    python -m pip install -r requirements.txt
    python -m unittest -v
    python nv_control.py
    python explorer.py

The last command regenerates both figures in the working directory. Tests compare the analytic transfer with numerical diagonalization and check normalization, the drive threshold, weak-drive selectivity, phase independence of final populations and the timing scan.

## Research context

This independent implementation follows Eqs. (1)–(4) and (9) of [López-García et al., EPJ Quantum Technology 12, 52 (2025)](https://doi.org/10.1140/epjqt/s40507-025-00358-x) ([preprint](https://arxiv.org/abs/2407.17461)). The comparison and robustness scan here are illustrative simulations. No experimental data or unpublished laboratory code is included.

