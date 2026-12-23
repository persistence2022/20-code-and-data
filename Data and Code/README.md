# Data and Code

## Compact calculations

For the same floating-point reduction order as the tabulated replay, set `OPENBLAS_NUM_THREADS=1` before starting Python. Different BLAS configurations can change the last digits of a sum.

[Download the compact archive](https://github.com/persistence2022/20-code-and-data/releases/download/jacket-fatigue/Jacket-fatigue-example.zip) and extract it into a new working directory. The first two commands start inside its `Data and Code` folder. They use Python 3.12 with NumPy 2.3.5.

```text
python -B Layouts/sections.py
python -B Layouts/transition.py
```

The first calculation evaluates the four-point layout under cathodic protection and the added point on M59. The second evaluates the endpoint comparisons in Section S17.5. The three rows of annual surpluses refer to air, cathodic protection and free corrosion. The input record order follows increasing wind speed with realizations 7, 8 and 9 at each speed.

The compact archive includes the two-brace shell arrays and individual record scores. From its JunctionControls folder, run python -B results.py and python -B all_shares.py .. to recover the stress profiles and compare the two ends across all exposure shares.

To compare the three layouts across the sampled points and evaluate the local stress calculations, run the following commands from the compact Data and Code folder. The first uses NumPy 2.5.5 and SciPy 1.18.1. The second requires NumPy.

    python -B ExposureExtension/grid.py ../exposure
    python -B StressTransfer/transfer.py --tables-only --out ../stress

Run the following command from the compact Data and Code folder to compare shortlists and assess the two alternatives for each operating state. The results cover 2,048 combinations of replacement records.

    python -B Shortlists/selection.py ../selection

The compact example also supplies the record scores for the geometry-based factor comparison and the paired temperature calculations. Start in Data and Code and use the following commands with Python 3.12, NumPy and SciPy.

    python -B FactorBasis/factor_basis.py --tables --output ../factors
    python -B JointReplay/tables.py ../joint --braces-only
    python -B JointReplay/placement.py ../joint --braces-only
    python -B JointReplay/tables.py ../joint
    python -B JointReplay/placement.py ../joint
    python -B JointReplay/tables.py ../joint --close-at-leg
    python -B JointReplay/placement.py ../joint --close-at-leg

The three pairs of commands process stored record scores. In the first case the braces provide the loads. The second case adds the upper-leg actions. In the third case equilibrium of the lower leg and both braces determines the upper-leg load at the joint. Use the full dataset to recalculate response histories, local shell fields and continuous angular bounds.

## Full data and programs

[retrieve.py](retrieve.py) uses the Python standard library (3.11 or newer). Keep [assets.json](assets.json) beside the script. Run the following command in the folder containing these two files. Choose short paths and a new output directory. The full download and the extracted data together require approximately 76.1 GB of disk space. Allow extra space for analysis outputs.

```text
python -B retrieve.py jacket --cache archives
```

The script downloads 134 files from the [data release](https://github.com/persistence2022/20-code-and-data/releases/tag/jacket-fatigue), checks the SHA-256 digests, extracts the ZIP archives and joins the numbered parts of each large measurement file. It checks the resulting 3,024 files against the embedded file list and byte counts. The compact archive is a separate alternative. The Joint-upper-leg and Joint-lower-leg archives contain the action histories. Joint-shell contains the local shell fields and model geometry. Extract all archives using the script so that the histories, fields and numerical analysis programs share a single directory tree. GitHub's automatic source archive contains the download tools. The simulation and measurement data are release assets.

Restart the command with the same cache after a connection failure. Completed archives are reused after verification. When all 134 files are already in the cache, add `--offline`. To fetch only the compact example, select a different output directory and add `--compact`.

## Analysis

Change to `jacket/Data and Code` and start with the included guide and the package integrity calculation.

```text
python -B verify_package.py
```

The complete package includes the following entry points.

- `Shortlists/README.md` describes equal-budget comparisons and the replacement of records within operating states.
- `FactorBasis/README.md` documents the component stress factors and the effects of the choice of factors on the fatigue ranking.
- `JointReplay/README.md` describes the local finite element models, temperature-dependent material properties and paired fatigue calculations at welded intersections.
- `ExposureExtension/README.md` describes the grid comparisons, changes in the set of candidate records and continuous angular bounds.
- `StressTransfer/README.md` covers the stress range example, component profiles and local fixed angles.
- `Sources.md` and `Licences` identify the reference turbine, jacket, software inputs and the terms for third-party materials.
- `Holdout/README.md` describes the 11 new seed pairs and two paired aerodynamic substitutions. The corresponding raw fields and responses are in Holdout/streams.
- JunctionControls and StressScenarios contain the shell comparison, differential factor tests and state frequency calculations.
- `Simulation/README.md` describes the operating cases, seeds and full wind fields. `Analysis/inputs/response` contains the complete response streams.
- `Finite elements/README.md` describes the shell models and specimen calculations.
- `Supplement/README.md` and `Supplement/Evidence.csv` connect the supplementary tables and panels to their numerical sources.
- `Layouts/README.md` and `OperatingSensitivity/README.md` give the inputs for fixed-point comparisons, stress perturbations and exposure changes.
- `Supplement/inputs/observation/SOURCE.md` describes the processing of the [Aventa AV-7 measurements by Chatzi and colleagues](https://doi.org/10.5281/zenodo.8223010) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The ten raw HDF5 files retain their original contents.

The editable artwork accompanies the article. Numerical figure inputs and analysis programs are included with the complete dataset.
