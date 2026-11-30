
import streamlit as st
import matplotlib.pyplot as plt
import random
import time

from qrng import generate_random_bits, get_quantum_circuit

st.set_page_config(
    page_title="Quantum Random Number Generator",
    page_icon="⚛️",
    layout="centered"
)

st.title("⚛️ Quantum Random Number Generator")

st.write(
    "Generate random binary numbers using "
    "quantum circuits and Qiskit."
)

st.divider()

# Generate Random Bits
st.subheader("Generate Random Bits")

number_of_bits = st.slider(
    "Select number of bits",
    min_value=8,
    max_value=256,
    value=32,
    step=8
)

if st.button("Generate Quantum Random Numbers"):

    with st.spinner("Running quantum circuit..."):
        bits = generate_random_bits(number_of_bits)

    st.success("Random numbers generated!")

    st.subheader("Generated Binary Sequence")
    st.code(bits)

    st.download_button(
        label="Download Random Bits",
        data=bits,
        file_name="quantum_random_bits.txt",
        mime="text/plain"
    )

    st.subheader("Decimal Number")
    decimal_number = int(bits, 2)
    st.code(str(decimal_number))

    st.subheader("Measurement Statistics")

    zeros = bits.count("0")
    ones = bits.count("1")

    col1, col2 = st.columns(2)
    col1.metric("Zeros (0)", zeros)
    col2.metric("Ones (1)", ones)

    fig, ax = plt.subplots()
    ax.bar(["0", "1"], [zeros, ones])
    ax.set_title("Quantum Measurement Distribution")
    ax.set_xlabel("Measurement Result")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)

    st.info(
        "This project uses Qiskit Aer simulation "
        "to demonstrate quantum randomness."
    )

# Quantum vs Classical Comparison
st.divider()
st.header("⚛️ Quantum vs Classical Comparison")

if st.button("Compare Randomness"):

    start = time.time()
    quantum_bits = generate_random_bits(100)
    quantum_time = time.time() - start

    start = time.time()
    classical_bits = ''.join(
        random.choice('01') for _ in range(100)
    )
    classical_time = time.time() - start

    st.subheader("Quantum Randomness")
    st.code(quantum_bits)

    st.subheader("Classical Randomness")
    st.code(classical_bits)

    st.write("### Comparison Results")

    col1, col2 = st.columns(2)

    col1.metric("Quantum Zeros", quantum_bits.count("0"))
    col2.metric("Classical Zeros", classical_bits.count("0"))

    col1.metric("Quantum Time", f"{quantum_time:.4f} sec")
    col2.metric("Classical Time", f"{classical_time:.4f} sec")

    st.info(
        "Quantum results use Qiskit Aer simulation. "
        "Classical results use Python's random module."
    )

# Quantum Circuit Visualization
st.divider()
st.header("⚛️ Quantum Circuit Visualization")

st.write(
    "This is the quantum circuit used to generate random bits."
)

if st.button("Show Quantum Circuit"):

    circuit = get_quantum_circuit()
    st.code(str(circuit), language="text")
    st.success("Quantum circuit displayed successfully!")
