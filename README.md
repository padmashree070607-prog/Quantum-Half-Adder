# Quantum-Half-Adder
Quantum Half Adder using Qiskit
# Quantum Half-Adder Using Qiskit

## Project Overview
This project demonstrates the working of a Quantum Half-Adder using Qiskit. It performs binary addition of two one-bit inputs and produces SUM and CARRY outputs.

## Objectives
- Understand quantum logic gates.
- Implement a half-adder circuit.
- Use Qiskit to simulate quantum circuits.
- Verify the truth table for all input combinations.

## Technologies Used
- Python
- Qiskit
- Qiskit Aer
- Google Colab

## Logic Used
- SUM = A XOR B
- CARRY = A AND B

## Truth Table

| A | B | SUM | CARRY |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

## How to Run
1. Open the notebook in Google Colab.
2. Install Qiskit and Qiskit Aer.
3. Upload `half_adder.py`.
4. Run the notebook cells.
5. Observe the simulator output.

## Expected Result
The circuit produces the correct SUM and CARRY outputs for all four input combinations.
