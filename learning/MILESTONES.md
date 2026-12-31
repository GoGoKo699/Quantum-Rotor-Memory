# 30 milestones

Nine starting questions fix the physical experiment and the operational memory test. The next twenty-one connect arithmetic separation to one cut and a causal simulation of the full sequence.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · What does the rotor store?** Identify integer momentum with a Fourier mode on the circle.

**M02 · What does a shift do?** Translate momentum addition into multiplication by a phase in angle space.

**M03 · How does a wait act?** Relate a momentum-dependent phase to translation of the wave argument.

**M04 · Why do ordered controls matter?** Compare a shift before and after a wait on a superposed probe.

**M05 · What is returned at each visit?** Separate the probe register from the inaccessible rotor.

**M06 · How is simulation error defined?** Include arbitrary external interventions and reference systems.

**M07 · What counts toward memory?** Distinguish coherent dimension from a freely recorded classical label.

**M08 · Why can entanglement test memory?** Bound the target overlap of a state with limited Schmidt number.

**M09 · What would a one-cut test require?** Arrange independent early and late controls with no returning early register.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M10 · Which resonance is useful?** Balance an integer denominator against accumulated phase drift.

**M11 · How does a lattice express the balance?** Rescale denominator and phase error to preserve unit determinant.

**M12 · How many phases fit in one short arc?** Use collinearity near a short lattice vector and packing away from it.

**M13 · How many labels are available?** Convert the local arc bound to a separated list by greedy selection.

**M14 · How can a label be written?** Apply a controlled number of shifts while keeping a coherent reference.

**M15 · What can later probes learn?** Turn the rotor phase into a finite Fourier clock.

**M16 · Where does a uniform error bound come from?** Sum the clock tails outside the nearest-phase interval.

**M17 · Can the label be retrieved without measuring it?** Copy the coherent decision and undo the Fourier arithmetic.

**M18 · Why is a second interrogation unnecessary?** Regenerate the known clock using the copied label, then erase the rotor momentum.

**M19 · What does the entangled pair certify?** Convert its projector probability to a dimension bound valid with classical records.

**M20 · How much does exact momentum storage cost?** Count the accessible integers after N visits.

**M21 · Why is a rational angle special?** Split angle space into a continuous residue and a cyclic orbit of q branches.

**M22 · What replaces the residue at finite horizon?** Use a grid that integrates every path-pair frequency exactly.

**M23 · How wide should a near-resonant packet be?** Compare the per-visit detuning with the whole possible drift.

**M24 · What permits classical sampling of a cell?** Keep the packet support away from all cell boundaries throughout the experiment.

**M25 · How does one obtain periodic dynamics?** Extend the within-cell coordinate smoothly outside the reachable region.

**M26 · Which generator changes Fourier support?** Separate the scalar branch phase, diagonal translations and the multiplication operator.

**M27 · How is a repeated projection loss avoided?** Compare exact and compressed generators through a soft diagonal cutoff.

**M28 · What controls the accumulated error?** Bound the commutator by the first absolute Fourier moment and telescope over visits.

**M29 · Why does contraction suffice?** Recover a full-vector bound from the norm retained after applying the cutoff.

**M30 · How does the optimal resource depend on rotation?** Minimize the causal simulation cost and compare it with the extracted entanglement at exact and near resonances.

[Return to the question](../README.md)

## Applying the final milestone to [the cost of simulating rotor parity](../science/rotor-parity.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (Cambridge, 2018) for separable states and bipartite entanglement. Track which early strings share a final momentum, then compute the sign from r² waits. Compare your calculation with the [finite check](../verification/check_rotor_parity.py).
