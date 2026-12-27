from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

qc = QuantumCircuit(2)   # two qubits, both start at 0
qc.h(0)                  # superposition on the first qubit
qc.cx(0, 1)              # CNOT: entangle the two qubits

probs = Statevector(qc).probabilities_dict()
print({str(k): round(float(v), 3) for k, v in probs.items()})

qc.measure_all()         # measure both qubits
sim = AerSimulator()
result = sim.run(transpile(qc, sim), shots=1000).result()
print(result.get_counts())