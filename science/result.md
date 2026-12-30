# Reading momentum coherently and storing a narrow angle packet

We prove the [resonance law](model.md). The lower bound uses only one cut. The upper bound constructs a single causal simulator for the entire experiment.

## A separated list of phases

Put

```math
 \lambda=\min\!\left(1,\min_{1\le q\le N}
 \max\{q/N,N\|q\alpha\|_{\mathbb Z}\}\right).
```

Then $N\lambda\le R_N\le 2N\lambda$. This is the shortest nonzero sup norm, capped at one, in the determinant-one lattice

```math
 \Lambda=\{(k/N,N(k\alpha-j)):k,j\in\mathbb Z\}.
```

Indeed $k=0$ and $|k|\gt N$ cannot improve the cap.

Fix a large absolute constant A. Among the phases $k\alpha\bmod1$ for $0\le k\le\lfloor N/4\rfloor$, any arc of length $2A/N$ contains at most $C_A/\lambda$ entries counting repeats. For large N, lift the arc to the real line. The corresponding lattice points lie in a rectangle of width at most one and height $2A$. If $\lambda(2A+1)\lt1$, the determinant of the shortest vector with every point difference has absolute value less than one and is an integer. All these differences are collinear, hence the rectangle contains at most $1+O(A/\lambda)$ such points. Otherwise ordinary packing by squares of side $\lambda$ gives a constant depending only on A. Small bounded N can be absorbed in the constants.

Greedily select indices and delete their neighboring phases within $A/N$. A list of size $M\ge c_A R_N$ remains selected, with pairwise circular distance at least $A/N$.

## Transmitting an entangled label across one cut

Before the cut, prepare the uniform superposition of the M labels in a register held on the early side. Using at most $\lfloor N/4\rfloor$ visits, apply X for the first k visits controlled by label k, returning and uncomputing each selector. The result is

```math
 M^{-1/2}\sum_k |k\rangle_A|k\rangle_{\rm rotor}.
```

After the cut, never use A again. Prepare an independent uniform clock over $j=0,\ldots,J-1$ for $J=\lfloor N/2\rfloor$. Controlled waits for j visits realize the phase vector with components $e^{2\pi i j k\alpha}/\sqrt J$. A Fourier transform and nearest-list decision identify k with error $O(1/A)$ uniformly. Indeed a grid point at circular distance x has probability at most $1/(4J^2x^2)$ by the geometric sum. Sum beyond $A/(2N)$ and use $J=\Theta(N)$.

Perform this decision coherently, copy its label into B and undo the decision arithmetic and the Fourier transform. The resulting vector differs from the one with the exact copied label by norm at most $\sqrt{2\,O(1/A)}$ for each k, hence also in superposition by orthogonality on A. The original clock phase vector can now be unprepared locally using the known k in B and the specified value of $\alpha$. This step costs **no second rotor interrogation**. Controlled inverse shifts from B then reset the rotor in at most $\lfloor N/4\rfloor$ visits. Choose A large enough to give fidelity at least 0.95 with an M-dimensional maximally entangled pair.

A simulator has only a D-dimensional quantum message and a classical record crossing that cut. Conditioned on a record the final state of A and B has Schmidt number at most D, because all later processing acts on the far side. Its overlap with the target projector is at most $D/M$, also after mixing. The strategy error subtracts at most $\epsilon$ from the pass probability. This gives $D\ge(0.95-\epsilon) M$. For bounded N the trivial $D\ge1$ suffices after adjusting constants.

## A full-horizon simulator

One exact solution uses momentum levels from $-N$ through N, closing the shift cyclically outside the reachable range. Now fix integers p and q with $1\le q\le N$ and write $\alpha=p/q+\delta$. In the Fourier picture $|k\rangle$ is $e^{2\pi i k x}$ on the unit circle. The initial wave is constant, X multiplies by $e^{2\pi i x}$ and $Z_\alpha$ translates the wave argument by $\alpha$.

