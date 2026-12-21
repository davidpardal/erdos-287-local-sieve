# Erdős 287 — 2026-12-21

Sources: https://erdosproblemaday.com/problem/287 and teorth/erdosproblems at 7525dcb9f1d9f40a42aee188498dee783cf15984. Bloom's site blocked direct access. Discarded 848 and 488 because public repositories report formal resolutions (MacchaCat/erdos848 and Alicienn/erdos-488-lean).

For k ≥ 2 and distinct integers 1 < n₁ < … < nₖ with reciprocal sum 1, must some successive difference be at least 3?

Galuisss/erdos-287-lean and Usernames686/erdos-287-asymptotic-preprint report enormous effective upper thresholds. jjtripodo-lgtm/erdos287-certificate-extension gives lower certificates. No overlap apparent. A direct consecutive forbidden pair using a prime and twice a prime would require unproved prime-pattern estimates.

Initial goal, now achieved. Improve the two-prime modular sieve of Ecam70/erdos-287-notes (submission y4m3gx) to growing moments. Distinct poles prevent direct iteration of affine cancellation.

Candidate: affine samples ax+b indexed by slope and intercept. Stack incidence rows for each pole and each transformed pole. CRT bounds cross-block Gram energy. A small boundary decomposition of the incidence graph localizes a rank surplus. Pigeonholing bounded integer coefficients isolates one pole. The analysis below quantifies the loss and uses centered moments.

## Current state

A proof of the local theorem is in proof.md. Direct iteration of a two-pole dilation changes the other poles and produces more terms. A single sparse linear combination avoids that problem. All slopes up to A first gave a ball growth cost with logarithm O(rA). Using divisors of a common product of small primes reduces this to O(r log r log log r). Counting images avoids the large coefficient loss of a determinant argument.

The reviewing GPT-6 agent checked the final smooth-slope version including the case of repeated primes and left no mathematical objections. This is internal AI review only. The finite census in results.txt has 123 of 4181 width-18 patterns passing all five tests. This is a sanity check, not a basis for extrapolation.

**Blocker for a complete answer.** Even estimates exponentially small in a sublinear function of s leave exponentially many possible patterns. For genuine integer starts the prime omission argument in section 4 is stronger but has the same limitation. The finite lower and upper results cited above are not used in the proof. A possible next step is to impose simultaneous constraints from prime multiples in successive dyadic bands for a common start, and seek deterministic forced adjacent omissions. The present moment method loses uniformity well before the order needed to exclude every pattern.

## Sources consulted

- [Catalogue](https://erdosproblemaday.com/board) and [database](https://github.com/teorth/erdosproblems/blob/7525dcb9f1d9f40a42aee188498dee783cf15984/data/problems.yaml).
- [Local sieve submission](https://erdosproblemaday.com/submission/y4m3gx) and [source](https://github.com/Ecam70/erdos-287-notes/blob/8f914c38f9da3bef7ef2e5e3d830cc94f76865b7/NOTE.md).
- [Upper bound project](https://github.com/Galuisss/erdos-287-lean), [Chen's preprints](https://github.com/Usernames686/erdos-287-asymptotic-preprint), [lower certificates](https://github.com/jjtripodo-lgtm/erdos287-certificate-extension). These are reports by their authors, not independently audited here.

## Submission

On 2026-12-21 Erdős Problem a Day acknowledged receipt **NQJHWQ** for problem 287 as a partial result. The submission includes the whole argument and check.py inline, with explicit AI disclosure.

[The public review](https://erdosproblemaday.com/submission/nqjhwq) assigns **PARTIAL**. The site's AI reviewer reproduced the checks and examined the reduction, energy argument and moment comparison, leaving some details of Sections 1, 2 and 4 for further verification. The original paper and code in this repository correspond to the submission. The review does not certify the full proof.

## Publication

The submitter created [the public repository](https://github.com/davidpardal/erdos-287-local-sieve) after GitHub denied repository creation to the integration. The repository retains the initial GitHub commit and the local research history. No repeat submission is needed.

## Supplement after the public review

The [supplement](supplement.md) works through the steps left unchecked in the published assessment. A second GPT-6 reader independently examined the argument. We made the upper limit on the number of prescribed omissions explicit and clarified that localization uses the full matrix, including the small rows temporarily dropped for the rank estimate. These details do not change the theorem. No new submission was made.

For the isolation and energy steps it suffices to take $h=\lceil20\log(2r)\rceil$ and $s\ge A^{512r}$. The rank loss is then at most $2700s/2^{20}$ and the energy at least $s^{3/4}$. The size hypothesis does not bound the largest possible denominator of a counterexample.

The finite checks in [supplement_checks.py](supplement_checks.py) cover three rank examples with repeated and distinct fields, conditional product structure, and the injection for fixed starts. The output in [supplement_results.txt](supplement_results.txt) records lower bounds on the ranks, not their exact values. The proof does not depend on these computations.

The next mathematical question remains whether one can force adjacent omissions for every admissible common start. The present local estimate allows individual exceptional patterns.
