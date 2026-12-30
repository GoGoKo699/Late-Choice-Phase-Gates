# Reproduce the finite checks

Use Python 3.10 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
~~~

Run the separate [crossover certificate](check_crossover.py) with `python3 -B verification/check_crossover.py`. Machin’s identity and alternating series bound π and the Gaussian tails. Integer square roots bound the remaining radicals. It encloses both signs at the switch and checks the unequal profile against the two limiting curves. See the [proof of global optimality](../science/crossover.md).

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.
