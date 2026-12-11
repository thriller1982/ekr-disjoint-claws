# Proof review and literature scope

The review covers the two precise questions in FHK (2020), Section 4, and the extension stated in Theorem 3 of this preprint.

| Statement | Assessment | Main checks |
|---|---|---|
| Theorem 1, $mP_3$ and $1\le r\le m$ | Pass | Actual leaf compression; constant completion weight on each matching orbit; Nagy's bound at $s=m$; singleton trace and reverse compression at $r=m$. |
| Theorem 2, $2r\le m$, including unequal claws | Pass | Both one-leaf extension ratios; one star mixture for all superlevels; positive singleton-only interval; equality and reverse compression. |
| Theorem 3, $r\le\lfloor(m+3)/2\rfloor$ and $m\ge2$ | Pass | Antitonicity on nonempty traces through $2r\le m+2$; modified singleton weights at $2r=m+3$; exact top-interval subtraction; unequal star comparison; strict triangle comparison. |

FHK's $P_3$ has three vertices and two edges. Their Theorem 1 gives $2r\le m$, and their Conjecture 1 asks for $r\le m$. Their Problem 1 is for equal $k$-claws with $k\ge3$ and $2r\le m$. Lemma 1 establishes the leaf compression for $mP_3$. [FHK, published version](https://glennhurlbert.github.io/Papers/EKRTUL2Ppub.pdf#page=5)

Nagy's Theorem 4 in arXiv v1 covers every matching orbit used here, including the boundary where the trace size equals the number of matching edges. Fuentes and Kamat's earlier orbit results cover several partial regimes and allow non-star equality at the mixed-orbit boundary. Global equality in the present graph comes from the positive singleton orbit and reversing the actual leaf shifts. The appendix gives a circular proof of Nagy's bound. The numeral 4 refers to the verified preprint numbering. [Nagy v1](https://arxiv.org/html/2407.17455v1#S2) · [Nagy, journal record](https://www.sciencedirect.com/science/article/pii/S0012365X25001682) · [Fuentes–Kamat v1](https://arxiv.org/html/2407.12289v1#S2)

Chang–Liu–Liu Proposition 5.3 in §5 already states the weighted bound and its fixed star mixture. Ellis–Filmus–Friedgut Theorem 2 and equation (2) in §3 give the simultaneous downset comparison. The present application supplies the true completion counts, the antitone ratios and the equality layer. The extension requires a separate calculation at $2r=m+3$, where weights can increase from one leaf to a same-claw pair. For the smallest mixed triangle example $(m,r)=(3,3)$, with leaf counts $(3,2,2)$, the triangle envelope has size 19 and the star at a leaf of the three-leaf claw has size 24. If $m=1$ is allowed, $K_{1,3}$ at rank 2 is a counterexample to the extension. [Chang–Liu–Liu v1](https://arxiv.org/html/2609.19123v1#S5) · [Ellis–Filmus–Friedgut v3](https://arxiv.org/html/2609.28404v3#S3)

Borg's 2011 weighted Theorem 4.4 uses a dominant element. The natural completion weights need not have one. For example, with $m=6,r=3$, a leaf pair in a different claw from a proposed center weighs 5, and substituting the proposed leaf for one member of the pair lowers its weight to 4. This excludes every proposed dominant leaf in the example. [Borg, Theorem 4.4](https://staff.um.edu.mt/peter.borg/publications/conjectures%20gen.pdf)

The source and citation search located related results and the two general theorems used above. Among the primary texts inspected, the three graph statements with these exact ranges and equality claims were not stated together or identified as separate prior results. The search was targeted and does not establish priority. Nagy's published theorem number was not checked against the journal full text. [Hurlbert survey v4, §3](https://arxiv.org/html/2501.16144v4#S3)

[Script outputs and scope](checks/RESULTS.md)
