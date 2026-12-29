# A phase gate with a late choice of levels

Use an unknown diagonal qutrit gate N times. Only afterward learn which two of its three phases will be needed and receive the data qubit. On success the device must implement the requested gate exactly, including on entangled inputs.

| What has to be stored? | Optimal worst-case failure |
|---|---|
| One pair known in advance | 1/(N+1) |
| Any one pair chosen later | (1 + √(2/3) + o(1))/N |
| The whole diagonal qutrit gate | 2/(N+2) |

The intermediate constant comes from cutting the corners off the triangle of all occupation counts. A uniform superposition on the optimal subset, a random relabeling of the three levels and a coherent shift at retrieval suffice. The number of stored quantum labels is at most (N+1)(N+2)/2. The finite formula below applies even to adaptive storage with unrestricted quantum memory. It counts forward calls, with arbitrary known controls and no inverse or controlled bypass of the unknown device.

## Read the argument

1. [From a query program to a weighted triangle](science/program.md)
2. [An exact finite optimization](science/proof.md)
3. [The three failure scales](science/constants.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
~~~

Enumeration of every nonempty subset for N=1 through 4 matches the balanced-level formula using rational arithmetic. The asymptotic constant requires the separate limiting argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
