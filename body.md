PARTIAL: a better constant in the upper bound for f_c(n). The order of f_c(n) stays open.

**Statement.** f_c(n) is the largest m such that every graph with n vertices and at least cn² edges, each edge in a triangle, has an edge in at least m triangles. Problem 80 asks to estimate it. The open range is c < 1/4.

**Known.** For fixed c < 1/4: Fox and Loh (Combinatorica 2012, arXiv 1106.0290, Theorem 1.1) give graphs with (n²/4)(1 - exp(-(ln n)^(1/6))) edges, every edge in a triangle and no edge in more than n^(14/ln ln n) triangles. Alon and Shraibman (arXiv 2001.00387) give an explicit version with n^(O(1/ln ln n)), constant not specified. The lower bound is exponential in log* n. The four submissions on this page that we saw on 27 December give exact values for n from 11 to 16. Alon, Moitra and Sudakov (arXiv 1111.0253, Theorem 2.6) treat the related problem of induced matchings with explicit numbers, but state no bound for books. We found no source that states a constant below 14.

**Result.** (ln is the natural logarithm, as in Fox–Loh.)

Theorem. Let 0 < κ < 1. For all large n there is a graph with n vertices and at least (n²/4)(1 - exp(-(ln n)^κ)) edges, every edge in a triangle, and no edge in more than n^((2 ln 2/(1-κ) + o(1))/ln ln n) triangles.

Corollary. For every fixed c < 1/4, f_c(n) <= n^((2 ln 2 + o(1))/ln ln n) = 2^((2+o(1)) ln n/ln ln n), and 2 ln 2 = 1.386...

At the density of Fox and Loh (κ = 1/6) the constant is (12/5) ln 2 = 1.664 instead of 14 (re-optimised known arguments, see below: about 3.3, or 2.4 with typical sums).

**Method.** Let A be the set of integer vectors a in Z^d with |a|² = S and all |a_i| <= m. The graph has two copies A, B of this set and C = {a+b : |<a,b>| <= w}. Join a and b if |<a,b>| <= w, join a and c if c-a is in the set A, and join b and c if c-b is in the set A.

1. Every edge is in a triangle (a, b, a+b). For c in C, |c|² is within 2w of 2S, so a ~ c implies |<a,c-a>| <= w.
2. If a, b, c is a triangle and e = c-a-b, then a+e and b+e are in A, and |a+e|² = |a|² gives |e|² = -2<a,e> = 2<a,b> - 2<a,c-a> <= 4w. So each edge is in at most L triangles, L = number of integer vectors with |e|² <= 4w.
3. A is invariant under sign changes, so by Hoeffding all but a fraction 2 exp(-w²/(2m²S)) of the pairs (a,b) are joined.
4. Blow up A and B by a factor t with t|A| much larger than |C|. The density tends to 1/4 and books grow by at most t.
5. With S close to σ²d, a pigeonhole over discrete Gaussian weights gives |A| >= (√(2πe) σ)^d e^(-o(d)), and |C| <= (√(4πe) σ)^d e^(o(d)). So t = 2^(d/2) e^(o(d)). Taking σ = d^((1-κ)/4)/(ln d)² gives w = o(d/ln² d), hence L = e^(o(d)), and ln n = ((1-κ)/4 + o(1)) d ln d. The largest book is 2^(d/2) e^(o(d)), which is the bound.

The full proof, with error terms and the passage to every large n, is in PROOF.md.

**How to check.** `./run_all.sh` (about 25 s, python3 and a C compiler). It builds the graph for 14 small parameter sets (d = 2 to 5) and tests steps 1 to 3 on them, and step 4 with t = 3 on the smaller ones. A separate C program recomputes the counts of vertices, edges, triangles and books. Controls that break a hypothesis are rejected. The estimates of step 5 are compared with exact counts for six values of d from 20 to 200. The proof does not depend on these programs.

**What is not ours.** The scheme (lattice vectors in high dimension, adjacency by a typical value of a quadratic form, the third vertex determined up to a short vector) is that of Fox and Loh; the blow-up is a remark of Alon in their paper; the use of one sphere is Behrend's idea for progression-free sets. The identity in step 2 is the parallelogram law, used in the same way by these authors, by Alon, Moitra and Sudakov, and by Alon and Shraibman; the factor 1/(1-κ) already follows from Lemma 3.1 of Fox and Loh. By our estimate, re-optimising their parameters in a box gives the constant 4 ln 2 = 2.77 with all sums a+b as third class, and 2 if only typical sums are kept (entropy of the sum of two uniform variables; compare Linial and Shraibman, arXiv 2102.00421). We found these values written nowhere. So most of the step from 14 is re-optimisation; the sphere lowers 2 to 1.386. Ours, as far as we found: one sphere with sums as third class in this problem, and the constant 2 ln 2.

**Limits.** The result is asymptotic, n_0 is not computed, and o(1) decreases slowly, like ln ln ln n/ln ln n. The order 1/ln ln n of the exponent is not improved. The question f_c(n) >> log n is not touched. We do not claim that 2 ln 2 is optimal.

**Status.** Proved by hand; written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo. A second Claude agent re-derived the proof and tested it with its own programs. No human mathematician has checked it. No Lean.
