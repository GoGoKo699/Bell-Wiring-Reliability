# When port frames are unknown

A source emits n qubit Bell pairs across two labeled banks in each of k shots, keeping a uniform permutation fixed. Every port has a separate unknown rotation fixed across shots. Rejecting is allowed, but a reported permutation must be correct for every frame. The [known-basis filter](result.md) now applies separately at each spin label. The [full unknown-frame analysis](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing/blob/ffde81855d4c1ebfe3ad259068f552208a55384e/science/fixed-frame-wiring.md) gives the resulting limit.

## Computing acceptance without a Gram matrix of size n factorial

Decompose each port into spins j with dimension $`d_j=2j+1`$ and multiplicity $`m_j=\binom{k}{k/2-j}-\binom{k}{k/2-j-1}`$. Use conjugate bases across banks. The maximally entangled vector of dimension $`2^k`$ links equal spins. Its multiplicity factors remain maximally entangled under all local rotations. Average independently over fixed port rotations for an upper bound. This erases the spin vectors and leaves classical spin lists with uniform compatible permutations. Given occupancy h at spin j the corresponding Gram matrix has minimum eigenvalue $`\prod_{i=0}^{h-1}(1-i/m_j)`$ for $`h\le m_j`$, and zero otherwise. These minima multiply since the full conditional Gram matrix is a tensor product. A joint error-free filter cannot exceed the minimum eigenvalue after symmetrizing over the compatible permutations.

Reading spin and multiplicity indices and requiring all links to have distinct joint labels attains this bound for every frame. Thus the optimum is

```math
n!\,[z^n]\prod_j (1+z d_j/2^k)^{m_j}.
```

Each multiplicity index contributes one factor. One can multiply the polynomials keeping only degrees through n. At $`k=2`$ the factors have probabilities $`1/4`$ and $`3/4`$, giving $`3/8`$ for two links. At $`k=3`$ the spin-half space has multiplicity two. Equal spins can now survive the filter if their multiplicity labels differ.

The collision probability per pair is $`\sum_j m_jd_j^2/4^k\sim2\sqrt{2/\pi}\sqrt k/2^k`$ by the binomial central limit theorem. At $`n^2\sqrt k/2^k\to\lambda\in(0,\infty)`$ the largest label probability times n vanishes, so overlapping collisions disappear in every fixed factorial moment. Acceptance tends to $`\exp(-\sqrt{2/\pi}\lambda)`$. This result concerns zero accepted errors. The clipped-amplitude curve for positive error would also require allocating acceptance across different spin lists.

[Overview](../README.md)

[Companion analysis in Quantum-Hidden-Source-Pairing](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing/blob/ffde81855d4c1ebfe3ad259068f552208a55384e/science/fixed-frame-wiring.md). Separate the spin action of the port rotations from the untouched multiplicity spaces. Derive the two-shot label probabilities.
