# ICF\_Burn\_Fraction

\# Why do NIF shots burn only a few percent of their fuel?



A computational model of burn fraction in inertial confinement

fusion (ICF), compared with published results from the National

Ignition Facility (NIF). \*\*in progress.\*\*



\## Done so far

\- DT thermal reactivity <σv>(T) using the Bosch-Hale fit

&#x20; (`Thermal_Reactivity.py`), checked against Table VIII of the 1993 updated table (within 0.02%).



\## Planned

\- Burn fraction model, comparison with NIF shots, sensitivity study.



\## Results

!\[DT reactivity](figures/dt\_reactivity.png)



Fit matches the published table values (red dots).



\## How to run

&#x20;   pip install numpy matplotlib

&#x20;   python plot\_Thermal\_Reactivity.py



\## References

\- H.-S. Bosch and G.M. Hale, Nucl. Fusion 32, 611 (1992); erratum

&#x20; Nucl. Fusion 33, 1919 (1993).



