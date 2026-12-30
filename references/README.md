# Earlier results and the present question

Can a finite quantum device reproduce every experiment on a hidden rotor that receives controlled shifts and rotations?

### Bisio2011 · Alessandro Bisio, Giacomo Mauro D’Ariano, Paolo Perinotti and Michal Sedlak

[Memory cost of quantum protocols](https://arxiv.org/abs/1112.3853)

This establishes a strategy-level treatment of coherent memory in the presence of classical side information. A collection of independent single-cut compression arguments need not give a single consistent protocol. The angular-packet simulation here is causal across the whole sequence.

### Namiki2012 · Ryo Namiki and Yuuki Tokunaga

[Schmidt-number benchmark for genuine quantum memories and gates](https://arxiv.org/abs/1202.0346)

Schmidt number constrains the entanglement a memory can transmit. The rotor-specific challenge is to retrieve the stored label without access to the rotor at readout.

### Giarmatzi2018 · Christina Giarmatzi and Fabio Costa

[Witnessing quantum memory in non-Markovian processes](https://arxiv.org/abs/1811.03722)

Their process-matrix framework relates entanglement across time to the need for quantum memory. Here the operational dimension itself is quantified through the arithmetic of the rotation.

## Related scientific accounts

[Quantum-Bath-Memory-Gap](https://github.com/GoGoKo699/Quantum-Bath-Memory-Gap) compares tensor-network description size with operational memory for a programmed parity process. The rotor instead has two fixed generators, and its resonance determines the cost across all time cuts.

[Four-Interval-Noise-Witness](https://github.com/GoGoKo699/Four-Interval-Noise-Witness) rules out preselected random classical schedules. The classical records in this simulation can be updated after every visit.

[Bosonic-Phase-Memory](https://github.com/GoGoKo699/Bosonic-Phase-Memory) optimizes storage through a supplied random phase channel. Here arbitrary controls drive the memory whose behavior must be reproduced.

## Scope of the comparison

Scaling this experiment requires a large list of distinguishable phases, an explicit coherent uncomputation and a matching simulation valid across every time cut. The proof estimates the list with a planar lattice and compresses a narrow angular packet via a smooth Fourier cutoff. This is a focused comparison with the sources listed here.

John Watrous, [*The Theory of Quantum Information*, 2018, chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) supplies the [educational starting point](../learning/BRIDGE.md).

[Structured bibliography](sources.json) · [Return to the proof](../science/result.md)
