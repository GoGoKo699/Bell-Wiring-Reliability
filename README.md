# Certifying the wiring of shuffled Bell pairs

A source supplies n maximally entangled pairs in a known basis. One lab’s slots are scrambled by a uniform permutation. The receiver may reject a batch, but accepting it commits to the **entire wiring**.

Suppose the receiver must accept a fixed fraction a strictly between zero and one. How large must each end of a pair be?

| Conditional error on accepted batches | Leading local dimension |
|---|---|
| At most one in n | n√ln n / ln(1/a) |
| At most one in n² | n√(2 ln n) / ln(1/a) |
| Zero | n² / [2 ln(1/a)] |

A filter reduces the strongest components of the quantum states until their combined weight meets the acceptance requirement. Errors come from the few components too weak to meet that level. The calculation uses their lower tail, which is invisible in a fixed-error approximation.

These leading costs hold even if the laboratories have only one classical message from the first bank to the second, with joint operations allowed inside each bank. The source is fixed, and there is no opportunity to prepare a different input before the shuffle.

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with NumPy. Directly constructed permutation states give conditional error 0.0284403727 at n = d = 3 and acceptance 0.6.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Certifying uncalibrated Bell wiring

With fixed unknown port rotations and zero tolerance for wrong wirings, optimal acceptance is the probability of no repeated spin and multiplicity label. For two pairs and two shots it is 3/8.

[Derivation](science/fixed-frame-wiring.md) · [Quantum-Hidden-Source-Pairing](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing)

## When a tiny error allowance still saves dimension

For required error exp(−γ n ln n) at fixed acceptance a, the least Bell dimension is asymptotic to n² min(γ²,1)/(2 ln(1/a)), even with one classical message.

[Proof and scope](science/rare-columns.md) · [Reproduce the calculation](verification/README.md#rare-columns)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
