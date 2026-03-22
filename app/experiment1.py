import cirq

#define 2 qbits
q0, q1 = cirq.LineQubit.range(2)

#construct Bell State circuits
circuit = cirq.Circuit(
            cirq.H(q0),
            cirq.CNOT(q0, q1),
            cirq.measure(q0, q1, key='result')
        ) 

#print circuits
print("---Quantum Circuits---")
print(circuit)


#do the simulation
simulator = cirq.Simulator()
result = simulator.run(circuit, repetitions=100)

#display the histogram
print("\n--- Measurement Histogram ----")
print(result.histogram(key='result'))
