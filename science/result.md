# Acceptance, error and the cost of a trustworthy permutation

## Experiment and main theorem

Write $`H=n!`$ and $`D=d^n`$. For a uniform permutation g of n labels the state is

```math
|\Psi_g\rangle=(I\otimes U_g)|\Phi_D\rangle,\qquad
|\Phi_D\rangle=D^{-1/2}\sum_{i=1}^D |i,i\rangle ,
```

where $`U_g`$ permutes the n tensor factors on Bob's bank of d-level systems. Alice holds the first bank. There is one supplied batch in a known basis, no extra shared entanglement and no choice of source. A measurement gives either a permutation or a rejection. Require acceptance at least $`a\in(0,1)`$, fixed as n grows. Let $`e_*(n,d,a)`$ be the minimum conditional probability of a wrong permutation, allowing a joint measurement. Random thinning makes acceptance exactly a without changing conditional error. Random relabeling before measurement with inverse relabeling on output makes both probabilities uniform over g, so the same optimum is available with per-permutation guarantees.

For any sequence $`t\to\infty`$ with $`t=o(\sqrt n)`$, the **least** local dimension sufficient for $`e_*\le e^{-t}`$ is asymptotic to

```math
d_{\rm req}\sim \frac{n\sqrt t}{\ln(1/a)}.
```

For exactly zero error it is asymptotic to $`n^2/[2\ln(1/a)]`$. Both conclusions also hold for one classical message from Alice to Bob. For polynomial error take $`t=k\ln n`$ with fixed positive k.

## The Gram spectrum of the fixed source

Let V have columns $`|\Psi_g\rangle`$. The Gram matrix $`G=V^\dagger V`$ has entries $`d^{\#\mathrm{cycles}(g^{-1}g')-n}`$. This follows by counting tensor strings fixed by a permutation. The kernel is central and invariant under both left and right translations of the index set.

