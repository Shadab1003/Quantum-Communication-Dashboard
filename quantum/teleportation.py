from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def create_teleportation():     
    qc = QuantumCircuit(3, 3)     
    qc.h(0)     # Preparing the state to be teleported (plus state)
    qc.h(1)     # Creating the entangled pair...
    qc.cx(1, 2) 
    qc.cx(0, 1) # Alice's operations...
    qc.h(0)  
    qc.measure([0, 1, 2], [0, 1, 2]) 
    return qc 

def run_teleportation(qc): 
    simulator = AerSimulator() 
    result = simulator.run(qc, shots=1024).result() 
    return result.get_counts()