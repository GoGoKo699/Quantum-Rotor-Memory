# A single late parity test makes the signed cost exponential in all visits

**Result.** For $`N=r^3`$ visits and $`\alpha=1/(2r^2)`$ turns with positive integer $`r`$, exact simulation by fixed real linear combinations of causal processors with classical memory alone costs

```math
\boxed{\ln\Gamma=\Theta(r^3)}.
```

Indeed for $`N\ge r^2`$, writing $`n=N-r^2`$, one has

```math
2^n\,4^{-n}\binom{2n}{n}\le\Gamma\le C^N
```

for a numerical constant $`C`$. The lower bound uses one visit per early probe and one late qubit that reads parity. The number of disjoint entangling loops underestimates the price.

## Interface and a loop benchmark

A rotor begins at momentum zero. At each visit a five-level control selects identity, $`X`$, $`X^{-1}`$, $`Z`$ or $`Z^{-1}`$, where $`X|k\rangle=|k+1\rangle`$ and $`Z|k\rangle=e^{2\pi i\alpha k}|k\rangle`$. Only the control returns. A physical replacement may use any instrument within a visit, but all simulator memory carried to the next visit must be classical. The tester may keep quantum systems and act adaptively. For fixed real weights $`w_j`$ on whole normalized processors the signed sum must match every record and unnormalized output. Minimize $`\sum_j |w_j|`$. This combines the [rotor interaction](https://github.com/GoGoKo699/Quantum-Rotor-Memory/blob/51da1d6f22c228c40f523039761148227faa4618/science/model.md) with the [signed operational criterion](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/03e53a79cac32ddb3cb085494d0824e3636bf024/science/results.md). Here the angle is known and memory is restricted even on an individual term.

For a first test, let one qubit control $`r`$ shifts, a second control $`r`$ waits, then apply the inverse runs in that order. On computational bits $`a,b`$ the rotor returns to zero and the phase is $`e^{2\pi i\alpha r^2 ab}=(-1)^{ab}`$. Two plus inputs thus give a maximally entangled pair. With fresh pairs, $`k=\lfloor N/(4r)\rfloor`$ loops yield a target of Schmidt rank $`2^k`$ across the two sets of qubits, with equal Schmidt coefficients. Each classical-memory branch gives separable output since only one side interacts at a time and only classical records connect the sides. The target projector has expectation at most $`2^{-k}`$ on such outputs, giving $`\Gamma\ge2^k`$.

All these controls use a local encoding of a qubit into the two relevant selector labels and a local trace-preserving decoding that acts as the inverse on that code. It can replace any out-of-code population by a fixed qubit, separately on every visit. No control qubit crosses between the two sides.

## One delayed sign detects a much larger coherence

Prepare $`n`$ **independent** plus qubits. Each selects identity or one shift on its own visit, then is stored untouched outside the device. Prepare a final plus qubit and use it repeatedly for $`r^2`$ visits, selecting identity or a wait. For any early bit string $`x`$ of weight $`k`$, the late qubit is now an $`X`$-Pauli eigenstate with eigenvalue $`(-1)^k`$ since $`Z^{r^2}|k\rangle=(-1)^k|k\rangle`$. Write $`\chi_k`$ for that qubit state. The joint pure state before tracing out the rotor is

```math
2^{-n/2}\sum_{x\in\{0,1\}^n}|x\rangle|\chi_{|x|}\rangle\otimes |\,|x|\,\rangle_{\rm rotor}.
```

Let $`P=|+\rangle^{\otimes n}`$ and $`Q=|-\rangle^{\otimes n}`$. Test the real part of the expectation of $`|Q\rangle\langle P|\otimes X_{\rm Pauli}`$, equivalently measuring its Hermitian part. Tracing the rotor pairs strings of the **same** weight. The sign from $`Q`$ cancels the late sign, so the true expectation is

```math
4^{-n}\sum_{k=0}^n\binom nk^2
=4^{-n}\binom{2n}{n}\sim(\pi n)^{-1/2}.
```

For any physical classical-memory processor the output on these particular probes is a convex mixture of products of the $`n`$ early qubit states and one late state. Condition on a full internal classical trajectory. Each early fresh input has interacted once and never comes back, so each factor is local, while arbitrary processing of the late qubit remains in its own factor. On a normalized qubit state $`\rho`$, positivity gives
$`|\langle +|\rho|-\rangle|\le\sqrt{\rho_{++}\rho_{--}}\le1/2`$.
The late sign has magnitude at most one in expectation. Hence the absolute test value on every branch is at most $`2^{-n}`$, even after classical mixing. Linearity proves the stated lower bound. No rare outcome is renormalized.

## An exponential upper bound with normalized causal terms

A general finite-port construction suffices. Write $`d=5`$ and use the unnormalized Choi convention, with trace $`d`$ for a one-slot channel. For the process through visit $`j`$ let $`C_j`$ be its positive Choi operator, $`C_0=1`$. It can be obtained by inputting halves of unnormalized maximally entangled pairs and retaining the outputs and references. Causality gives

```math
\mathrm{tr}_{\mathrm{out}_j} C_j=I_{\mathrm{in}_j}\otimes C_{j-1},
\qquad \mathrm{tr}\, C_j=d^j .
```

Order later slots first. Pick the full-rank depolarizing Choi matrix $`J=I/d`$ on a port pair. The residual $`C_j-J\otimes C_{j-1}`$ has zero partial trace on the latest output. Pick a fixed real Hermitian basis $`F_a`$ for this one-slot kernel. Scale its elements so $`J\pm F_a`$ are channel Choi matrices, possible by strict positivity. For earlier slots use a fixed real Hermitian basis $`B_b`$ of completely positive trace-nonincreasing maps. Such a basis consists of rank-one projectors on coordinate vectors and normalized real and imaginary pair sums. Their partial traces are positive of trace one and thus bounded by the identity.

Expand the residual in products

```math
F_a\otimes B_{b_{j-1}}\otimes\cdots\otimes B_{b_1}.
```

The expansion exists by the partial-trace constraint. Its coefficient sum in absolute value is at most $`K^j`$ for a fixed $`K`$. Indeed extend the $`F_a`$ basis to the whole Hermitian space and use the trace-dual bases for all factors. If their maximum operator norm is at most $`D\ge1`$, each coefficient is at most $`2d^j D^j`$ by the trace norm triangle inequality. There are at most $`d^{4j}`$ coefficients.

**Each product is exactly half a difference of normalized processors.** In earlier slots run the indicated maps as the success outcomes of binary instruments, filling each missing trace by a fixed output state on failure. Store only an all-success flag. In slot $`j`$ the two processors use $`J+F_a`$ and $`J-F_a`$ respectively on success, and the same $`J`$ otherwise. All failure paths cancel. Append $`J`$ at all later visits. The sign is a fixed choice between whole processors before the experiment, independent of the outcomes.

Telescoping the residuals from $`1`$ to $`N`$, together with the all-$`J`$ processor, gives cost at most $`1+\sum_{j=1}^N K^j\le C^N`$ after increasing the constant. Choi equality gives exact equality on arbitrary adaptive testers by multilinear contraction, including subnormalized records. This establishes the upper bound without coherent storage between visits.

## Limits

The witness concerns exact signed reproduction. Its ideal signal decreases with the horizon, so it gives no fixed-error exponential conclusion by itself. The upper bound need not be efficient to compile and gives no sharp exponential base. [Brenner, Piveteau and Sutter](https://arxiv.org/abs/2302.03366) analyze wire cutting with classical communication. Here the tester sees sequential visits of a hidden rotor, and every signed term is itself a complete causal processor.

## Reproducing the example

Run `python3 verification/check_rotor_parity.py` from the repository root. The [check](../verification/check_rotor_parity.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Quantum-Rotor-Memory/tree/51da1d6f22c228c40f523039761148227faa4618/science) and the [second model](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/tree/03e53a79cac32ddb3cb085494d0824e3636bf024/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
