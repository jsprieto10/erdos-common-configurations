# How the fields determine the largest common pattern

Juan Sebastian Prieto · AI-generated companion note for review · 22 December 2026

This extension is independent of the deduction in [the main note](PROOF.md). Its starting inputs are the arithmetic core and height bounds in Dave Goel, [*Planar sets with few distinct distances have number-field structure, rich lines and sharp line covers*, v4](https://doi.org/10.5281/zenodo.25452177) ([G], [source](https://github.com/david44hello/paper_few-distinct-distances-rich-lines/blob/v4/paper/few_distinct_distances_rich_lines_v4.tex)), Theorems 4.10(1) and 5.2. These are recent preprint results building on Price, not independently established here. We adapt the sieve in the **proof** of [G, Theorem 5.6]; that theorem's conclusion about two coordinate projections does not give the rational-flat bound below.

## 1. Statement

Fix $C\ge1$ and an integer $r\ge2$. Write $D(P)$ for the number of distinct positive Euclidean distances in $P$. Let $P_i\subset\mathbb C$ have $n$ points each and $D(P_i)\le Cn/\sqrt{\log(2n)}$. Let $H$ be the largest size of a pattern admitting a similar copy in every $P_i$. Define the ratio fields inside the same copy of $\mathbb C$ by

```math
K_i=\mathbb Q\left(\frac{x-y}{z-w}:x,y,z,w\in P_i,\ z\ne w\right),\quad E=\bigcap_i K_i,\quad e=[E:\mathbb Q],\quad d_* = \max_i [K_i:\mathbb Q].
```

**Theorem (using [G]).** For all sufficiently large $n$ these fields are number fields stable under complex conjugation and

```math
H\asymp_{C,r} n^{e/d_*}.
```

The lower bound uses direct similarities; the upper bound allows reflections. There is a noncollinear common pattern if and only if $E$ is nonreal, and then such a pattern attains the same order of magnitude. For example, distinct imaginary quadratic fields give order $\sqrt n$ and only collinear common patterns, while equal fields give order $n$. This classification does not assume sharp rigidity of exact minimizers.

## 2. Input and lower bound

Set $L=\log(2n)$. For a single $P=P_i$ use [G, Theorems 4.10(1), 5.2 and §5.1] in the following form. After a direct similarity, including the fixed homothety of §5.1, $P\subset K$ for a nonreal conjugation-stable field from a fixed finite list. Write $d=[K:\mathbb Q]$, $B=n^{1/d}$. There is a core $U\subset P\cap\mathcal O_K$ of size at least $c n$ with $|\sigma x|\le MB$ at every embedding for $x\in U$. For every $z\in P$ let $q_z$ be the **least** positive integer with $`q_z z\in\mathcal O_K`$. Then

```math
q_z z\in\mathcal O_K,\qquad R_z:=\max(1,\max_\sigma |\sigma z|/B),\qquad q_z R_z\ll\sqrt L.
```

Indeed $q_z$ divides the integer $Q(z)$ of [G, Definition 5.1]: the order of the finite quotient annihilates it, so $Q(z)z$ is integral, and all clearing integers form the ideal $q_z\mathbb Z$. Also $R_z\ll H(z)$ by (7) there. Compare the clearing and spanning arguments in [G, proof of Theorem 6.1, Steps 1 and 4]. Our $H$ without an argument denotes pattern size, not that height. Constants are uniform over the finite list.

In any fixed rational basis of $K$, the core coordinates lie in $D^{-1}\mathbb Z$ for a fixed integer $D$ by change from an integral basis, and are $O(B)$ by the invertible embedding matrix. A rational affine subspace of dimension $s$ projects injectively to some $s$ coordinates by a nonzero minor. Thus it contains $O(B^s)$ core points. The core therefore spans $K$ affinely over $\mathbb Q$ for large $n$. Dividing its differences by one fixed nonzero difference still spans $K$, so $K$ is exactly the ratio field. These fields are unchanged by direct similarities and are conjugated, hence unchanged here, by reflections.

Choose one rational basis of $E$, and extend it to a basis of each $K_i$. We can use a common denominator $D$ and uniform constants because there are only finitely many field choices. Set $`B_i=n^{1/[K_i:\mathbb Q]}`$, $`N=\lfloor n^{1/d_*}\rfloor`$. In the $D$-multiplied integer coordinates of each core, freeze all but the first $e$ coordinates and partition the latter into axis-parallel boxes of $N$ consecutive integers per side. There are

```math
O(B_i^{[K_i:\mathbb Q]-e}(B_i/N)^e)=O(n/N^e)
```

choices including the frozen coordinates. One piece has $\gg N^e$ points. Subtract the frozen part and the lower corner; these operations are just translations after scaling by $D$. This gives sets $A_i$ of size $\gg N^e$ in the same coefficient box $`\{0,\ldots,N-1\}^e`$ in $E$. The map $`(a_i)\mapsto(a_i-a_1)_{i>1}`$ takes $O_r(N^{e(r-1)})$ values. One fibre yields $\gg_{C,r}N^e$ points agreeing up to translations. If $E$ is nonreal, its basis spans the plane over $\mathbb R$. Any real line then restricts one of the integer coordinates to at most one value given the others. Thus at most $N^{e-1}$ box points are collinear.

Conversely normalize two distinct points of a common pattern to $0,1$. Every remaining coordinate belongs to every $K_i$ (conjugating as necessary), hence to $E$. This proves the obstruction when $E$ is real. In a set of degree $`d_*`$ all points of that copy lie in a rational affine flat $a+bE$ with $b\ne0$. It remains to bound **all** points of $P$ on such flats, not just the core.

## 3. Counting rational flats without a logarithmic loss

**Lemma.** Under the hypotheses and normalization of §2, every affine $s$-flat over $\mathbb Q$ in $K$, $1\le s\le d$, contains $O_C(B^s)$ points of $P$, uniformly in its position and direction. This suffices for the upper bound by using $s=e$.

For bounded $`q_z R_z`$ this follows as for the core, taking a union over boundedly many denominators. We claim that, for $n,X$ sufficiently large, the contribution from $`X\le q_z R_z\lt 2X`$ is at most $B^s/X^2$. This is summable over dyadic $X$. Suppose otherwise along a sequence $n,X\to\infty$ with fixed field and $s$; necessarily $X\ll\sqrt L$. Keep the most frequent denominator $`q_0\lt 2X`$. There are $\gg B^s/X^3$ pins left. Their points $q_0z$ have integral-basis coefficients $O(BX^2)$. Project the flat injectively onto $s$ of these coordinates and freeze $s-1$ of them. Some rational line thus contains a set $Z$ of pins with

```math
|Z|\gg B/X^{2s+1},\qquad q_0z=a+t_z w,\qquad t_z\in\mathbb Z,
```

where $a$ is one of the scaled points, and $w\in\mathcal O_K$ is the primitive integral direction of this line. Indeed dividing the coefficient vector of a nonzero difference by its gcd gives such a direction by Bézout. The integers $t_z$ are distinct, $|t_z|\ll BX^2$, and their span is at least $|Z|-1$. Consequently $`\|w\|_\infty\ll X^{2s+3}`$ in integral coordinates, so $`0\lt |N_{K/\mathbb Q} w|\le X^{O_C(1)}`$ for large $X$.

### 3.1. A common choice of side

Let $F=K\cap\mathbb R$, so $K/F$ is quadratic, with involution complex conjugation. Fix small constants $\delta,\eta>0$ as specified below. For each prime ideal $\mathfrak p$ of $F$ split in $K$ with

```math
X^\delta\lt q=N\mathfrak p\le n^\eta,\qquad \mathfrak p\nmid q_0,
```

choose **one** of its two primes in $K$, the same one for every pin. Write $I_{\mathfrak p}$ for the indicator that two independent uniform pins $z,z'\in Z$ have equal residue at this chosen prime. They are integral there. We prove the analogue of [G, (17)]:

```math
\mathbb E\exp\left(2\sum_{\mathfrak p} I_{\mathfrak p}/q\right)=1+o(1).\qquad\text{(1)}
```

Primes with residue degree over $\mathbb Q$ at least two contribute $o(1)$ uniformly, by convergence of the sum of their reciprocal norms and the growing cutoff. For $q=p$ a rational prime dividing $N_{K/\mathbb Q}w$, their total contribution is $O_C(X^{-\delta}\log X)=o(1)$. For the others, equality of residues implies $`p\mid t_z-t_{z'}`$. There are at most $d$ primes above any $p$.

For $Y\ge X^\delta$ let $S_Y$ sum $`\mathbf 1_{p\mid t_z-t_{z'}}/p`$ over rational primes $`Y\lt p\le\min(Y^2,n^\eta)`$. Fix $k>(2s+3)/\delta$ an integer and require $`\eta k\lt 1/d`$. For $j\le k$ distinct primes of product $m$, we have $m\le B$. With $z$ fixed there are $O(BX^2/m)$ possible integers $t_{z'}$ congruent to $t_z$ modulo $m$. Dividing by $|Z|$ bounds the joint probability by $O(X^{2s+3}/m)$. Expanding the moment of order $k$, a term with $j$ distinct primes thus gains $Y^{-j}$ from the probability aside from the factor $O(X^{2s+3})$, and $Y^{-(k-j)}$ from repeated reciprocal weights. The remaining reciprocal sums are bounded by Mertens' theorem. Hence

```math
\mathbb E S_Y^k\ll_k X^{2s+3}Y^{-k},\qquad \mathbb E S_Y\ll_k Y^{-\alpha},\qquad \alpha=1-(2s+3)/(k\delta)>0.
```

As $S_Y=O(1)$, telescope the exponential with coefficient $2d$ over successive blocks $Y_j=X^{\delta 2^j}$. The expected increment is at most $`\exp(O_d(j+1))\mathbb E S_{Y_j}`$. The sum is $o(1)$, proving (1). This replaces the projection-specific Step 1 of [G, §5.5].

### 3.2. The sieve and the contradiction

We give the remaining argument to specify exactly what is reused from [G, proof of Theorem 5.6, Steps 2–4]. Take $\kappa=1/4$. First choose a small relative error $\epsilon$ and slab width $r_0$ depending on the core constants, then $\delta$ small, then $k$ as above and the sieve truncation parameter $M_0$ below, then $`0\lt \eta\lt \min(1/(dk),1/(4d(4M_0+6)))`$. For a pin $z$ retain the integral points $x$ avoiding its chosen residues at all tested primes. Write $\Omega=\prod_{\mathfrak p}(1-1/q)$. By Mertens' theorem for $K$, each split prime contributing two primes of equal norm,

$$\Omega\gg\sqrt{\log X/L}.$$

We use the elementary sieve estimate of [G, Step 2, pp. 22–23, adapting Price §26.3]: in any fixed full-dimensional parallelepiped in integral coordinates dilated by $B$ and translated, the count surviving one or two pins is within relative error $\epsilon$ of volume times the product of the local surviving fractions. One additional residue class modulo an ideal of norm $X^{O(1)}$ away from the tests is allowed, dividing this estimate by that norm. Here the tests are exactly exclusions of at most two classes per split pair as there. To recall the justification, group norms by $`2^{-j-1}\eta\log n\lt \log q\le 2^{-j}\eta\log n`$. Local excluded densities sum to $O_K(1)$ per block. Bonferroni truncation at even orders $2(M_0+j)$ and the next odd orders bounds the product above by the product of the even sums and below by that product minus the sum of one next-term error times the other even sums. The errors in the independent means are summably small by the factorial bound $O_K(1)^l/l!$ at order $l$, and each block survival density is bounded below. Choose $M_0$ large. Each monomial involves product of norms at most $n^{\eta(4M_0+6)}\le B^{1/4}$ for small $\eta$. Tiling by coefficient cubes of this integral product side, times the extra ideal norm if present, gives exact local proportions on full cubes by the Chinese remainder theorem. Boundary cubes cost relative $O(B^{-3/4}X^{O(1)})$ per monomial by counting them as full cubes. The sum of unsigned local means and the inverse surviving density grow at most as powers of $L$ by Mertens, so these errors vanish.

In a coefficient cube of side $\asymp B$ containing $U$, let $f(x)$ be the fraction of pins at which $x$ survives. Its mean is at least $(1-\epsilon-o(1))\Omega$. Two-pin local density is at most $(1-1/q)^2$ except when their residues agree, when the ratio to this bound is at most $\exp(2/q)$. Thus by (1) the mean square is at most $(1+\epsilon+o(1))\Omega^2$. The mean of $(f-\Omega)^2$ is at most $(3\epsilon+o(1))\Omega^2$. Cauchy–Schwarz and positive core density give $\sum_{x\in U} f(x)\ge |U|\Omega/2$ for small enough $\epsilon$.

For every pin discard survivors violating $|\sigma(x-z)|\asymp\max(B,|\sigma z|)$ at some embedding. The upper bound is automatic; if $|\sigma z|>2MB$ so is the lower bound. Otherwise the exception $`|\sigma(x-z)|\lt r_0 B`$ is contained in a translated slab inside the cube, coverable by a parallelepiped of volume $`O_K(r_0 n)`$ using a nonzero real component of $\sigma$. By the same sieve the loss is at most $|U|\Omega/8$ for small $r_0$ (in particular $x=z$ is excluded).

Let $\mathcal D$ consist of both primes above split pairs with $q\le X^\delta$ or $\mathfrak p\mid q_0$. Discard also survivors with

```math
\sum_{\mathfrak P\in\mathcal D}\max(0,v_{\mathfrak P}(x-z))\log N\mathfrak P>\kappa\log X.
```

Truncating each order at $\lceil\kappa\log X/\log N\mathfrak P\rceil$ preserves at least the threshold for discarded points. Each positive order condition up to this cutoff is impossible or one extra residue class of norm $X^{O_C(1)}$. The total truncated weight is therefore

$$\ll n\Omega\sum_{\mathfrak P\in\mathcal D}\frac{\log N\mathfrak P}{N\mathfrak P-1}\ll n\Omega(\delta\log X+1+X^{-\delta}\log X).$$

Here use the rational Chebyshev bound with bounded degrees and the norm of $q_0$ for its large prime factors. Thus this costs at most $|U|\Omega/8$ for small fixed $\delta$ and large $X$. Some pin retains at least $|U|\Omega/4$ core points.

At this pin, a given length fixes $(x-z)\overline{(x-z)}$ in $F$, hence all valuations at nonsplit primes and the total at each split pair. At tested pairs the chosen valuation is zero. The split pairs with $q>n^\eta$ have only $O_\eta(1)$ possible allocations in total, since $q_0(x-z)$ is integral of absolute norm at most $n^{O_C(1)}$ and those primes do not divide $q_0$. For two distinct remaining points of the same length and allocation put $u=(y-z)/(x-z)$. Every $|\sigma u|$ is bounded and the denominator ideal of $u$ has norm at most $X^\kappa$: only primes in $\mathcal D$ can contribute, and negative orders of $x-z$ there are fixed by $z$ since $x,y$ are integral. The denominator of $1-u$ is identical. Its nonzero absolute norm is at least $X^{-\kappa}$ and all conjugates are bounded, so each $|\sigma(1-u)^{-1}|\ll X^\kappa$. Its numerator ideal has norm $a\ll X^\kappa$, with $a/(1-u)$ integral. Hence $z=x+(y-x)/(1-u)$ gives $az$ integral and $R_z\ll X^\kappa$.

Since $q_z$ is the least scalar denominator, $q_z\mid a$. Thus $`q_z R_z\ll X^{2\kappa}=o(X)`$, a contradiction. Thus every length has bounded multiplicity on the retained points and $D(P)\gg n\sqrt{\log X/L}$, contrary to the hypothesis as $X\to\infty$. This proves the lemma and the theorem. ∎
