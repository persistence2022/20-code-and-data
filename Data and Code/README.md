# Data and Code

## Compact calculations

[Download the compact archive](https://github.com/persistence2022/20-code-and-data/releases/download/jacket-fatigue/Supplementary_Code.zip) and extract it into a new working directory. The commands below start inside its `Data and Code` folder. They use Python 3.12 with NumPy 2.3.5.

```text
python -B Layouts/sections.py
python -B Layouts/transition.py
```

The first calculation evaluates the four-point layout under cathodic protection and the added point on M59. The second evaluates the endpoint comparisons in Section S17.5. The three rows of annual surpluses refer to air, cathodic protection and free corrosion. The input record order follows increasing wind speed with realizations 7, 8 and 9 at each speed.

## Full data and programs

[retrieve.py](retrieve.py) uses the Python standard library (3.11 or newer). Keep [assets.json](assets.json) beside the script. Run the following command in the folder containing these two files. Choose short paths and a new output directory. The full download and the extracted data together require approximately 67 GB of disk space. Allow extra space for analysis outputs.

```text
python -B retrieve.py jacket --cache archives
```

The script downloads 115 files from the [data release](https://github.com/persistence2022/20-code-and-data/releases/tag/jacket-fatigue), checks the SHA-256 digests, extracts the ZIP archives and joins the numbered parts of each large measurement file. It checks the resulting 2,764 files against the embedded file list and byte counts. The compact archive is a separate alternative. GitHub's automatic source archive contains the download tools. The simulation and measurement data are release assets.

Restart the command with the same cache after a connection failure. Completed archives are reused after verification. When all 115 files are already in the cache, add `--offline`. To fetch only the compact example, select a different output directory and add `--compact`.

## Analysis

Change to `jacket/Data and Code` and start with the included guide and the package integrity calculation.

```text
python -B verify_package.py
```

The complete package includes the following entry points.

- `Sources.md` and `Licences` identify the reference turbine, jacket, software inputs and the terms for third-party materials.
- `Simulation/README.md` describes the operating cases, seeds and full wind fields. `Analysis/inputs/response` contains the complete response streams.
- `Finite elements/README.md` describes the shell models and specimen calculations.
- `Supplement/README.md` and `Supplement/Evidence.csv` connect the supplementary tables and panels to their numerical sources.
- `Layouts/README.md` and `OperatingSensitivity/README.md` give the inputs for fixed-point comparisons, stress perturbations and exposure changes.
- `Supplement/inputs/observation/SOURCE.md` describes the processing of the [Aventa AV-7 measurements by Chatzi and colleagues](https://doi.org/10.5281/zenodo.8223010) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The ten raw HDF5 files retain their original contents.

The editable artwork accompanies the article. Numerical figure inputs and analysis programs are included with the complete dataset.
