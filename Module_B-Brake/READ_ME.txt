MODULE B

This folder contains the data and analysis scripts for the brake experiment. Below is a summary of the files and workflow:

# Files & Structure:

- "Brake_data.xlsx": An Excel workbook used for raw data logging and initial calculations. It contains:
  - Radial distance of the magnet (r).
  - Time taken for the disk to complete 10 revolutions.
  - Calculated angular speed (ω).
  - Difference between the baseline angular speed and the measured angular speed (ω - ω_0).
  - The squared radial distance (r^2), which is used for the regression analysis (since the angular speed difference scales with r^2).

- "brake_data.txt": A text file containing the manually exported summary data for each measurement, including:
  - r
  - r^2
  - ω
  - ω - ω_0

- "brake.py": A Python script that reads the data from `brake_data.txt` and generates the final plot ("brake_plot.pdf"), which includes all three regresions.