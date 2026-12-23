# How many fixed points capture peak annual fatigue damage in offshore wind turbine jackets?

This repository contains the inputs, histories and analysis code for the fatigue assessment of a three-leg offshore wind turbine jacket. The study compares static and dynamic stress recovery on 60 brace-end circumferences and determines how many fixed points capture 99.9% of the annual peak for 11 operating states. A separate sample of 11 coupled simulations tests three layouts. Mixing the original and additional records tests how the set of selected brace ends changes. The analyses compare static shortlists with the same number of brace ends and separate the effects of component amplitudes and angular stress profiles. Paired local calculations track fatigue at the same welded intersections under different material temperatures.

| Material | Contents |
| --- | --- |
| [Compact numerical example](https://github.com/persistence2022/20-code-and-data/releases/download/jacket-fatigue/Jacket-fatigue-example.zip) | Signed histories, numerical bounds and programs for fixed layouts, exposure allocation and local stress recovery. About 94 MB. |
| [Complete dataset](https://github.com/persistence2022/20-code-and-data/releases/tag/jacket-fatigue) | Inputs, unmodified wind fields, response streams, measurement files, finite element models, analysis programs, figures’ numerical source tables and supporting results. About 33.68 GB to download. |
| [Data and Code](Data%20and%20Code/README.md) | Download and assembly instructions, checksum index, analysis entry points and source information. |

The compact example and the complete dataset use the same prescribed load histories. The full dataset includes source descriptions in `Sources.md` and the accompanying licences in `Licences`.