For $\delta=0$, write the angle as a residue $y\in[0,1/q)$ and a branch index $r\in\mathbb Z_q$, with $x=y+r/q$. Both operations are block diagonal in y. Draw y uniformly and use a uniform coherent superposition of the q branches. The initial constant wave gives exactly this mixture after tracing the untouched label.  An exact finite replacement follows by sampling x uniformly on a full-circle grid of more than $2N$ points and forming the q branches $x+r/q$. Averaged matrix elements of any two length-N paths retain only Fourier frequency zero, exactly as for continuous x. Linearity also covers adaptive probes.

For $\delta\ne0$ put $w_0=N|\delta|/\tau$ with a small constant $\tau$ depending on $\epsilon$. If $q w_0\ge1/2$, the momentum solution already costs $O_\epsilon(q+qN^2|\delta|)$. Otherwise subdivide the y interval into B equal cells with $B=\lfloor1/(q w_0)\rfloor$ and width $w=1/(qB)$ between $w_0$ and $2w_0$.

### Separating the cells

In every cell use a smooth, normalized packet in the rescaled coordinate $u\in[-1/2,1/2)$, supported at distance at least $2\tau$ from either endpoint. It can approximate the constant unit vector in $L^2$ to $O(\sqrt\tau)$ by tapering over intervals of length $3\tau$. Use the same packet in all cells and branches with equal amplitudes. Replacing the initial wave by this pure wave changes the operational error by at most $O(\sqrt\tau)$ by trace-distance contractivity.

Each wait permutes r by a fixed shift and translates u by at most $|\delta|/w\le\tau/N$. For every sequence of up to N controls the packet support stays at least $\tau$ from the endpoints. This remains true under superposition and external interventions, which do not enlarge the union of reachable supports. Consequently the cell label never mixes. Tracing the rotor makes its coherent superposition equivalent to a uniformly sampled **classical** label.

Use a periodic u coordinate within one such cell. The multiplier X has a known unit-modulus scalar depending on the cell and r times $e^{2\pi i w u}$. Replace u in that exponential by a real smooth periodic function f equal to u at distance at least $\tau$ from the endpoints. The replacement acts identically on all reachable supports. Translation of u is now diagonal in its integer Fourier basis. The only operation that mixes those Fourier modes is multiplication by $\exp(\pm 2\pi i w f)$.

### Compressing the packet without paying an error at every projection

Let P project onto Fourier indices $|l|\le H$. Implement each multiplier as the exact exponential of the compressed generator $P f P$ on this range, with the same scalar and factor $\pm2\pi w$. Keep the translations and branch permutations exact. A smooth comparison operator C is diagonal on the Fourier indices, equals one on $|l|\le H/2$, decreases linearly to zero by H and vanishes outside. It commutes with translations. Smoothness of f gives

```math
 \|[C,f]\|\le \frac2H\sum_{j\in\mathbb Z}|j|\,|\widehat f(j)|
 \le C_\tau/H.
```

Indeed each Fourier shift changes the diagonal by at most $2|j|/H$. As $PC=C$, one has $P f P C-C f=P[f,C]$. Integrating the difference of the exponentials along the generator therefore gives a one-step intertwining error at most $C'_\tau w/H$. The same bound holds for a coherent selector by the block-diagonal norm rule.

Initialize the finite simulation with the normalized C-filtered packet. By smoothness the initial norm error is $O_\tau(1/H)$. Purify the tester and telescope the intertwining relation through the full circuit. The finite final vector differs from C applied to the actual packet evolution by at most $e=O_\tau((1+Nw)/H)$. Its norm is one, so the discarded norm of the actual vector under $I-C$ is at most $\sqrt{2e}$, using $(I-C)^2\le I-C^2$. This last step matters because C is a contraction only.

Choose $\tau$ first, then $H=\lceil C_\epsilon(1+Nw)\rceil$ with a sufficiently large constant. The total trace distance is at most $\epsilon$ for every adaptive tester. The coherent dimension is

```math
 q(2H+1)=O_\epsilon(q+q N^2|\delta|).
```

Choose p nearest to $q\alpha$ and minimize over q together with the exact momentum simulation. This proves the stated law. Constants can grow as the desired simulation error decreases.

[Return to the rotor question](../README.md)
