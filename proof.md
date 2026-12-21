---
title: "A many-prime sieve for gap patterns in Erdős problem 287"
author: "David Pardal (submitter) · AI-assisted research note"
date: "21 December 2026"
geometry: margin=1in
fontsize: 11pt
---

## Statement and scope

Problem [287](https://erdosproblemaday.com/problem/287) asks whether
$1<n_1<\cdots<n_k$, $k\ge2$, integers with $\sum_i 1/n_i=1$ must have
$n_{i+1}-n_i\ge3$ for some $i$. We give a **partial result**.
Our estimate concerns local tests alone, even when their roots do not
come from a common integer in the allowed range.

For an integer $s\ge2$ choose $S$ uniformly among subsets of
$\{0,\ldots,s\}$ containing both endpoints and missing no two consecutive
sites. Write
$$
 F(X)=\prod_{d\in S}(X+d),\qquad H=F-F',\qquad
 \mathcal P=\{p\text{ prime}:2s<p\le3s\}.
$$

**Theorem.** For some absolute $c>0$ and all sufficiently large $s$,
$$
 \Pr(\text{$H$ has a root modulo every $p\in\mathcal P$})
 \le \exp\left(-c\,\frac{(\log s)^2}{\log\log s\,\log\log\log s}\right).
$$

Indeed any counterexample of width $s=n_k-n_1$ gives such an $S$
by subtracting $n_1$, since $F'/F$ is the reciprocal sum and
$H(n_1)=0$. This implication goes only one way. The estimate leaves
room for individual exceptions.

The model, polynomial, two-prime affine cancellation, three-site
conditioning and an $O((\log s)/s)$ bound are due to
[Ecam70, Note on exceptional gap patterns](https://github.com/Ecam70/erdos-287-notes/blob/8f914c38f9da3bef7ef2e5e3d830cc94f76865b7/NOTE.md).
Our contribution is a simultaneous cancellation argument with a
growing number of poles, followed by a high moment comparison.
We use natural logarithms and absolute implied constants.

## 1. Isolation by affine substitutions

Take $r\ge1$ distinct pairs $(p_i,t_i)$ with $p_i\in\mathcal P$,
$0\le t_i<p_i$. Primes may repeat. Set
$$
 U=r\log(2r)\log\log(4r),\qquad h=\lceil C\log(2r)\rceil
$$
for a sufficiently large absolute constant $C$. Let $\mathcal A$ consist
of all products of $h$ distinct primes among the first $8h$ primes.
Write $d=\binom{8h}{h}\ge8^h$ and let $A$ be the product of all
$8h$ primes. Thus every slope divides $A$, and $\log A=O(h\log h)$
by the prime number theorem. Throughout this section
$s\ge\exp(C_1 U)$ with $C_1$ sufficiently large after $C$.

Index columns by $(a,b)$ with $a\in\mathcal A$, $1\le b\le\lfloor s/2\rfloor$.
Block $i$ has one row per $u\in\mathbb F_{p_i}$. Its column has a
single 1 in row
$$
 u_i(a,b)=(t_i-b)/a\pmod {p_i}
$$
and zeros elsewhere. Stack the blocks to form $M$. We will find
integers $c_{ab}$ with at most $\exp(O(U))$ nonzero entries, each of
absolute value at most $\exp(O(U))$, such that $Mc$ vanishes outside
block 1 and is nonzero there.

### Rank

Let $P=\sum_i p_i$. We claim $\operatorname{rank}_{\mathbb R} M\ge P-s/4$.
Every row has degree at most $d$. In one block $(p,t)$, let
$L=\lfloor s/4\rfloor$ and let $g$ be the unnormalized additive
convolution of the indicator of $[1,L]$ with itself, divided by $L$,
on $\mathbb F_p$. It is bounded above by the indicator of
$[1,\lfloor s/2\rfloor]$. Its mean is $L/p\ge1/15$, and with Fourier
coefficients normalized by $1/p$, $\sum_\xi|\widehat g(\xi)|=1$ by
Parseval. For $\xi\ne0$, the normalized $L^2$ norm over $u$ of
$\sum_{a\in\mathcal A} e^{2\pi i \xi(t-au)/p}$ is $\sqrt d$ by orthogonality.
Thus
$$
 \left\|\sum_{a\in\mathcal A} g(t-au)-dL/p\right\|_2\le\sqrt d.
$$
Since the sum minorizes the degree, at most $900p/d$ rows have
degree below $d/30$. Drop those rows and normalize the rest to unit
Euclidean length.

Within each block these rows are orthogonal. Between distinct blocks
$i,j$, the sum of squares of the unnormalized row inner products
counts ordered pairs of columns sharing both labels. For fixed slopes
$a,a'$ this requires
$$
 a'b-ab'\equiv(a'-a)t_\ell\pmod {p_\ell}\quad(\ell=i,j).
$$
If the primes coincide the poles differ, forcing $a=a'$ and then
$b=b'$. Otherwise the Chinese remainder theorem fixes the integer on
the left uniquely if attainable, since its range has length at most
$As<p_i p_j$. On this line the number of pairs is at most
$1+s\gcd(a,a')/\max(a,a')$, by the step sizes of integral solutions.
Since $d^2\le sd$, the sum over slopes is $O(sd\,2^h)$ in either case: for $a'\le a$,
$\sum_{a'\le a}\gcd(a,a')\le a\tau(a)$ by summing common divisors,
and $\tau(a)=2^h$ for $a\in\mathcal A$, where $\tau$ counts divisors.

The normalized row Gram matrix $G$ therefore satisfies
$$
 \|G-I\|_F^2=O(r^2s\,2^h/d).
$$
Each zero eigenvalue costs one in this sum. Including the
$O(rs/d)$ discarded rows proves the rank claim by taking $C$ large.

### Localization

Join columns sharing any row. Every ball of radius $n\ge1$, even
in an induced subgraph, contains at most
$$
 A(4nAD+1)^{2r},\qquad D=A^2
$$
vertices. Indeed on a step the change in $b/a$ is
$((a-a')t_i+k p_i)/(aa')$ for some $|k|\le2A$, by the same
congruence. Multiplying by $D$ gives integer coefficients bounded by
$2AD$ on $t_i,p_i$. Sum along a path and count coefficient vectors,
then slopes.

In any remaining graph take a center and grow balls. At some radius
$n<A^5$ the next layer has size at most $1/(4A)$ times the ball size.
Otherwise $(1+1/(4A))^{A^5}$ violates the displayed bound at $A^5$,
since the logarithm of that bound is $O(r\log A)$ and $C$ is large.
Keep the ball, delete its next layer and continue on the remainder,
removing both from further consideration. No two kept balls share
a row. Each has size $\exp(O(r\log A))=\exp(O(U))$ or less, and at most
$s/8$ columns were deleted in total.

### Integer coefficients

The retained matrix with $N$ columns has rank $R\ge P-3s/8$.
Write $m=P-p_1$, so $R-m>s$. Put $B=d^{4r}$.
On vectors in $\{0,\ldots,B-1\}^N$ the blocks other than the first
give at most $(dB)^m$ images. Any full image has at most $B^{N-R}$
preimages, by fixing the nonpivot coordinates. Since
$B^{R-m}>d^m$ (use $m\le3rs$), two vectors agree in the other
blocks but disagree in the first. Subtract and restrict to a kept
ball giving a nonzero row in block 1. This preserves all other
cancellations by disjointness of rows. Extend by zeros.
This proves the assertion about $c$, in particular
$\sum |c_{ab}|\le\exp(O(U))$.

## 2. Fourier decay

For nonzero $\alpha_i\in\mathbb F_{p_i}$ let
$$
 f(y)=\sum_i \frac{[\alpha_i/(y-t_i)]_{p_i}}{p_i}\pmod 1
$$
where brackets give least nonnegative residues. Omit sites meeting
a pole. Write $\|\cdot\|$ for distance to the nearest integer. We claim
$$
 E=\sum_{1\le y<s}^{*}\|f(y)\|^2\ge s\exp(-O(U)).
$$
Use $1\le x\le T=\lfloor s/(3A)\rfloor$, so every $ax+b$ is interior.
Let $W$ be the support size of $c$. Discard at most $rW$ values of $x$
where a supported term hits a pole. Then
$$
 \sum_{a,b} a c_{ab} f(ax+b)=\frac{[Q(x)]_{p_1}}{p_1}\pmod1,
 \qquad Q(X)=\alpha_1\sum_{u:(Mc)_{1,u}\ne0}
             \frac{(Mc)_{1,u}}{X-u}.
$$
Indeed multiplication by $a$ cancels the slope in each field.
The nonzero integer row sums have magnitude below $p_1$ by the
size hypothesis. Thus $Q$ has a genuine simple pole and each field
value has at most $W$ preimages by clearing denominators.
For $\eta=T/(16Wp_1)$ at most $W(2\eta p_1+1)$ more inputs have
distance at most $\eta$ from an integer. At least $T/2$ inputs
remain by increasing $C_1$. The triangle inequality in the circle
and then in Euclidean space, using injectivity of each affine list,
give
$$
 \eta\sqrt{T/2}\le\left(\sum_{a,b}a|c_{ab}|\right)\sqrt E.
$$
This proves the claim.

We now allow up to $l$ distinct pairs, with
$$
 l\le c_0\frac{\log s}{\log\log s\,\log\log\log s}
$$
for a sufficiently small absolute $c_0$ and sufficiently large $s$.
Condition on any compatible prescriptions of omission of at most
$l$ sites. For any nonempty list of $r\le l$ active pairs as above
whose poles in the interval are prescribed omitted, we have
$$
 \left|\mathbb E\exp\left(2\pi i\sum_{y\in S} f(y)\right)\right|
 \le e^{-\sqrt s}
$$
under this conditioning. Indeed the preceding bounds apply with
$E\ge s^{3/4}$, by decreasing $c_0$. Remove centers within distance
two of an endpoint or a prescribed omission, losing $O(l+1)$ energy.
One residue class modulo four retains at least a quarter of what
remains. Condition further on all bits outside the three-site blocks
around these centers. Fixed bits separate the blocks, so their laws
are independent and uniform over compatible fillings. Both 111 and
101 are possible (1 means membership), each with probability at
least $1/8$. Expanding the squared modulus of the block character
average and retaining just the loss from this pair bounds it by
$$
 1-4(1/8)^2\sin^2(\pi f(y))\le1-\|f(y)\|^2/4
$$
for center $y$. Multiplying, taking square roots and averaging proves
the estimate.

## 3. Moment comparison

Let $J=|\mathcal P|\sim s/\log s$ by the prime number theorem.
Write $K=|S|$, and $X_p$ for the number of distinct roots of $H$
modulo $p$. At every root of $F$, $F'$ is nonzero since $p>s$.
Thus $-t$ is a root of $H$ exactly when $t\notin S$ and
$\sum_{y\in S}(y-t)^{-1}=1$ in the field. Define
$$
 Z_{p,t}=\mathbf1_{\{-t\text{ is a root}\}}-\mathbf1_{\{t\notin S\}}/p,
 \qquad Y=\sum_{p,t} Z_{p,t}=\sum_p(X_p-1+K/p),
$$
using representatives $0\le t<p$ and primes in $\mathcal P$.
On the event in the theorem $Y\ge J/6$, since $K\ge s/2$.

Take the largest even integer $l$ allowed above. In any monomial
of $Y^l$ with $j$ distinct pairs, require all corresponding poles
in the interval to be omitted, since otherwise the product is zero.
If possible, condition on these omissions. By Fourier inversion on
the product of the $j$ additive groups, the joint probability of any
specified values of the $j$ reciprocal sums differs from the uniform
probability by at most $e^{-\sqrt s}$. Indeed each nontrivial
character uses a nonempty sublist of active pairs and the inversion
formula averages the Fourier coefficients with unit phases.

Consequently the conditional expectation of the monomial differs by
at most $(3s)^l e^{-\sqrt s}$ from the corresponding product moment
of independent centered Bernoulli variables of parameters $1/p$,
one per distinct pair, reusing the variable for repetitions. This
uses only that the monomial is bounded by one and the product group
has size at most $(3s)^l$. A singleton gives zero in this independent
model. Otherwise $j\le l/2$ and the absolute moment is at most
$s^{-j}$ by independence and the second moment bound $1/p$ for
each bounded centered variable. Removing the conditioning can only
reduce these upper bounds on absolute contributions.

There are at most $l^l(3sJ)^j$ ordered terms with $j$ different pairs.
Thus
$$
 \mathbb E Y^l\le l^l\sum_{j=1}^{l/2}(3J)^j+
 (3sJ)^l(3s)^l e^{-\sqrt s}.
$$
Markov's inequality at $J/6$ gives an upper bound
$\exp(-\tfrac12 l\log J+O(l\log l))+e^{-\sqrt s/2}$,
which proves the theorem. The same proof works if a fixed fraction
strictly below $1/6$ of the primes are allowed to have no root,
with the constant depending on that fraction.

## 4. Why this does not settle the integer question

For actual integer starts a stronger counting estimate is elementary.
A start $m>s$ gives a sum below one (at equality of the crude bound,
the denominators are distinct). For each $2\le m\le s$, primes in
$((m+s)/2,m+s]$ lie above $m$ and must be omitted as denominators:
each is the only multiple of itself in the interval, impossible after
clearing denominators and reducing modulo that prime. Uniformly there
are $\gg s/\log s$ such primes. If none forces an endpoint omission,
filling any subset of these omitted sites preserves admissibility and
gives distinct patterns even across different original patterns for
this fixed start, since clearing the sites recovers the original.
A union bound over starts therefore gives $\exp(-\Omega(s/\log s))$.
This argument imposes a common integer start, unavailable in the
local theorem.

Neither bound makes the number of exceptions smaller than one:
the pattern space grows exponentially in $s$ (one can freely omit
any subset of the even interior sites). Our localization cost limits
the moment order, and even a single exceptional integer representation
would refute the original conjecture. No conclusion of that strength
is claimed.
