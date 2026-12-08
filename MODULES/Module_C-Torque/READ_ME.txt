MODULE C

This repository contains the experimental data, processing scripts, and results for the energy meter disk analysis. Below is an overview of the folder structure and contents:

# Files & Structure:

"slo-mo_footage" directory:
This folder contains the slow-motion videos used to determine the position of the energy meter's disk over time.
- **File naming convention:** The video file names indicate the power consumed by the load in each measurement.

"data_process" directory:
This folder contains the spreadsheets, extracted data files, and analysis scripts used to calculate kinematic variables.

- "Torque_data.xlsx": An Excel workbook where each sheet corresponds to a single measurement (named after the known power consumed by the load). Using discrete derivation formulas on the measured positions, this workbook calculates:
  - Angular speed.
  - Acceleration and its natural logarithm ($\ln$) at each time step.
- *Text Files (`.txt`)*: Relevant data manually exported from the spreadsheet. File names indicate the corresponding power value.
- "Torque_data_process.py": A Python script that reads these text files to:
  - Perform and plot a linear regression of the natural logarithm of acceleration versus time ($\ln(a)$ vs. $t$).
  - Generate plots of angular speed and acceleration over time, saving the outputs as PDF files.
  - *Usage:* To run the script, you only need to update the input `.txt` file name and the target output PDF file names directly in the code.
- PDF files: plots made with thw "Torque_data_process.py" program.

"Power-Accel" directory:
This folder contains summary data and scripts for analyzing the relationship between initial acceleration and load power.
- "P-a.txt": Data file containing the relevant data required for the plot.
- "power_accel.py": A Python script that reads this file to generate the initial acceleration versus power plot (`P-a_plot.pdf`).