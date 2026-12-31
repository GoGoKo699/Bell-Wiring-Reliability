# When a tiny error allowance still saves dimension

[Overview](../README.md) · [Starting result](result.md) · [Finite check](../verification/check_rare_columns.py)

## The scale between small errors and zero

Keep the known-frame fixed-source [wiring experiment](result.md), with fixed 0 < a < 1. Write L=ln(1/a). For any fixed γ > 0, requiring conditional error at most exp(−γ n ln n) costs

```math
d_{\mathrm{required}}\sim\frac{n^2\min(\gamma^2,1)}{2L}.
```

At γ ≥ 1 this is already the leading zero-error cost. A one-message receiver attains the same leading dimension. The proof uses rare macroscopic columns instead of a Gaussian approximation to the Gram spectrum.

## A content tail on the factorial scale

Under Plancherel probability f²/n! let C be the sum of column index minus row index over boxes. Write rᵢ and cⱼ for row and column lengths. Then 2C = Σrᵢ²−Σcⱼ². For 0 < s < 1,

```math
\frac{\ln\Pr(2C\le -s^2 n^2)}{n\ln n}\to -s.
```

For the upper bound mark the columns at least ηn tall for fixed 0 < η < s². Their total size k satisfies k² ≥ (s²−η)n² since all smaller columns contribute at most ηn². There are at most 1/η marked columns. A standard tableau is specified by assigning entries to these columns or to the remainder, and filling a tableau of the residual shape after removing those leftmost columns. A column must be increasing. The assignment count is at most (1+1/η)^n and the remaining tableau count at most √((n−k)!) by the sum-of-squares identity. There are fewer than 2^n partitions. Stirling's formula gives an upper exponent at most −√(s²−η). Let η decrease to zero.

For the lower bound take k = ceil(tn) with s < t < 1. Among partitions of n−k one has both width and height O(√n) and tableau count at least √((n−k)!) exp(−O(n)). For example fill a nearly square rectangle with a partial last row. The hook formula bounds each hook by O(√n), giving the stated count. Prepend a column of height k containing 1 through k and shift all residual entries by k. This is a valid injection of tableaux, square sums give 2C = −k²+o(n²), and this shape alone has mass at least exp(−tn ln n−O(n)). Let t decrease to s.

## Applying the filter

For d/n² → c > 0 the product formula in the original calculation gives ln R = C/d + O(1/n) uniformly, by summing squared contents. Typical R tends in probability to one by the tail and transpose symmetry. The clipping threshold squared therefore tends to a at fixed acceptance. For fixed u below a the variance of the clipped amplitude is bounded below by a positive constant times Pr(R≤u), by pairing such outcomes with values at least √a. For fixed u above a and below one it is bounded above by a constant times Pr(R≤u), since clipping is constant off this event. Sending the two thresholds to a gives

```math
\frac{\ln e^*}{n\ln n}\to-\sqrt{2cL}\qquad(0\lt 2cL\lt 1).
```

For a lower bound uniform over all smaller dimensions, ln R ≤ C/d, including missing shapes with R=0. If c is below the proposed dimension coefficient choose t strictly between √(2cL) and min(γ,1). The single long-column construction forces R below a fixed u < a for all d ≤ cn². Even without concentration, a clipped amplitude X with E X²=a and mass p below √u has variance at least p(√a−√u)²/2 by comparing X to √a in mean square. Thus every such d fails. Above the coefficient use the exponent if γ < 1 or the existing zero-error formula otherwise. All sufficient dimensions are eventually above n, where the one-way simulation applies. No finite-size equality at the transition is implied.
