# Common configurations in planar sets with few distances

Juan Sebastian Prieto · AI-generated research draft for external checking

[The main note](PROOF.md) addresses the **limit question** on printed page 33 of [Erdős (1988)](https://users.renyi.hu/~p_erdos/1988-32.pdf#page=2). It is a deduction from two specific propositions in [Price v1](https://hexagonmath.org/2612.03581v1), not an independent verification of that recent manuscript. It does **not** solve the nonuniqueness question in [catalog entry 91](https://www.erdosproblems.com/91). The two questions concern opposite bounds on the same function. In [§8 of Amit v3](https://hexagonmath.org/pdf/2612.04304v3) the author explicitly reports that AI readers could not close all gaps in Price's manuscript. We isolate the exact statements used rather than treating those readings as certification.

The key counting argument is in §3: the parameter is common to all sets, whereas directions and translations are independent. No progression inside an original set is assumed. Section 5 is a separate strengthening with additional dependencies. The [companion note](FIELDS.md) investigates a more general sharp power law under Goel's arithmetic core and height estimates. See [research log](RESEARCH.md) for status and limitations.

## Reproduce the small finite checks

From this directory run `python3 -I check.py` with assertions enabled. No packages, network access, downloaded papers or data files are required. [The script](check.py) uses integer pairs only. It enumerates all nonempty subsets of a 3 by 2 grid and progressive initial intervals for each admissible step up to sign; it also checks one three-direction example, translated triangular-lattice samples and the collinear triple ratios of square and triangular grids. The sign convention is one representative per direction pair, not a test of all relative orientations. These checks do not verify the asymptotic theorems, test global minimality or replace the proof.
