from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile


def generate_random_bits(number_of_bits=8):

    circuit = QuantumCircuit(1, 1)

    circuit.h(0)

    circuit.measure(0, 0)

    simulator = AerSimulator()

    compiled_circuit = transpile(circuit, simulator)

    result = simulator.run(
        compiled_circuit,
        shots=number_of_bits
    ).result()

    counts = result.get_counts()

    bits = ""

    for bit, count in counts.items():
        bits += bit * count

    return bits[:number_of_bits]


if __name__ == "__main__":

    random_bits = generate_random_bits(8)

    print("Quantum Random Bits:", random_bits)