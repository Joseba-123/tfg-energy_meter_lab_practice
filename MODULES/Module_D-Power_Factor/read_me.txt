MODULE D

# Files & Structure:

"Python_pfactor" directory:
This folder contains the data and analysis scripts for the power factor study.
- "data_points.txt": A text file containing the measured reactance values and angular frequencies for each measurement.
- "power_factor.py": Reads the data, performs Ordinary Least Squares (OLS) and Orthogonal Distance Regression (ODR) regressions, prints the numerical results to the console, and plots the resulting curves along with the data points, saving the output as `pfactor_plot.pdf`.

"Capac with v-coil videos"
This folder explores the module optimization section ("Further Pedagogical Opportunities and Module Optimisation"), where different capacitors are introduced in series with the voltage coil to observe the inversion of the disk's motion when the total reactance becomes negative.
- Videos: Video recordings of the energy meter's disk motion. 
  - The video titles include the capacitance used and the time it took the disk to complete 6 turns at approximately 900 W of load power.
- "Capacitors_in_series_with_v-coil.xlsx": Contains the data measured and calculated for this experiment.
- "v-coil_data_points.txt": Contains the measured angular frequencies for each reactance value.
- "capa_v-coil.py": Reads the data points to generate and save the plot as "C_in_v-coil_plot.pdf".