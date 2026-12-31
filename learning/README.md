# How much do two wirings overlap?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 3 and 7.

Different permutations label nonorthogonal Bell states. Use the Gram matrix to locate directions where discrimination is hard. Allowing a heralded rejection changes which of these directions constrain a small error.

The first 9 steps establish the objects needed to ask **how much do two wirings overlap?** The remaining 21 develop the argument for **why is a tiny error different from zero error?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Write the fixed joint state before any permutation.

**M02** · Identify the measured output alphabet including rejection.

**M03** · Distinguish conditional error from unconditioned wrong mass.

**M04** · Use thinning and relabeling to equalize acceptance.

**M05** · Count the fixed tensor strings of a permutation.

**M06** · Derive the central Gram kernel from the pair overlaps.

**M07** · List the irreducible dimensions for three labels.

**M08** · Normalize the block weights under Plancherel measure.

**M09** · Calculate the content product for a column diagram.

## Why is a tiny error different from zero error?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M10** · Average a conclusive effect under left and right actions.

**M11** · Factor a measurement into a filter and a conditional guess.

**M12** · Characterize attainable accepted Gram spectra using polar decomposition.

**M13** · Derive the square-root measurement on an unnormalized orbit.

**M14** · Prove the matching upper bound by a dominating operator.

**M15** · Maximize the mean accepted amplitude at fixed second moment.

**M16** · Derive conditional error as a scaled variance.

**M17** · Check the three-pair example from explicit permutations.

**M18** · Evaluate the largest zero-error acceptance.

**M19** · Recover that acceptance with distinct basis labels.

**M20** · Use growth of a Young diagram to express its total content.

**M21** · Bound long rows and columns by counting monotone subsequences.

**M22** · Replace rare increments while preserving conditional variance.

**M23** · Control the conditional log moment remainder.

**M24** · Obtain the lower-tail exponent by changing measure.

**M25** · Translate the content deviation to the Gram likelihood.

**M26** · Squeeze the clipped variance between two tail events.

**M27** · Exclude all subcritical dimensions without finite monotonicity.

**M28** · Construct an orbit with the same kernel in a single tensor bank.

**M29** · Steer the orbit by measuring one half of a maximally entangled state.

**M30** · Compare the reliability law with the mandatory-answer normal limit.

**Application.** Use the alternating vector of each permutation Gram matrix to bound the whole filter. Compare the product with direct label matching. [Check the argument](../science/fixed-frame-wiring.md).

[Return to the result](../README.md)

## Certifying uncalibrated Bell wiring

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.3 and 7.1–7.2. Use the alternating vector of each permutation Gram matrix to bound the whole filter. Compare the product with direct label matching. Then follow the [joint argument](../science/fixed-frame-wiring.md).

## When a tiny error allowance still saves dimension

At the same total number of cells, compare one long column with two columns of half its height. Which one lowers the Gram eigenvalue further?

[Starting result](../science/result.md) · [Solution](../science/rare-columns.md) · [Finite example](../verification/check_rare_columns.py)
