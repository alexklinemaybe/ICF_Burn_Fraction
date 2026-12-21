import numpy as np
import matplotlib.pyplot as plt
from Thermal_Reactivity import thermal_reactivity

T = np.geomspace(0.2, 100, 500)
plt.loglog(T, thermal_reactivity(T), label="Bosch-Hale fit")
plt.ylabel("Thermal Reactivity (cm³/s)")
plt.xlabel("Ion Temperature (keV)")

T_table = [0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 30.0, 40.0, 50.0]
thermreac_table = [1.254e-26, 5.697e-23, 6.857e-21, 2.977e-19, 1.366e-17, 1.136e-16, 4.330e-16, 6.681e-16, 7.998e-16, 8.649e-16]
plt.loglog(T_table, thermreac_table, "ro", label="Bosch-Hale Table VIII, 1993")
plt.legend()
plt.savefig("figures/dt_reactivity.png", dpi=200)
plt.show()
