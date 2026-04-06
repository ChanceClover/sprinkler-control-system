# Sprinkler Control System
Fuzzy Logic + Genetic Algorithm Optimization

---

## Team Members

- Muhammad Ghazi Ichsan - 1408100230029
- Ainur Rafiq - 1408010230009
- Miftah Rijallul Aziz - 140810230053

---

## Overview

This project simulates an automatic sprinkler control system that determines watering duration based on environmental conditions using Fuzzy Logic.

To improve prediction accuracy, the system applies a Genetic Algorithm (GA) to optimize the parameters of fuzzy membership functions.

---

## Objectives

- Model irrigation decisions using fuzzy logic
- Handle uncertainty in environmental conditions
- Optimize system performance using evolutionary computation
- Minimize prediction error (MSE)

---

## Input Variables

Variable        Description          Range
Temperature     Air temperature      18 – 40 °C
Humidity        Air humidity         30 – 90 %
Soil Moisture   Soil water content   10 – 80 %

---

## Output

Output               Description
Watering Duration    Time required for irrigation (minutes)

---

## System Methodology

1. Fuzzification  
Converts crisp input values into fuzzy membership degrees.

2. Rule Evaluation  
Applies fuzzy rules using the minimum (AND) operator.

3. Defuzzification  
Computes final output using weighted average.

4. Optimization (Genetic Algorithm)  
- Encodes membership parameters as chromosomes  
- Evaluates using Mean Squared Error (MSE)  
- Applies selection, crossover, and mutation  
- Finds optimal membership configuration  

---

## Genetic Algorithm Details

Representation : Flattened membership parameters  
Fitness        : 1 / (MSE + ε)  
Selection      : Tournament Selection  
Crossover      : Single-point crossover  
Mutation       : Random perturbation  
Elitism        : Best individuals preserved  

---

## Installation

Make sure Python is installed, then install dependencies using requirements.txt.

---

## How to Run

Run the program using:
python src/main.py

---

## Outputs

1. Console Output
- MSE before optimization
- MSE after optimization
- MAE values
- Improvement percentage

2. Generated Files
- output/results.txt (summary results)

3. Visualizations (output/plots/)
- Membership functions before optimization
- Membership functions after optimization
- Comparison graphs
- GA convergence graph (Best MSE per generation)

---

## Example Performance

Metric    Before    After
MSE       Higher    Lower
MAE       Higher    Lower

The optimization process reduces prediction error by adjusting fuzzy membership boundaries.

---

## Dataset

- Contains synthetic environmental data
- Includes temperature, humidity, soil moisture, and ideal watering duration

---

## Notes

- Initial membership functions are manually defined
- Genetic Algorithm refines parameters automatically
- The system is modular and can be extended for real-world applications

---

## Possible Improvements

- Use real-world IoT sensor data
- Add adaptive fuzzy rules
- Integrate with real-time systems
- Apply other optimization algorithms (PSO, DE, etc.)

---

## Dependencies

- numpy
- pandas
- matplotlib

## HOW TO RUN
python src/main.py
