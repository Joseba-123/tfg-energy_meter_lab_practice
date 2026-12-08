# Using an Electromechanical Energy Meter to develop a Laboratory Practice. Practical approach.

**Bachelor's Thesis — Bachelor in Physics**  
**Author:** Joseba Ferreiro Manchola  
**Advisors:** Joxemi Campillo Robles & Jon Sáenz Aguirre  
**Institution:** Faculty of Science and Technology, University of the Basque Country (EHU/UPV) — February 2027

---

## Overview

This repository contains the Python scripts, experimental datasets, and data-fitting routines developed for the laboratory modules proposed in the thesis (using Landis+Gyr CM140 and CM143 electromechanical induction energy meters).

## Repository Contents

* **Module A — Device Calibration:** Linear regression of disc angular frequency ($\omega_{\text{disc}}$) vs. consumed active power ($P$) to determine the $\text{rev/kWh}$ ratio.
* **Module B — Electromagnetic Braking:** Model comparison (zero-intercept linear, linear, and quadratic regressions) and $\text{AICc}$ evaluation for radial magnetic damping.
* **Module C — Induced Torque:** Discrete numerical differentiation and exponential linearization ($\ln \alpha(t)$ vs. $t$) to extract initial angular acceleration and driving torque.
* **Module D — Phase Shift and Power Factor:** Data linearization and Orthogonal Distance Regression (ODR) for $\omega_{\text{disc}}(X)$ with capacitive loads.
* **Module E — Phase Shift and Lissajous Curves:** Fitzgibbon ellipse-fitting algorithm and linear regressions for XY oscilloscope plots.

## Requirements

* Python 3.x
* Standard scientific libraries (`numpy`, `scipy`, `matplotlib`, `pandas`)
