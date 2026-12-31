# Reproduction

## [Acceptance, error and the cost of a trustworthy permutation](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## Rare columns

[Proof](../science/rare-columns.md) · [Script](check_rare_columns.py)

Enumerates partitions and computes hooks directly. The finite identities fix the content sign and probability normalization, without extrapolating the tail.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_rare_columns.py
```

Expected output follows.

```text
Plancherel normalization and content sign passed through n=13
```
