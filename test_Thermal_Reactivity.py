from Thermal_Reactivity import thermal_reactivity

data_table = {1.0: 6.857e-21, 2.0: 2.977e-19, 5.0: 1.366e-17,
         10.0: 1.136e-16, 30.0: 6.681e-16}

for T, value in data_table.items():
    percent_error = abs(thermal_reactivity(T)/value -1)
    assert percent_error < 0.001, "Looks like you've got too much error"

print("No Problems Here")
