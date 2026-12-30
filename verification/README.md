# Reproduce the finite checks

From the project root, with Python 3.10 or newer using only the standard library, run

```sh
python3 verify.py
```

The check compares every pair of length-three rotor paths with a direct simulation on three rational phase grids. Grid averaging is performed independently of the integer momentum update. The three rotation angles in turns are 1/2, 1/3 and 2/5. All 15,625 path pairs per angle must agree within 10⁻¹¹. This tests exact rational fibers.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
