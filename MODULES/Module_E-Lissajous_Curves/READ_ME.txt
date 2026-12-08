MODULE E

This directory contains the files, data, scripts, and results for analyzing the ellipse plots generated using an oscilloscope's XY mode. Below is an overview of the folder structure and its contents:

# Files & Stucture:


"Ellipses_files" directory:

	This folder contains the raw digitized data extracted from oscilloscope plot images using WebPlotDigitizer.
	- File types:Includes Excel files, text files, and `.zip` archives.
	-  Usage: The .zip files can be opened directly in WebPlotDigitizer to view the original ellipse images and to add, modify, or remove extracted data points.


"Ellipses_fit" directory:

	This folder is dedicated to ellipse curve fitting based on the data extracted previously.
	- Text files: Copies of the text files from the "Ellipses_files" folder.
	- "elipse_fit.py": A Python script that reads these text files and implements an ellipse fitting algorithm (specifically, the Fitzgibbon direct ellipse fitting method).
  	 - Outputs: Generates PDF plots showing the fitted ellipses.


"Ellipses_compare" directory:

	This folder contains data, scripts, and plots used to cross-analyze different parameters and perform regressions. It includes an Excel workbook (`Ellipses_data.xlsx`) alongside two independent sub-analyses:

	A. Ellipse Area and Mass Regression.
	- "Ellipses_data.txt": Contains data calculated from `Ellipses_data.xlsx`, including:
	  - Consumed power.
	  - Measured angular speed.
	  - Area of the fitted ellipses.
	  - Mass of the printed and physically cut-out ellipse plots.
	- "ellipses_regression.py": A Python script that performs regressions of the fitted area and cut-out mass versus the angular speed.
	  - Output: Generates the plot "ellipses_regression.pdf".

	B. Circuit Reactance and Phase Shift (X-α) Regression.
	- "X-alpha.txt": Contains circuit data, including capacitance, circuit reactance, and phase shift.
	- "X-alpha_regression.py": A Python script that performs a regression of the phase shift versus the arctangent of the reactance divided by the resistance (arctan(X/R)).
	- Output: Generates the plot "X-alpha_plot.pdf".

"Ellipses_pictures" directory:
	- This folder contains the raw image files captured directly from the oscilloscope screen for each measurement.