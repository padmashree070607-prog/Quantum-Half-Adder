"""Quantum half-adder using Qiskit gates X, CX and CCX."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class AdditionResult:
    a: int
    b: int
    sum_bit: int
    carry_bit: int
    counts: Dict[str, int]


def classical_half_adder(a: int, b: int) -> tuple[int, int]:
    """Reference result: SUM = A XOR B, CARRY = A AND B."""
    _validate_bit(a, "a")
    _validate_bit(b, "b")
    return a ^ b, a & b


def _validate_bit(value: int, name: str) -> None:
    if value not in (0, 1):
        raise ValueError(f"{name} must be 0 or 1; received {value!r}")


def build_half_adder_circuit(a: int, b: int):
    """Build a 4-qubit circuit. Qubits: A, B, SUM, CARRY.

    Classical bit c0 stores SUM and c1 stores CARRY. Qiskit displays
    classical bitstrings as c1c0, so the measured string is CARRYSUM.
    """
    _validate_bit(a, "a")
    _validate_bit(b, "b")

    try:
        from qiskit import QuantumCircuit
    except ImportError as exc:
        raise RuntimeError("Qiskit is missing. Install dependencies with: pip install -r requirements.txt") from exc

    circuit = QuantumCircuit(4, 2)
    if a:
        circuit.x(0)
    if b:
        circuit.x(1)

    # Reversible logic: two CX gates compute XOR; CCX computes AND.
    circuit.cx(0, 2)
    circuit.cx(1, 2)
    circuit.ccx(0, 1, 3)
    circuit.measure(2, 0)  # SUM -> c0
    circuit.measure(3, 1)  # CARRY -> c1
    return circuit


def run_quantum_half_adder(a: int, b: int, shots: int = 1024) -> AdditionResult:
    """Execute the circuit on the local Qiskit Aer simulator."""
    _validate_bit(a, "a")
    _validate_bit(b, "b")
    if not isinstance(shots, int) or shots < 1:
        raise ValueError("shots must be a positive integer")

    try:
        from qiskit import transpile
        from qiskit_aer import AerSimulator
    except ImportError as exc:
        raise RuntimeError("Qiskit Aer is missing. Install dependencies with: pip install -r requirements.txt") from exc

    circuit = build_half_adder_circuit(a, b)
    backend = AerSimulator()
    compiled = transpile(circuit, backend)
    counts = backend.run(compiled, shots=shots).result().get_counts()

    # A basis-state half-adder is deterministic on an ideal simulator.
    measured = max(counts, key=counts.get).replace(" ", "")
    carry_bit, sum_bit = int(measured[-2]), int(measured[-1])
    return AdditionResult(a, b, sum_bit, carry_bit, counts)


def run_all_cases(shots: int = 1024) -> list[AdditionResult]:
    return [run_quantum_half_adder(a, b, shots) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
