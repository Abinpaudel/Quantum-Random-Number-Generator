
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def generate_random_bits(number_of_bits=8):

    circuit = QuantumCircuit(1, 1)

    # Hadamard gate creates a 50/50 measurement probability
    circuit.h(0)

    # Measure the qubit
    circuit.measure(0, 0)

    simulator = AerSimulator()

    compiled_circuit = transpile(circuit, simulator)

    result = simulator.run(
        compiled_circuit,
        shots=number_of_bits,
        memory=True
    ).result()

    # Retrieve individual measurement results in shot order
    measurements = result.get_memory(compiled_circuit)

    bits = "".join(measurements)

    return bits


def get_quantum_circuit():

    circuit = QuantumCircuit(1, 1)

    circuit.h(0)
    circuit.measure(0, 0)

    return str(circuit.draw(output="text"))


if __name__ == "__main__":

    random_bits = generate_random_bits(8)

    print("Quantum Random Bits:", random_bits)
    print("Total Bits:", len(random_bits))
