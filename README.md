# Why do NIF shots burn only a few percent of their fuel?

A computational model of burn fraction in inertial confinement fusion (ICF),
compared with published results from the National Ignition Facility (NIF).
**Status: in progress.**

## Done so far
- DT thermal reactivity ⟨σv⟩(T) using the Bosch-Hale fit
  (`Thermal_Reactivity.py`), checked against Table VIII of Bosch & Hale (1992),
  as corrected in the 1993 erratum.

## Planned
- Burn fraction model, comparison with NIF shots, sensitivity study.

## Results
![DT reactivity](figures/dt_reactivity.png)

The fit matches the published table values (red dots).

## How to run
```
pip install numpy matplotlib
python test_Thermal_Reactivity.py
python plot_Thermal_Reactivity.py
```

## References
- H.-S. Bosch and G.M. Hale, Nucl. Fusion 32, 611 (1992);
  erratum Nucl. Fusion 33, 1919 (1993).
