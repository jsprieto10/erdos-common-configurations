# A common configuration question of Erdős

Juan Sebastian Prieto · Research note, 22 December 2026

AI-generated manuscript and experiments; no claim of human verification. This note gives a deduction from **two stated propositions of a recent, unrefereed preprint**. The dependence matters: it is not an independent proof of those propositions. A separate strengthening below uses additional, explicitly identified inputs.

## 1. The question

For a finite planar set $P$, let $D(P)$ count its distinct positive Euclidean distances and let $f_2(n)$ be the minimum of $D(P)$ over $n$-point sets. Call the sets attaining this minimum *minimizers*. On [printed p. 33 (scan p. 2)](https://users.renyi.hu/~p_erdos/1988-32.pdf#page=2) of *Some Old and New Problems in Combinatorial Geometry* (1988), Erdős defines $h(n)$ as the largest integer such that every two minimizers contain similar subsets of that size, then asks:

> Is it true that $h(n)\to\infty$ as $n\to\infty$?

This is a separate question from the preceding conjecture $`h(n)\lt n`$, the subject of [Erdős problem 91](https://www.erdosproblems.com/91). We make **no claim** about that strict upper bound. The definition of $h$ places no restriction on collinearity. The next sentence speaks of triangles, so we address a noncollinear version separately in §5.

**Theorem (using Price [P], Propositions 8.1 and 18.1).** For each fixed $`0\lt \epsilon\lt 1`$ and all sufficiently large $n$,

$$h(n)\ge \exp((\log n)^{1-\epsilon}).$$

In fact, given $2\le r\le (\log n)^{1-\epsilon}$ sets $P_i$ of $n$ points each with $D(P_i)\le n/\sqrt{\log(2n)}$, there is **one** finite $T\subset\mathbb Z$ of at least the displayed size and there are $`b_i,v_i\in\mathbb C`$, $v_i\ne 0$, with $`b_i+v_iT\subseteq P_i`$ for every $i$. Here we identify the plane with $\mathbb C$ and $`vT=\{vt:t\in T\}`$. These are direct similarities, with no reflection needed.

## 2. The coefficient in the distance bound

Write $L=\log(2n)$ and $W=\log L$, with natural logarithms. One needs the literal upper bound $n/\sqrt L$, not just a big-O estimate. Take a disc of radius $R=\sqrt{n/\pi}+1$ centred at zero. The closed unit squares centred at the integer lattice points in the disc cover the disc of radius $R-1$ (round both coordinates). There are therefore at least $n$ such points. Choose any $n$. Every squared distance is a positive sum of two integer squares at most $4R^2$. By Landau's theorem [L], the count of representable positive integers up to $x$ is asymptotic to $K x/\sqrt{\log x}$, where

```math
K=\frac{\pi}{4}\prod_{p\equiv1\pmod4}(1-p^{-2})^{1/2}\lt \frac{\pi}{4}
```

(the factor for $p=5$ already gives strictness). As $4R^2=(4/\pi+o(1))n$ and $\log(4R^2)\sim L$, this proves

```math
f_2(n)\le (4K/\pi+o(1))n/\sqrt L\lt n/\sqrt L
```

for all sufficiently large $n$. In particular **every** minimizer qualifies.

## 3. Synchronizing progressions outside the sets

**Finite lemma.** Let $V_i$ be finite nonempty subsets of $\mathbb C$ and $`K_i=|V_i-V_i|/|V_i|`$. Suppose $`I_i=\{t v_i:0\le t\lt M,\ t\in\mathbb Z\}\subseteq 2V_i-2V_i`$ with $v_i\ne0$ and $M$ a positive integer. Here $kV$ is a $k$-fold sumset. There are offsets $b_i$ and a common set $`T\subseteq\{0,\ldots,M-1\}`$ such that

```math
b_i+v_iT\subseteq V_i\quad(1\le i\le r),\qquad |T|\ge M\prod_{i=1}^r K_i^{-5}.
```

**Proof.** By Plünnecke–Ruzsa, $`|V_i-I_i|\le |3V_i-2V_i|\le K_i^5|V_i|`$. For clarity, if $|A+B|\le K|A|$, choose nonempty $X\subseteq A$ minimizing $c=|X+B|/|X|$. For any nonempty finite $Z$, add translates $X+z$ successively. If $Y+z$ is the already covered part of $X+z$, then $Y+B+z$ is already covered on the sumset side. That side gains at most $|X+B|-|Y+B|\le c(|X|-|Y|)$. Summing and iterating gives $|X+jB|\le K^j|X|$. Fix a representation $s-t$ for every difference in $jB-kB$. The pairs $(s+x,t+x)$ for $x\in X$ recover the difference and then $x$. Thus $|jB-kB||X|\le |X+jB||X+kB|$. Use $A=-V_i$, $B=V_i$, $j=3$, $k=2$.

Map the $`M\prod_i|V_i|`$ tuples $`(t,a_1,\ldots,a_r)`$ with $`0\le t\lt M`$ integral and $`a_i\in V_i`$ to

```math
(a_1-tv_1,\ldots,a_r-tv_r)\in\prod_i(V_i-I_i).
```

Some fibre has at least the asserted size. For its fixed offsets $(b_i)$, a given $t$ determines every $a_i$ uniquely. Its indices therefore give the required $T$. This is why we need progressions only in the iterated differences, not inside the sets. ∎

## 4. From few distances to a common pattern

Normalize each $P_i$ by a direct similarity sending two distinct points to $0,1$. This preserves $D$; undo these similarities at the end. Here are the two external geometric inputs, stated with the parameters used:

1. [P, Proposition 8.1, p. 33] gives, for each normalized set with $D(P_i)\le n/\sqrt L$, a conjugation-stable number field $\mathbb Q(P_i)$ of degree at most $100W^2$ for large $n$.
2. [P, Proposition 18.1, pp. 71–72] gives for such a set in such a field, for each fixed $`0\lt \theta\lt 1/4`$, a subset $V_i$ of size $(1-o(1))n$ with $`|V_i-V_i|\le n\exp(L^\theta)`$.

We only use $|V_i|\ge n/2$ for all large $n$, uniformly over the eligible sets (otherwise take a counterexample sequence). The rest is additive. Take $\theta=\epsilon/24$. Then $K_i\le 2\exp(L^\theta)$. Apply Sanders [S, Theorem 1.1] to $A=V_i$, $S=-V_i$ in the discrete additive group of $\mathbb C$. The hypothesis $|A+S|\le K_i\min(|A|,|S|)$ holds with equality. We get a proper symmetric coset progression $`B_i\subseteq 2V_i-2V_i`$ of rank $d_i=O(L^{6\theta})$ with

```math
\log |B_i|\ge \log |V_i-V_i|-O(L^{6\theta}\log L)\ge L/2
```

for large $n$. The last step uses $`|V_i-V_i|\ge |V_i|`$ and $`6\theta\lt 1`$. The finite subgroup is trivial by torsion-freeness. In the proper parametrization by integer intervals $`[-N_j,N_j]`$ the size is $`\prod_j(2N_j+1)`$. The rank is positive, and some side has $\log(2N_j+1)\gg L^{1-6\theta}$. Its generator is nonzero by properness. Even if one uses a translated parametrization, one may use the entire side and absorb its initial point into the offset in the finite lemma: the range of offsets is then a translate of $V_i$ minus that side, of the same cardinality.

Since $1-6\theta=1-\epsilon/4>1-\epsilon/2$, we can use a common length $M=\lfloor\exp(L^{1-\epsilon/2})\rfloor$ on each side, taking the indices from zero in the centred convention. The finite lemma now yields

$$\log |T|\ge L^{1-\epsilon/2}-O(1)-5r(L^\theta+\log 2)\ge (\log n)^{1-\epsilon}.$$

Indeed $`1-\epsilon+\theta\lt 1-\epsilon/2`$. The thresholds depend only on $\epsilon$, not on the chosen family. Undoing the normalizations proves the theorem; §2 and $r=2$ answer the stated limit question using [P]. ∎

## 5. A distinct strengthening: noncollinear patterns

An alternative collinear bound already follows quickly from [G, Theorem 4.10(1)] with $C=1$. It puts at least $c_1 n$ points of each set, after direct similarity, in the integers of a field of degree $d$ from a fixed finite list, with every conjugate bounded by $M_0 n^{1/d}$. Write $d_0$ for the largest degree in that list. Subtracting any integer in $[0,n^{1/d_0}]$ from this core stays inside the same type of box with constant $M_0+1$, with only $O(n)$ possibilities by counting integral-basis coordinates. The map of §3 with unit steps gives at least $`c_2^r n^{1/d_0}`$ common indices, for an absolute $`0\lt c_2\lt 1`$. Thus the basic limit follows readily from that stronger structural input too. The point of §4 is to use only the earlier, weaker small-difference estimate and degree bound in [P].

**Additional dependence for noncollinearity.** Assume the structure theorem [G, Theorem 6.1] as in [A, Hypothesis 3.12], and use [A, Theorem 6.8]. These further results are not used in §§2–4. Under this input, for any **fixed** $r\ge2$, the minimizers share a noncollinear pattern of size $\gg_r n$.

Indeed the triangular-disc upper bound [A, Corollary 6.9(b), upper bound only, p. 40, and (1.2)] gives $f_2(n)\le (0.70450+o(1))n/\sqrt{\log n}$, so $c=0.8$ qualifies for Theorem 6.8 since $`0.8\lt 0.97303`$ and $L/\log n\to1$. Its proof on p. 39 with the exceptional fraction $1/2$ gives, after direct similarities, sets $U_i$ of at least $n/2$ points in $\mathbb Z[\exp(2\pi i/3)]$ within radius $C\sqrt n$ of the origin. Each $`U_i-U_1`$ has $O(n)$ elements by packing disjoint open discs of radius $1/2$. Mapping $`(u_i)\in\prod_i U_i`$ to $`(u_i-u_1)_{i=2}^r`$ gives a fibre of size $\gg_r n$. Its first coordinates give a common pattern by translation. A line holds only $O(\sqrt n)$ of these lattice points by unit separation. Thus the pattern is noncollinear for large $n$. This proves order of magnitude, not $h(n)\sim n$.

## Sources

* [L] B. C. Berndt and P. Moree, [*Sums of two squares and the tau-function: Ramanujan's trail*](https://arxiv.org/pdf/2409.03428v3#page=2), pp. 1–2, (1.1), equivalent product and (1.2).
* [S] T. Sanders, [*On the Bogolyubov–Ruzsa lemma*](https://arxiv.org/pdf/1011.0107v2), Theorem 1.1. For the additive conventions and the elementary growth argument compare [P, §5.1, (5.2)–(5.3)].
* [P] L. Price, [*A proof of the planar Erdős distinct distances conjecture*](https://hexagonmath.org/pdf/2612.03581v1), v1. The manuscript attributes its work to AI. Only Propositions 8.1 and 18.1 are used in the main theorem; the final distinct-distances lower bound alone would not suffice.
* [G] D. Goel, [*Planar sets with few distinct distances have number-field structure, rich lines and sharp line covers*](https://doi.org/10.5281/zenodo.25452177), v4, [source](https://github.com/david44hello/paper_few-distinct-distances-rich-lines/tree/v4). Builds on [P].
* [A] A. Amit, [*Arithmetic rigidity of planar sets with few distinct distances*](https://hexagonmath.org/pdf/2612.04304v3), v3. See also §§7.2 and 8 on the need to verify the recent inputs.
