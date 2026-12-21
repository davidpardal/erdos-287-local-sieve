---
title: "Checking the many-prime sieve for Erdős 287"
subtitle: "Details of the rank, localization and conditioning arguments"
author: "Supplement to submission NQJHWQ"
date: "21 December 2026"
geometry: margin=1in
fontsize: 11pt
---

## What this supplement checks

The [published assessment](https://erdosproblemaday.com/submission/nqjhwq)
identifies steps that its reviewer did not independently verify. Here
we work through those steps in the notation of the
[original note](https://github.com/davidpardal/erdos-287-local-sieve/blob/main/proof.pdf).
The estimate bounds the probability that a uniformly chosen admissible
pattern passes every local test. It permits exceptional patterns. The original integer question remains
unresolved by this argument.

For the isolation and energy estimates we can take
$$
 h=\lceil20\log(2r)\rceil,\qquad s\ge A^{512r},
$$
where $A$ is the product of the first $8h$ primes and $\log$ denotes
the natural logarithm. This is a sufficient size hypothesis for these
steps. Nothing here gives an upper bound on the width of a counterexample.
As in the note, $\mathcal A$ consists of the products of exactly $h$
distinct primes from this list, and $d=|\mathcal A|$. We use
$$
 8^h\le d=\prod_{j=0}^{h-1}\frac{8h-j}{h-j}
 \le A,\qquad A\ge 2^{8h}\ge \max(16,2r).
$$
The upper bound on $d$ follows because the products are distinct
integers in $[1,A]$. All slopes are invertible in all the fields below.

## 1. Loss of rank, including constants

For each of $r$ distinct pairs $(p_i,t_i)$ with $2s<p_i\le3s$ prime,
$0\le t_i<p_i$, a column $(a,b)$ of $M$ has a single 1 in block $i$
at $u=(t_i-b)/a$ in the field of order $p_i$. Here $a\in\mathcal A$
and $1\le b\le\lfloor s/2\rfloor$. Write $P=\sum_i p_i$.

**Small rows.** Fix one block $(p,t)$. With $I$ the indicator of
$[1,L]$, $L=\lfloor s/4\rfloor$, put
$g(x)=\sum_z I(z)I(x-z)/L$ over the field. Its support is contained
in $[2,2L]$ and $0\le g\le1$. With the transform
$\widehat I(\xi)=p^{-1}\sum_x I(x)e^{-2\pi i x\xi/p}$,
$$
 \widehat g(\xi)=\frac pL\widehat I(\xi)^2,\qquad
 \sum_\xi|\widehat g(\xi)|=\frac pL\sum_\xi|\widehat I(\xi)|^2=1.
$$
The constant term is $L/p\ge1/15$, using $s\ge20$.
For each nonzero $\xi$, the $d$ frequencies $-a\xi$ are distinct.
By orthogonality their character sum has normalized $L^2$ norm
$\sqrt d$. The triangle inequality in the Fourier expansion gives
$$
 \frac1p\sum_u\left|\sum_a g(t-au)-dL/p\right|^2\le d.
$$
For each slope the unique residue $t-au$ contributes to the row
degree precisely when it belongs to $[1,\lfloor s/2\rfloor]$. Hence
any degree below $d/30$ forces a deviation of at least $d/30$.
There are at most $900p/d$ such rows. Over all blocks we drop at
most $2700rs/d$ rows.

**Pairs of blocks.** For two blocks $i\ne j$, let $n_{uv}$ count
columns with labels $u,v$ in those blocks. Then $\sum_{u,v}n_{uv}^2$
counts ordered pairs of columns sharing both labels, including pairs
of a column with itself. For any slopes $a,a'$ such a pair satisfies
$$
 a'b-ab'\equiv(a'-a)t_\ell\pmod{p_\ell}
 \quad(\ell=i,j).
$$
Repeated primes force $a=a'$ and then $b=b'$, since the two poles
are distinct. For different primes, the left side ranges over an
interval of length at most $As<p_i p_j$, so it has at most one possible
integer value. Given one solution, all others differ from it by
$(ka/g,ka'/g)$, where $k$ is an integer and $g=\gcd(a,a')$.
Thus the count for the two blocks is at most
$$
 d^2+2s\sum_{a\in\mathcal A}\frac1a
             \sum_{1\le a'\le a}\gcd(a,a')
 \le d^2+2sd\,2^h\le 3sd\,2^h.
$$
Indeed, the inner sum is at most
$\sum_{e\mid a} e\lfloor a/e\rfloor=a\,2^h$ because $a$ is
squarefree with $h$ prime factors. This estimate also covers the
repeated-prime count $d\lfloor s/2\rfloor$.

**Rank.** Normalize each surviving row by the square root of its
degree. For each ordered pair of blocks the squared inner products
sum to at most $(30/d)^2\sum_{u,v}n_{uv}^2$. Within each block
the Gram matrix is the identity. If $G$ is the resulting row Gram
matrix, its nullity is bounded by $\|G-I\|_F^2$, since each zero
eigenvalue contributes one. The Gram matrix has the same rank as
the matrix of surviving rows over the reals. Consequently
$$
 \begin{aligned}
 P-\operatorname{rank} M
 &\le \frac{2700s}{d}\bigl(r+r(r-1)2^h\bigr)\\
 &\le 2700s r^2 4^{-h}
 \le \frac{2700}{2^{20}}s<s/4.
 \end{aligned}
$$
In the last line we used $\log 4>1$ and $r\ge1$.

## 2. Obtaining a short integer combination

Return to the original matrix $M$, including the rows dropped only for
the rank estimate. Connect columns sharing any of its rows.
One step changes $b/a$ by
$((a-a')t_i+kp_i)/(aa')$ for some $i$ and $|k|\le 2A$.
Indeed $|a'b-ab'|\le As$ and $|a'-a|t_i\le Ap_i$.
Multiply by $D=A^2$, a multiple of every $aa'$. In a walk of length
at most $n$, the total scaled change is a linear combination of the
$2r$ integers $t_i,p_i$ with integer coefficients of magnitude at most
$2nAD$. From the starting vertex this determines the final ratio,
and the slope then determines the intercept. Collisions between the
coefficient vectors only reduce the count. In any induced subgraph,
every ball of radius $n\le A^5$ therefore has at most
$$
 A(4nAD+1)^{2r}\le A^{1+18r}\le A^{19r}
$$
vertices, since $4A^8+1\le A^9$.

If every layer up to distance $A^5$ were larger than $1/(4A)$
times the preceding ball, the final size would exceed
$(1+1/(4A))^{A^5}\ge \exp(A^4/8)> A^{19r}$.
Here $\log(1+x)\ge x/2$ for $0\le x\le1$ and
$19r\log A\le19A^2<A^4/8$. Keep a ball with a small next layer,
delete that layer, and remove both from the graph before continuing.
No vertex kept later can share a row with that ball, as it would
have been in the deleted layer. Summing the deletion bound over all
balls gives at most $d\lfloor s/2\rfloor/(4A)\le s/8$ deleted
columns. The rank drops by at most one per deleted column.

Let $N$ be the number of retained columns and $R$ their rank.
Forget the first block, leaving $m=P-p_1$ rows. We have
$R-m\ge p_1-3s/8>s$. Take $B=d^{4r}$.
Every entry in the image of $\{0,\ldots,B-1\}^N$ is an integer
between $0$ and $d(B-1)$ inclusive. There are at most $(dB)^m$
images on the last $m$ rows. Each full image has at most $B^{N-R}$
preimages since fixing the coordinates outside any $R$ linearly
independent columns determines the others. If each truncated image
determined the first block as well, we would have
$$
 B^N\le (dB)^m B^{N-R},\qquad\text{hence}\qquad
 4r(R-m)\le m.
$$
This contradicts $4r(R-m)>4rs>m$. Take a difference of two inputs
with equal truncated images and distinct full images. Choose a first-block
row on which the difference survives. All retained columns meeting
that row lie in a single kept ball. Restriction to this ball preserves
that row and all required zeros, since every row meets at most one kept
ball. The resulting integer coefficients $c$ obey
$$
 W=|\operatorname{supp}c|\le A^{19r},\qquad
 \sum|c_{ab}|\le A^{23r},\qquad
 \sum a|c_{ab}|\le A^{24r}.
$$

## 3. Uniformity and conditional independence

For the energy argument in the original note these bounds imply that
every nonzero first-block row sum is still nonzero modulo $p_1$.
With $T=\lfloor s/(3A)\rfloor$ and $\eta=T/(16Wp_1)$, we have
$T\ge s/(4A)$ and $(r+1)W\le A^{19r+1}\le s/(32A)\le T/8$.
Also $\eta\ge 1/(192AW)\ge A^{-22r}$ since $192\le A^{3r-1}$.
The exclusions cost at most $(r+1)W+T/8$ inputs. The circle and
Euclidean triangle inequalities of Section 2 of the note give
$$
 E\ge\frac{\eta^2 T}{2(\sum a|c_{ab}|)^2}
 \ge \frac{s}{8A} A^{-92r}
 \ge s A^{-94r}\ge s^{3/4}.
$$
This uses only $s\ge A^{512r}$ and $A\ge16$.
To see that the hypothesis works uniformly, the prime number theorem
gives $\log A=O(h\log h)$. Thus $512r\log A$ is at most a constant
times $r\log(2r)\log\log(4r)$. For
$r\le l\le c_0\log s/(\log\log s\log\log\log s)$, with $0<c_0\le1$
and $s$ sufficiently large, $\log(2r)\le2\log\log s$ and
$\log\log(4r)\le2\log\log\log s$. Taking $c_0$ small enough works
for every nonempty active sublist at once.

Now prescribe a compatible set of at most $l$ omitted sites, including
every active pole in $[0,s]$, and condition on those omissions. Deleting centers within two sites of these omissions or
the endpoints costs at most $5(l+2)/4$ energy since each summand is
at most $1/4$. For large $s$ the retained energy is at least $E/2$.
Choose one class modulo four with at least $E/8$ and take all
three-site blocks about those centers. Condition on the bits outside
these blocks, considering only exterior assignments of positive
probability. Every condition forbidding an adjacent pair of zeros
is now either already satisfied outside the blocks, internal to one
block, or a constraint on one block with its exterior neighbor fixed.
Each prescribed site is exterior. Thus the set of completions is
exactly the Cartesian product of the individual lists of admissible
fillings. Uniformity on the full finite sample space makes this
conditional law the product of the uniform laws on those lists.

In each list the fillings 111 and 101 both occur, regardless of the
neighboring fixed bits. For unit complex numbers $z_j$ with probabilities
$q_j$ the identity
$$
 \left|\sum_j q_j z_j\right|^2
 =1-\sum_{i<j}q_i q_j|z_i-z_j|^2
$$
applied to the block character gives a loss of at least
$4(1/8)^2\sin^2(\pi f(y))\ge\|f(y)\|^2/4$ at center $y$.
After taking square roots, multiplying over blocks and averaging
over exteriors, the absolute value is at most
$\exp(-E/64)\le\exp(-\sqrt s)$ for sufficiently large $s$.

## 4. Integer starts

Let $\mathcal S_s$ be the pattern space, and $\mathcal T_m$ the
patterns with reciprocal sum one at start $m$. If $m>s$ then
$\sum_{y\in S}1/(m+y)<|S|/m\le1$ because the endpoints are distinct.
For $2\le m\le s$ put $x=m+s$ and let $D_m$ consist of $p-m$
for all primes $x/2<p\le x$. Since $x/2\ge m$, these are positive
sites at most $s$. If one such prime $p$ were a denominator, it
would be the only denominator divisible by $p$. Multiplying by the
product of the denominators and reducing modulo $p$ would leave
exactly one nonzero term on the left and zero on the right.
Thus $S\cap D_m=\varnothing$ for all $S\in\mathcal T_m$.

For fixed $m$ the map
$$
 \mathcal T_m\times\{B:B\subseteq D_m\}\longrightarrow\mathcal S_s,
 \qquad (S,B)\longmapsto S\cup B
$$
is injective: one recovers $B$ by intersecting with $D_m$ and $S$
by taking the difference. Adding sites cannot make two adjacent
sites missing. If $s\in D_m$ the domain is empty and the bound still
holds. The prime number theorem gives
$\pi(x)-\pi(x/2)\sim x/(2\log x)$, hence $|D_m|\ge s/(8\log s)$
uniformly for sufficiently large $s$ and $s+2\le x\le 2s$.
The union over starts therefore has proportion at most
$s\,2^{-s/(8\log s)}$. This count uses the same $m$ throughout
each injection. It does not apply to local roots chosen separately
in each field.
