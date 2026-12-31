# How much quantum memory does a rotor need?

**Can a finite quantum device reproduce every experiment on a hidden rotor that receives controlled shifts and rotations?**

Yes. The least coherent dimension at fixed small error depends on the closest rational resonances at the chosen horizon. Rational rotation angles take bounded memory. For a badly approximable irrational such as the golden ratio, dimension grows linearly with the number of visits, even with unlimited classical records.

At a rotation of one third of a turn, a three-level system and classical randomness simulate arbitrarily many visits exactly. At a rotation of N to the power −3/2 turns, N visits require order √N levels.

The simulator reproduces arbitrary adaptive interventions on the control probes of one rotor initially at zero momentum. The error is fixed, the rotation is known and no coherent storage outside the counted register is allowed.

## [The cost of simulating rotor parity](science/rotor-parity.md)

With r³ visits at 1/(2r²) turns, the logarithm of the exact signed cost grows as r³. A final parity test detects more coherence than the disjoint-loop test. The [joint analysis](science/rotor-parity.md) connects this model with [Quantum-Phase-Programming-Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The check compares every pair of length-three rotor paths with a direct simulation on three rational phase grids. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
