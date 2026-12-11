---
title: "Intersecting Independent Sets in Disjoint Unions of Claws"
author: "thriller1982"
lang: en-US
geometry: margin=27mm
fontsize: 11pt
abstract: |
  We give proofs of Conjecture 1 and Problem 1 in Section 4 of Feghali, Hurlbert, and Kamat (2020). For a union of $m$ three-vertex paths the Erdős–Ko–Rado bound holds for $1\le r\le m$, by applying Nagy's matching-orbit theorem to leaf traces. For a union of $m$ claws, which may have unequal numbers of leaves, the bound holds for $2r\le m$ by the weighted Chvátal inequality. In both ranges, for $r\ge2$ every maximum family is a full maximum star at a leaf. We also obtain the bound for $r\le\lfloor(m+3)/2\rfloor$ when $m\ge2$ and each claw has at least two leaves. The last case uses an explicit comparison for a triangle of leaf pairs.
---

[ORCID 0009-0005-9968-512X](https://orcid.org/0009-0005-9968-512X)

# Statements

Write $\mathcal I_r(G)$ for the independent $r$-sets of $G$. A family is intersecting if any two of its members, allowing the same member twice, meet. The full star at $x$ is $\mathcal I_r(G;x)=\{A\in\mathcal I_r(G):x\in A\}$. A graph is $r$-EKR if the largest intersecting subfamily has the size of the largest full star. A claw is $K_{1,d}$ with $d$ leaves. The path $P_3=K_{1,2}$ has three vertices and two edges.

**Theorem 1 (FHK Conjecture 1).** For $m\ge1$ and $1\le r\le m$, the graph $mP_3$ is $r$-EKR. If $r\ge2$, its maximum intersecting families are precisely the full stars at leaves.

**Theorem 2 (FHK Problem 1 and unequal claws).** Let $G$ be a disjoint union of $m$ claws, each with at least two leaves, and let $1\le r$ and $2r\le m$. Then $G$ is $r$-EKR. If $r\ge2$, the maximum intersecting families are precisely the full stars at leaves whose stars have maximum size. In particular this covers $m$ equal $k$-claws with $k\ge3$.

**Theorem 3 (extended rank range).** Let $m\ge2$ and let $G$ be a disjoint union of $m$ claws, each with at least two leaves. For $1\le r\le\lfloor(m+3)/2\rfloor$, the graph $G$ is $r$-EKR with a maximum star at a leaf.

FHK [1, Theorem 1] proved the bound for $mP_3$ when $2r\le m$. Their Section 4 asks for Theorem 1 and for the equal-claw case of Theorem 2 with $k\ge3$. The bounds in those two theorems use Nagy's matching-orbit theorem [2] and the weighted Chvátal inequality of Chang, Liu, and Liu [3], respectively. We give the leaf-centered equality arguments and the proof at the extended ranks below.

# Leaf compression and completion counts

**Lemma 4.** Let $\mathcal F\subseteq\mathcal I_r(G)$ be intersecting. There is a compressed family $\mathcal F'$ of the same size whose traces on the set $L$ of leaves form an intersecting family. For $Q\subseteq L$ put $b(Q)=|\{i:Q\text{ meets claw }i\}|$. The number of independent $r$-sets with trace exactly $Q$ is
$$
w(Q)=\binom{m-b(Q)}{r-|Q|}.
$$
A binomial coefficient with an out-of-range lower index is zero.

**Proof.** In claw $i$, replace its center $b_i$ by a fixed leaf $a_i$ whenever the resulting set was absent before the compression. This preserves independence and cardinality. Two moved sets meet at $a_i$. If a moved image $A'$ misses an unmoved $B$, the original $A$ meets $B$ only at $b_i$. Then $B$ contains $b_i$, and its replacement $B'$ was in the old family. The old sets $A,B'$ are disjoint, a contradiction.

Repeat until stable. Each nontrivial operation decreases the total number of center occurrences. If two sets have disjoint leaf traces, replace all their common centers in the first set by the designated leaves. Stability keeps the resulting set in the family, and each new leaf is absent from the second set, since that set contains the adjacent center. This gives a disjoint pair, and the same argument with a set paired to itself excludes the empty trace. To complete $Q$, choose $r-|Q|$ centers from the $m-b(Q)$ unoccupied claws. This proves the formula. $\square$

With $\mathcal T$ the trace family of $\mathcal F'$, we have $|\mathcal F|\le \sum_{Q\in\mathcal T}w(Q)$. For every leaf $x$, the exact full-star size is $S_x=\sum_{Q\ni x}w(Q)$.

**Lemma 5 (reversing a compression).** If $2\le r\le m+1$ and one compression has a full leaf star as its output, its input is that same full star.

**Proof.** If the star center $x$ is distinct from the target $a_i$, every input set already contains $x$. Equality of sizes gives the full star. If $x=a_i$, take a second leaf $c_i$ in that claw. Every independent $r$-set containing both leaves was in the input, since a moved set originally contained $b_i$ and could not contain $c_i$. An input set $B$ containing $b_i$ would omit both leaves. In $r-2$ other claws select one vertex per claw outside $B$. Each has such a vertex because it contains an edge and $B$ is independent. Together with the two leaves these vertices give an input member disjoint from $B$. Thus no input set contains $b_i$ and the compression makes no moves. $\square$

# Three-vertex paths

Pair the two leaves of each $P_3$ into an auxiliary matching of $m$ edges on $L$. For $s=|Q|\ge1$, let $d$ be the number of complete pairs in $Q$. Then $Q$ lies in the orbit with exactly $d$ matching edges and $s-2d$ single endpoints. Its weight is $\binom{m-s+d}{r-s}$. Nagy's theorem [2, Theorem 4 in arXiv v1] gives the matching-orbit EKR bound because $d,s-2d\ge0$ and $1\le 2d+(s-2d)=s\le r\le m$. The orbit star has the same size at every endpoint. Fix one leaf $x$, apply the bound in every orbit to $\mathcal T$, multiply by the corresponding completion weights, and add. The result is $|\mathcal F|\le S_x$, where, by the rank-generating polynomial,
$$
S_x=[X^{r-1}](1+X)(1+3X+X^2)^{m-1}.
$$

If the sum is tight, every positive-weight orbit is tight. The one-leaf orbit has weight $\binom{m-1}{r-1}>0$, including at $r=m$, when the weight is 1. Its trace family contains a singleton $\{y\}$, so every trace contains $y$. Thus $\mathcal F'$ is the full star at $y$. For $r\ge2$, Lemma 5 recovers the original full star. For $r=1$, every vertex gives a maximum star. This proves Theorem 1.

# Weighted leaf traces

Fix a maximal intersecting extension $\mathcal U$ of $\mathcal T$ on the whole cube $2^L$. By [3, Proposition 5.3], also [4, Theorem 2], there are $\lambda_x\ge0$ with $\sum_{x\in L}\lambda_x=1$ such that every downset $D\subseteq 2^L$ satisfies
$$
|\mathcal T\cap D|\le |\mathcal U\cap D|
   \le \sum_{x\in L}\lambda_x|\{Q\in D:x\in Q\}|.
\qquad (1)
$$
The coefficients work for all $D$ once $\mathcal U$ is fixed. For a nonnegative weight decreasing under inclusion, take $D_t=\{Q:w(Q)>t\}$ and integrate (1) over $t\ge0$. This gives $\sum_{Q\in\mathcal T}w(Q)\le\sum_x\lambda_x S_x$.

For Theorem 2, put $s=|Q|$, $M=m-b(Q)$ and $h=r-s$. At positive weight with $h>0$, adding a leaf in an occupied claw has ratio $h/(M-h+1)$ and adding the first leaf of another claw has ratio $h/M$. Both are strictly below 1 because $M\ge m-s\ge2h$. When $h=0$ the larger trace has weight zero. These facts give a decreasing weight on the whole cube for equal or unequal claws. Integrating (1) proves the bound.

Every singleton has the same weight $w_1=\binom{m-1}{r-1}>0$, strictly above every weight for at least two leaves. The superlevels between these two weights contain just the empty trace and the singleton traces. Every leaf star contributes one member there. If $\mathcal T$ contained no singleton, the integral of (1) with $\mathcal T$ on the left would have a positive deficit on that interval. Thus equality forces an actual singleton trace, hence a full maximum leaf star after compression. Lemma 5 proves the assertion for the original family at $r\ge2$. All vertices give maximum stars at $r=1$.

# Extended ranks

For $2r\le m+2$ the preceding weight is decreasing on nonempty traces. In an occupied claw the condition for a ratio at most 1 is $M\ge2h-1$, which follows from $M-(2h-1)\ge m-2r+s+1\ge0$ for $s\ge1$. The first-leaf ratio is at most 1 because $r\le m$ and $M\ge h$. Give the empty trace a large enough weight and integrate (1).

It remains to consider $2r=m+3$. Put $q=r-2$ so that $m=2q+1$ and $q\ge1$. Same-claw pairs have weight $W=\binom{2q}{q}$, while singletons have weight $w_1=\binom{2q}{q+1}$. Write $\Delta=W-w_1=W/(q+1)$. Pairs from different claws have weight $W/2\le w_1$. Larger traces have weight at most $\binom{2q}{q-1}=w_1$, since they leave at most $2q$ candidate centers and need at most $q-1$ of them. For $s\ge2$ the ratio for adding a leaf in an occupied claw is at most 1 since $m-2r+s+1=s-2\ge0$. The only possible increase is from a singleton to a same-claw pair. Raise all singleton weights to $W$, put the empty weight at least $W$, and leave all other weights unchanged. The resulting weight decreases under inclusion.

If $\mathcal T$ contains a singleton, $\mathcal F'$ lies in a genuine leaf star and the bound follows. Otherwise the modified weight does not change the weight of $\mathcal T$. On $w_1<t<W$ the nonempty superlevel traces are the singletons and the same-claw pairs. Let $u$ count the latter in $\mathcal T$. Write $d_i$ for the number of leaves of claw $i$, $S_i$ for a true star size at one of its leaves, and $i(x)$ for the claw containing $x$. The modified star at $x$ has total weight $S_{i(x)}+\Delta$ and has $d_{i(x)}$ members at each of these levels. Use (1) outside that interval and integrate the exact left-hand count $u$ on it. We get
$$
|\mathcal F|
\le \sum_{x\in L}\lambda_x
   \bigl[S_{i(x)}-(d_{i(x)}-1)\Delta\bigr]+u\Delta .
\qquad (2)
$$

To compare true stars, put $P_i(X)=(1+X)^{d_i}+X$. For distinct claws $i,j$ with $d_j\ge d_i$, subtract their star polynomials to get
$$
S_j-S_i=[X^{r-2}]
\bigl((1+X)^{d_j-1}-(1+X)^{d_i-1}\bigr)
\prod_{h\ne i,j}P_h(X).
$$
The polynomial in parentheses has nonnegative coefficients and linear coefficient $d_j-d_i$. Taking one vertex in each of $q-1$ other claws gives
$$
S_j-S_i\ge (d_j-d_i)\binom{2q-1}{q-1}3^{q-1}
         \ge(d_j-d_i)\Delta .
$$
Here $\binom{2q-1}{q-1}=W/2$. Consequently, choosing $j$ with $d_j=d_{\max}$ bounds (2) by $S_j$ whenever $u\le d_{\max}-1$.

The $u$ pairs, when present, belong to a single claw because the trace family is intersecting. A pairwise-intersecting family of pairs has a common endpoint or consists of the three edges of a triangle. Thus only $d_{\max}=3,\ u=3$ remains. In that case every trace meets every pair of a specific three-leaf claw, so it contains at least two of those leaves. On that claw the generating polynomial of these possibilities is $3X^2+X^3$. For a star centered at one of the three leaves it is $X(1+X)^2$. The difference is $X-X^2$. If $I_j$ counts the independent $j$-sets on the other $2q$ claws, the rank-$r$ difference is $I_{q+1}-I_q$. Each $q$-set leaves at least $q$ unused claws, with at least three possible vertices in each. There is at least one such $q$-set. Counting one-point extensions gives
$$
(q+1)I_{q+1}\ge3qI_q>(q+1)I_q.
$$
This bounds the triangle family strictly below a genuine leaf star and completes Theorem 3. The condition $m\ge2$ matters: for $m=1$, the three leaf pairs of $K_{1,3}$ give an intersecting family of size 3 at rank 2, while a maximum star has size 2.

# Appendix: circular proof of the matching-orbit bound

We give a circular proof of the matching bound used in Theorem 1, which is Nagy's theorem. In a circle of at least $2k$ positions, an intersecting family of length-$k$ arcs has at most $k$ arcs. With one of its starts fixed at 0, the other starts must be in $\{-(k-1),\ldots,k-1\}$. The starts $j$ and $j-k$ give disjoint arcs for each $1\le j<k$, so at most one start of each pair occurs.

On $2m$ positions fix $1\le s\le m$ and $0\le d\le s/2$. For odd $s$, pair each even position $a$ with $a+s-2d$ cyclically. The step is odd and its reverse distance is at least $s$. In a length-$s$ arc the first $2d$ positions contain exactly $d$ even positions, so every start yields the required profile of $d$ complete pairs. At most $s$ of the $2m$ arcs can occur in an intersecting family.

For even $s$ and $d\ge1$, use the odd step $s-2d+1$ and even starts only. The first $2d-1$ positions contain exactly $d$ even positions. If $s$ is even and $d=0$, take step $s+1$ when $m>s$ and the antipodal matching when $m=s$. In both cases each allowed arc has no full pair. In all even cases, the arcs are intervals of length $s/2$ on the cycle of $m$ consecutive two-position blocks. At most $s/2$ of the $m$ arcs can occur in an intersecting family.

Average over uniformly chosen bijections preserving the pairs between this auxiliary circle and the physical matching. Each allowed arc is uniform in the orbit, so in both cases the orbit fraction is at most $s/(2m)$. A fixed endpoint star has exactly this fraction by transitivity and double counting.

# Acknowledgment

OpenAI Codex assisted with drafting, proof review, bounded diagnostics, translation, and layout. The proofs above are mathematical and do not depend on the diagnostic scripts.

# References

1. C. Feghali, G. Hurlbert, V. Kamat, *An Erdős–Ko–Rado theorem for unions of length 2 paths*, Discrete Mathematics 343 (2020), 112121. [DOI](https://doi.org/10.1016/j.disc.2020.112121).
2. D. T. Nagy, *An Erdős–Ko–Rado type theorem for subgraphs of perfect matchings*, Discrete Mathematics 348 (2025), 114560. [DOI](https://doi.org/10.1016/j.disc.2025.114560). Theorem 4 refers to [arXiv:2407.17455v1](https://arxiv.org/abs/2407.17455v1).
3. F. Chang, H. Liu, M. Liu, *A proof of Chvátal’s conjecture via a sharp correlation inequality*, [arXiv:2609.19123v1](https://arxiv.org/abs/2609.19123v1), 2026.
4. D. Ellis, Y. Filmus, E. Friedgut, *Chvátal’s conjecture: a proof from The Book*, [arXiv:2609.28404v3](https://arxiv.org/abs/2609.28404v3), 2026.
