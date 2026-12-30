# The memory of a hidden rotor

A rotor has momentum basis $|k\rangle$, indexed by all integers, and starts in $|0\rangle$. Its two elementary operations are

```math
 X|k\rangle=|k+1\rangle,\qquad
 Z_\alpha|k\rangle=e^{2\pi i\alpha k}|k\rangle.
```

At each of N visits a probe selects identity, either operation or either inverse by a coherent five-valued control. The device applies the controlled operation, returns the probe unchanged in the control basis, and retains the rotor. No access to the rotor itself is given. The known real parameter $\alpha$ is measured in turns. The relation $Z_\alpha X=e^{2\pi i\alpha} X Z_\alpha$ gives a measurable relative phase.

A simulator may use general instruments, unlimited classical storage and a coherent memory of dimension at most D after each visit. Count every coherent register crossing a cut. Error is the supremum of final trace distance over all external strategies using arbitrary reference systems, intermediate operations and measurements. There is no restriction on the simulator's computation within a visit, and its design may depend on N and $\alpha$. Let $D_\epsilon$ be the minimum dimension at fixed $0\lt\epsilon\le1/10$.

## A resonance law

Let $\Vert x\Vert_{\mathbb Z}$ be distance to the nearest integer. Define

```math
 R_N=\min\left\{N,\ \min_{1\le q\le N}
 \left(q+N^2\|q\alpha\|_{\mathbb Z}\right)\right\}.
```

Then $D_\epsilon=\Theta_\epsilon(R_N)$ uniformly in N and $\alpha$. Memory in qubits is the ceiling of the base-two logarithm of the dimension.

* At a reduced rational p/q and $N\ge q$, the scale is q. A classical angle and q coherent levels simulate exactly.
* If $q\Vert q\alpha\Vert_{\mathbb Z}$ has a strictly positive lower bound, the dimension grows linearly with N. The golden ratio is an example. For nearest integer p the nonzero integer $p^2-pq-q^2$ factors into the two conjugate errors, the larger of which is $O(q)$.
* At fixed q with a small offset $\delta=\alpha-p/q$, the candidate cost is $q(1+N^2|\delta|)$ when $q|\delta|\le1/2$. Another denominator can still be better. For example $\alpha=N^{-3/2}$ gives order $\sqrt N$ since no $q\le N$ wraps around at large N.

The limit concerns repeated access to a linear momentum phase and a translation. A quadratic free-rotor phase or loss of the probe between visits changes the model.

[Storage lower bound and simulation](result.md) · [Related work](../references/README.md)