We use the representation calculation from [Bell Pair Wiring Recovery](https://github.com/GoGoKo699/Bell-Pair-Wiring-Recovery/blob/31d1dab745b6bf2724c467037d3294743098f347/science/results.md). To spell out the normalization, write $`f_\lambda`$ for the dimension of the symmetric group irrep of shape λ and $`m_\lambda`$ for its multiplicity in the tensor bank. The kernel is the character $`\sum_\lambda m_\lambda\chi_\lambda/D`$. Character orthogonality gives a scalar on each regular isotypic block of dimension $`f_\lambda^2`$. With Plancherel probabilities h those scalars are

```math
h_\lambda=\frac{f_\lambda^2}{H},\qquad
R_\lambda=\frac{H m_\lambda}{Df_\lambda}
=\prod_{(i,j)\in\lambda}\left(1+\frac{j-i}{d}\right).
```

The last equality uses the hook length and hook content formulas as in [the critical scale](https://github.com/GoGoKo699/Bell-Pair-Wiring-Recovery/blob/31d1dab745b6bf2724c467037d3294743098f347/science/analysis.md). A shape with more than d rows gives zero. Averages below are under h, so $`\mathbb E R=1`$.

## The optimal filter at fixed acceptance

Average a candidate measurement over the left and right actions, relabeling its guesses. The actions are implemented by permutations of the two physical banks. The total conclusive effect Q is now invariant. First filter by $`\sqrt Q`$, then use a measurement on success. This representation entails no loss, since conjugating each conclusive effect by the inverse square root on the support of Q gives a POVM there.

The accepted vectors have Gram matrix $`V^\dagger QV`$. In the regular representation the joint left-right action has one copy of each irreducible product $`V_\lambda\otimes V_\lambda^*`$. Commutation therefore means this Gram matrix is scalar, say $`X_\lambda^2`$, on each block. Conversely any

```math
0\le X_\lambda\le\sqrt{R_\lambda},\qquad \mathbb E X^2=a
```

is attainable. In the polar decomposition $`V=J\sqrt G`$, place $`X_\lambda^2/R_\lambda`$ on the corresponding block transported by J for positive R, and zero elsewhere. This defines a valid effect.

For completeness let Y have the unnormalized accepted vectors as columns, with $`B=Y^\dagger Y`$. The square root $`\sqrt B`$ has constant diagonal $`s=\mathrm{Tr}(\sqrt B)/H=\mathbb E X`$. The polar-factor measurement vectors $`YB^{-1/2}|g\rangle`$ resolve the orbit span and give unconditioned correct mass $`s^2`$. Inverses use supports throughout. This is optimal because

```math
 \frac{s}{H}\sqrt{YY^\dagger}
 \ \ge\ \frac1H Y|g\rangle\langle g|Y^\dagger
```

for each g. Indeed the squared norm of $`(YY^\dagger)^{-1/4}Y|g\rangle`$ is s, so conjugation gives the inequality. Summing its trace against guessing effects proves the upper bound.

Thus we maximize $`\mathbb E X`$ at fixed second moment a. Choose b with $`\mathbb E\min(R,b^2)=a`$. It exists by continuity. The pointwise maximizer of $`x-x^2/(2b)`$ on each allowed interval is the clipped amplitude. Therefore

```math
X=\min(\sqrt R,b),\qquad
e_*(n,d,a)=\frac{\mathrm{Var}(X)}{a}.
```

The square root is essential. Clipping eigenvalues and treating them as amplitudes would square the zero-error acceptance incorrectly.

## Zero accepted errors

Zero variance requires every amplitude to equal $`\sqrt a`$. For $`d\lt n`$ the column shape is absent. For $`d\ge n`$ the smallest R is the column product

```math
\prod_{j=0}^{n-1}(1-j/d).
```

Indeed in any standard tableau the box added at step j has row at most j and column at least one. Its content is at least 1−j. The column attains every minimum. With $`d\sim c n^2`$, the log product is $`-n(n-1)/(2d)+O(n^3/d^2)`$. Monotonicity of the product gives the stated threshold. Measuring both banks in the fixed basis and accepting only distinct labels realizes precisely this zero-error acceptance.

## A lower-tail estimate beyond the normal limit

Let $`C=\sum_{(i,j)\in\lambda}(j-i)`$. We first prove for each fixed $`x\gt0`$ that

```math
 \lim_{n\to\infty}\frac1t\ln\Pr_h(C\le -xn\sqrt t)=-x^2.
```

Use Plancherel growth, adding one box at each step, with terminal shape law h. For the added content $`Z_j`$ at step j, conditional on the preceding shape,

```math
 \mathbb E[Z_j\mid\mathcal F_{j-1}]=0,\qquad
 \mathbb E[Z_j^2\mid\mathcal F_{j-1}]=j-1 .
```

These are the growth facts in [Fulman, Lemmas 2.1–2.2](https://arxiv.org/pdf/math/0503227). An additive central-limit error can exceed the tail probability needed here.

Once the first row or column exceeds $`4\sqrt n`$, replace subsequent contents by independent fair signs times $`\sqrt{j-1}`$. The modified increments have the same conditional moments and absolute values bounded by $`5\sqrt n`$. The change has probability at most $`\exp(-c_0\sqrt n)`$ for an absolute positive constant. Indeed lengths increase during growth, and by the Robinson–Schensted correspondence the terminal lengths have the distribution of longest increasing and decreasing subsequences in a uniform permutation. For $`r=\lceil4\sqrt n\rceil`$, the union bound gives $`2\binom nr/r!\le2(e^2n/r^2)^r`$. This is negligible at speed t.

Write $`C'`$ for the modified sum and $`Y=C'/(n\sqrt t)`$. For fixed real θ put $`u=\theta\sqrt t/n`$. The uniform bound on the increments gives $`|uZ'_j|=o(1)`$. Expanding each conditional exponential, the cubic remainder is at most a constant times $`|u|\sqrt n`$ times the quadratic term. The logarithm introduces another relative error $`O(u^2n)`$. Thus each conditional log moment is $`u^2(j-1)(1+o(1))/2`$, uniformly in the history and j, with the first step identically zero. Iterating the resulting deterministic upper and lower envelopes gives

```math
\Lambda_n(\theta)=\frac1t\ln\mathbb E e^{\theta tY}
\longrightarrow \theta^2/4 .
```

Exponential Markov with $`\theta=-2x`$ gives the upper tail estimate on the negative side. For the matching lower estimate, fix $`y\lt-x`$ and tilt by the normalized density $`e^{2ytY-t\Lambda_n(2y)}`$. Under this tilted law Y concentrates at y. Indeed for each positive δ, exponential Markov applied to $`\pm(Y-y)`$ with parameter $`2\delta t`$ gives a limiting upper log probability per t of at most $`-\delta^2`$ for either deviation by δ. Untilting on $`|Y-y|\le\delta`$ gives limiting lower log mass per t at least $`-y^2-2|y|\delta`$. Take δ small enough that the event lies below −x, then let δ decrease to zero and y increase to −x. The exponentially rarer modification does not affect either bound.

Suppose now $`d/(n\sqrt t)\to c\in(0,\infty)`$. On shapes with both lengths at most $`4\sqrt n`$, summing the logarithmic Taylor remainder gives

```math
 \ln R=C/d+O(n^2/d^2)=C/d+O(1/t).
```

For any fixed $`0\lt u_0\lt1`$ the content estimate, squeezed at adjacent fixed thresholds, yields

```math
 \lim\frac1t\ln\Pr_h(R\le u_0)=-c^2\ln^2 u_0 .
```

Also R tends to one in probability, by the same content moments and Taylor bound.

## From a tail to an error exponent

The clipping point $`b^2`$ tends to a. It is at least a, and at any fixed level slightly above a but below one, the clipped second moment tends to that larger level. Comparing X to the constant b gives

```math
 \mathrm{Var}(X)\le b^2\Pr(R\le b^2).
```

Conversely, for any fixed $`u_0\lt a`$ with $`u_0>0`$, the identity $`2\mathrm{Var}(X)=\mathbb E[(X-\sqrt a)^2]\,(1+\mathbb E X/\sqrt a)`$ yields

```math
 \mathrm{Var}(X)\ge
 \tfrac12(\sqrt a-\sqrt{u_0})^2\Pr(R\le u_0).
```

Let the thresholds approach a from either side. We obtain

```math
 \lim\frac1t\ln e_*=-c^2\ln^2 a.
```

For sufficiency take any c above $`1/\ln(1/a)`$. To exclude **all** smaller dimensions below a fixed subcritical coefficient c, use $`\ln R\le C/d`$, with zero R interpreted as log minus infinity. For every $`d\le cn\sqrt t`$, the event $`C\le c n\sqrt t\ln u_0`$ guarantees $`R\le u_0`$. Choose $`u_0\lt a`$ close enough to a that $`c^2\ln^2u_0\lt1`$. The lower variance bound then gives error larger than $`e^{-t}`$. No monotonicity assumption on the general finite error is required.

## One classical message is sufficient in the relevant range

For $`d\ge n`$ every multiplicity $`m_\lambda`$ is at least $`f_\lambda`$, since $`m_\lambda/f_\lambda=d^nR_\lambda/H\ge\binom dn`$ by the column product. On Bob's bank choose a seed with squared block weights $`f_\lambda m_\lambda/D`$, maximally entangled between each irrep and an equal-dimensional subspace of its multiplicity space. Its permutation orbit has matrix coefficients $`\sum_\lambda m_\lambda\chi_\lambda(g)/D`$, exactly the Gram kernel above.

Random independent phases per block remove off-diagonal blocks upon averaging. Uniform generalized Pauli rotations on each multiplicity space depolarize that factor and commute with the permutation. Averaging these rotated seeds therefore gives $`I/D`$ on Bob's bank. Alice can prepare the ensemble by measuring her half of the initial maximally entangled state. Explicitly an ensemble member $`|v\rangle`$ of probability p uses effect $`Dp|\bar v\rangle\langle\bar v|`$ in the shared basis. These effects sum to the identity. Send the outcome, undo the commuting rotations and apply the optimal orbit measurement on Bob's bank. Equal Gram matrices give an isometry between the spans, so this reproduces the full acceptance and error curve. The construction can use finite phase signs and finite Pauli sets. No communication-length or gate-efficiency bound is asserted.

## Relation to other discrimination tasks

[Bagan et al.](https://arxiv.org/abs/1206.4145) give a general inconclusive-filter framework. [Unitary-process discrimination with an error margin](https://arxiv.org/abs/0912.2610) allows an optimized input in its quantum color-coding example. Such a probe can achieve certainty at d=n, while fixed Bell pairs there permit zero-error acceptance only $`n!/n^n`$. The earlier [mandatory-answer wiring analysis](https://github.com/GoGoKo699/Bell-Pair-Wiring-Recovery) gives a normal limit on the scale d proportional to n. A fixed nonzero rejection rate changes the relevant calculation to the rare tail of the spectrum. The result here assumes ideal pairs and a fixed acceptance strictly inside the unit interval. It does not claim general exponential-rate asymptotics beyond the stated range of t.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)

## When a tiny error allowance still saves dimension

For required error exp(−γ n ln n) at fixed acceptance a, the least Bell dimension is asymptotic to n² min(γ²,1)/(2 ln(1/a)), even with one classical message. See the [derivation and assumptions](rare-columns.md).
