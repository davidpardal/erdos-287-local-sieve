# A many-prime sieve for gap patterns in Erdős problem 287

[Read the paper (PDF)](proof.pdf) · [Source](proof.md) · [Supplement (PDF)](supplement.pdf) · [Research log](RESEARCH.md)

**Partial result.** For a uniformly random width-$s$ pattern of gaps 1 and 2, the probability of passing every polynomial root test at primes between $2s$ and $3s$ decays faster than every power of $1/s$. Each prime can have a different witness. The proof gives the quantitative bound

$$
\exp\left(-c\frac{(\log s)^2}{\log\log s\,\log\log\log s}\right)
$$

for all sufficiently large $s$. This strengthens the local estimate in [Ecam70's note](https://github.com/Ecam70/erdos-287-notes/blob/8f914c38f9da3bef7ef2e5e3d830cc94f76865b7/NOTE.md). The argument uses affine substitutions to isolate a pole in a Fourier character, then compares growing moments with an independent model. It does **not** settle [the original problem](https://erdosproblemaday.com/problem/287). Section 4 explains the distinction from simpler counting bounds for actual integer solutions.

## Published review

[Erdős Problem a Day, submission NQJHWQ](https://erdosproblemaday.com/submission/nqjhwq) published the submission under David Pardal's name on 21 December 2026 and assigned the verdict **PARTIAL**. The site's AI reviewer reproduced the numerical checks and checked the reduction, energy argument and moment comparison. It did not independently verify every step, in particular the rank estimate, localization, coefficient construction, conditional independence and the comparison with genuine integer starts.

The [supplement](supplement.md) gives the calculations behind these steps, including an explicit sufficient size condition for the Fourier estimate. It was added after the site's review. The original paper and the submitted Python script are unchanged.

## Reproduction

Run in Bash with Python 3.9 or later and assertions enabled.

```bash
set -eo pipefail
python3 -I check.py | diff -u results.txt -
python3 -I supplement_checks.py | diff -u supplement_results.txt -
```

The first script enumerates all patterns up to width 18, compares the root test with direct polynomial evaluation up to width 10 and constructs three small examples of affine cancellation by alternating cycles. These examples illustrate the mechanism using small unrestricted slopes. They do not verify the asymptotic estimates. The proof is independent of computation.

The second script checks three finite consequences of the arguments in the supplement.

- At width 1300 it uses the 120 products of two distinct primes among the first 16 primes. It certifies lower bounds on the real ranks of three incidence matrices by finding independent columns modulo two. It stops upon reaching the target rank. These are small examples with $h=2$, outside the sufficient size conditions in the proof.
- For widths 6 through 14 it enumerates all compatible prescriptions of up to two interior omissions and all four center classes. For each nonempty family of blocks it checks that the allowed fillings form a Cartesian product given the exterior.
- For the same widths it tests the injection for integer starts on all patterns avoiding the forced sites, even those whose reciprocal sum differs from one.

Rebuild both PDFs with Pandoc and a LaTeX installation.

```bash
pandoc proof.md -o proof.pdf
pandoc supplement.md -o supplement.pdf
```

## Disclosure

David Pardal requested the investigation and is the submitter. OpenAI Codex (GPT-6) developed and wrote the argument and ran the experiments. A separate GPT-6 agent reviewed the argument adversarially and contributed improvements, including the choice of slopes. Another GPT-6 agent examined the proof and supplement after publication. This AI-generated research draft remains open to further scrutiny. No human verification, formal verification or priority claim is implied.
