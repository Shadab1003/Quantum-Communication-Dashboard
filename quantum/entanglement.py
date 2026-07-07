from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def create_entanglement():
    # Initialize a quantum circuit with 2 qubits and 2 classical bits
    qc = QuantumCircuit(2, 2)
    
    # Apply a Hadamard gate to qubit 0 to put it in superposition
    qc.h(0)
    
    # Apply a CNOT gate with qubit 0 as control and qubit 1 as target
    qc.cx(0, 1)
    
    # Measure both qubits into their respective classical bits
    qc.measure([0, 1], [0, 1])
    
    return qc

def run_entanglement(qc):
    # Use the AerSimulator from the qiskit_aer package
    simulator = AerSimulator()
    
    # Run the circuit on the simulator with 1024 repetitions
    result = simulator.run(qc, shots=1024).result()
    
    # Return the measurement counts (e.g., {'00': 512, '11': 512})
    return result.get_counts()