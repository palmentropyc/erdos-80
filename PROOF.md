# Erdős problem 80: the upper bound of Fox and Loh with exponent constant 2 ln 2 instead of 14

All logarithms are natural (ln). |x| is the Euclidean norm of a vector x and <x,y> the scalar product.
A *book* of size q is a set of q triangles with a common edge; "the book of an edge" is the number of
triangles that contain it.

## 1. The question and what was known

For c > 0 let f_c(n) be the largest m such that every graph with n vertices and at least c n² edges, each edge
in at least one triangle, contains an edge that lies in at least m triangles. Problem 80 (Erdős and Rothschild)
asks to estimate f_c(n); in particular, whether f_c(n) > n^ε, or f_c(n) >> log n. The question is about c < 1/4:
for c > 1/4 one has f_c(n) >= n/6 (Edwards; Khadzhiivanov and Nikiforov; quoted from [FL]).

* Upper bounds for fixed c < 1/4. Alon and Trotter: O(√n) (quoted from [FL]). Fox and Loh [FL, Theorem 1.1]: for
  all large n there is a graph with n vertices, (n²/4)(1 - exp(-(ln n)^(1/6))) edges, every edge in a
  triangle and no edge in more than **n^(14/ln ln n)** triangles. Remark 2 in [FL], due to Alon, replaces a random
  sparsification by a blow-up. Alon and Shraibman [AS] give an explicit version and extend it to hypergraphs,
  with the bound n^(O(1/ln ln n)) and no value for the constant.
* Lower bound for fixed c < 1/4: exponential in log* n, from the removal lemma [FL].

* A related construction with explicit numbers: Alon, Moitra and Sudakov [AMS, Theorem 2.6] cover almost all edges of a complete graph on N = C^k
  vertices by N^(1 + 2 ln 10.5/ln C + o(1)) induced matchings. They do not state a bound for books. If one takes the sets V_z of their proof as a third class,
  with k = C^(4+o(1)), and a slowly growing blow-up of the other two classes,
  our estimate is a book bound with constant 4 ln 10.5 = 9.4.

We found no paper, preprint or submission that states a constant below 14 (searches in NOTES.md).

## 2. Result

**Theorem 1 (proved by hand).** Let 0 <= κ < 1. There are n_0 and C, depending only on κ, such that for every
n >= n_0 there is a graph with n vertices in which every edge lies in at least one triangle, no edge lies in more than

    n^( (2 ln 2 / ((1-κ) ln ln n)) · (1 + C ln ln ln n / ln ln n) )

triangles, and the number of edges is at least (n²/4)(1 - exp(-(ln n)^κ)) if κ > 0, and at least
(1/4 - o(1)) n² if κ = 0. (The graph may have isolated vertices, as the definition of f_c allows.)

**Corollary 2.** For every fixed c < 1/4,

    f_c(n) <= n^( (2 ln 2 + o(1)) / ln ln n ) = 2^( (2 + o(1)) ln n / ln ln n ),        2 ln 2 = 1.3862...

With the edge density of Fox and Loh (κ = 1/6) the constant is (12/5) ln 2 = 1.6635..., again instead of 14 (re-optimised known arguments, see below: about
3.3, or 2.4 with typical sums). The
constant stays below 14 for every κ < 0.9, that is, with exp(-(ln n)^κ) far smaller than their exp(-(ln n)^(1/6)).

*What is ours.* The scheme (vectors in a high-dimensional lattice, adjacency by a typical value of a quadratic
form, the third vertex determined by the other two up to a short vector, blow-up of two classes) is that of
Fox, Loh and Alon. Using one sphere is the well-known idea of Behrend for
sets without three-term progressions. Identity (2) below is the parallelogram law used in [FL], [AMS, Lemma 2.4] and [AS, Lemma 3.2],
written on a sphere. The factor 1/(1-κ) already follows from [FL, Lemma 3.1] with d = r^(4/(1-κ)). New here, as far as we found: one sphere,
with the sums as third class, in this problem, and the constant 2 ln 2.

To measure the gain: in the box [r]^d with d = r^(4+o(1)) and all sums a+b as third class, the blow-up factor is up to 2^d and the constant is
4 ln 2 = 2.77. If only typical sums are kept, the third class has r^d e^(d/2+o(d)) elements, because the sum of two independent uniform variables
on [r] has entropy ln r + 1/2 + o(1); the constant is then 2. (Compare N. Linial, A. Shraibman, arXiv:2102.00421, where an entropy saving of this kind
is used.) The sphere, with blow-up factor 2^(d/2), lowers 2 to 2 ln 2 = 1.386. The values 2.77 and 2 are our estimates; we found them written
nowhere. So most of the step from 14 to 1.386 is re-optimisation of known arguments. We do not claim that 2 ln 2 is best possible.

*Remark (problem 600).* If e(n,r) is the least number such that every graph with n vertices and at least e(n,r)
edges, each in a triangle, has an edge in at least r triangles, then e(n,r) >= (1/4 - o(1)) n² for every
r = r(n) >= n^((2 ln 2 + ε)/ln ln n), ε > 0 fixed.

## 3. The construction

Let d, S >= 1 be integers and m > 0, w >= 0 real numbers. Put

    A = { a in Z^d : |a|² = S and |a_i| <= m for all i },
    K = #{ x in Z^d : |x|² <= 2S + 2w },      L = #{ x in Z^d : |x|² <= 4w }.

Suppose A is not empty. The graph G has three classes: two copies A, B of the set A, and

    C = { a + b : a, b in A, |<a,b>| <= w }.

Edges: a ~ b if |<a,b>| <= w (a in A, b in B); a ~ c if c - a belongs to the set A; b ~ c if c - b belongs to the set A.
There are no edges inside a class.

**Lemma 1.** Every edge of G lies in at least one and in at most L triangles. Moreover |A| <= K and |C| <= K.

*Proof.* If c = a_0 + b_0 is in C with |<a_0,b_0>| <= w, then |c|² = 2S + 2<a_0,b_0>, so

    2S - 2w <= |c|² <= 2S + 2w,                                                   (1)

hence |C| <= K. Also |A| <= K, because S <= 2S + 2w.

If a ~ c, put b' = c - a, a vector of A. From |c|² = |a|² + |b'|² + 2<a,b'> = 2S + 2<a,c-a> and (1) we get |<a,c-a>| <= w.

*At least one triangle.* An edge ab with a in A, b in B: c = a+b is in C, and c - a = b, c - b = a are in A. An edge ac:
b' = c - a is in A, |<a,b'>| <= w and c - b' = a, so a, b', c is a triangle. An edge bc is the same by symmetry.

*At most L.* Let a, b, c be a triangle and e = c - a - b. Then b + e = c - a and a + e = c - b lie in A. From
|a + e|² = |a|² = S we get 2<a,e> = -|e|². Therefore

    |e|² = -2<a,e> = 2<a,b> - 2<a,b+e> = 2<a,b> - 2<a,c-a> <= 4w.                 (2)

So e is one of L vectors. Given one edge of the triangle, e determines the third vertex: c = a+b+e, b = c-a-e,
or a = c-b-e. ∎

**Lemma 2.** At least (1 - 2 exp(-w²/(2m²S))) |A|² pairs (a,b) in A × A satisfy |<a,b>| <= w.

*Proof.* Fix a. The set A is invariant under changes of sign of the coordinates. Fix the vector β = (|b_1|,...,|b_d|); if
the signs ε_i are independent and uniform, then (ε_i β_i) is uniform on the vectors b of A with these absolute values. The sum
Σ ε_i a_i β_i has independent terms in [-|a_i|β_i, |a_i|β_i], so by Hoeffding's inequality it exceeds w in absolute value with
probability at most 2 exp(-w²/(2 Σ a_i² β_i²)), and Σ a_i² β_i² <= m² |β|² = m² S. Average over β and a. ∎

**Proposition 3.** Let λ >= ln 3 and w = m √(2λS). For every integer n >= e^λ K there is a graph with n vertices and at
least (n²/4)(1 - 8e^(-λ)) edges, in which every edge lies in at least one and in at most n L / (2|A|) triangles.

*Proof.* Put t = floor((n-K)/(2|A|)); since n - K >= (e^λ - 1)K >= 2|A|, t >= 1.
Replace each vertex of A and of B by t copies, joined as the originals; keep C as it is. The copies of an edge ab lie in at most L
triangles, those of an edge ac or bc in at most tL, and every edge still lies in a triangle. The number of vertices is
2t|A| + |C| <= (n-K) + K = n; add isolated vertices up to n. By Lemma 2 the number of edges is at least t²|A|²(1 - 2e^(-λ)). Finally
t|A| >= (n-K)/2 - |A| >= n/2 - 3K/2 >= (n/2)(1 - 3e^(-λ)), and
(1-3x)²(1-2x) = 1 - 8x + 21x² - 18x³ >= 1 - 8x for 0 <= x <= 1/3; take x = e^(-λ). ∎

## 4. Counting lattice points

Fix 0 <= κ < 1. Let d be large, ℓ = ln d and

    σ = d^((1-κ)/4) ℓ^(-2),    m = σ ℓ,    λ = d^κ ℓ.                             (3)

Constants in O() depend only on κ. Note 1/σ = O(d^(-(1-κ)/4) ℓ²).

**One variable.** Let θ = Σ_{|k|<=m} exp(-k²/2σ²) and V = θ^(-1) Σ_{|k|<=m} k² exp(-k²/2σ²), k integer. For a function g of bounded
variation, |Σ_{k in Z} g(k) - ∫g| <= Var(g) (compare g(k) with its mean over [k-1/2, k+1/2]). For g(x) = exp(-x²/2σ²) the variation is
2, for g(x) = x² exp(-x²/2σ²) it is 8σ²/e. If |k| > m then exp(-k²/2σ²) <= exp(-ℓ²/4) exp(-k²/4σ²), and exp(-ℓ²/4) <= 1/σ for large d; so
the terms with |k| > m contribute O(1) and O(σ²). Hence

    θ = √(2π) σ + O(1),                                                           (4)
    V = σ² (1 + O(1/σ)).                                                          (5)

For the whole sum, unimodality gives also Σ_{k in Z} exp(-k²/2τ²) <= √(2π) τ + 1 for every τ > 0.

**Choice of S.** Let X_1,...,X_d be independent with P(X_i = k) = exp(-k²/2σ²)/θ for |k| <= m, and W = X_1² + ... + X_d². Then E W = dV and
Var W <= d E X_1^4 <= d m² V. Put Δ = 2m √(dV) = O(σ² ℓ √d). By Chebyshev's inequality |W - dV| <= Δ with probability at least 3/4, and this
interval has at most 2Δ + 1 integers. So there is an integer S >= 1 with |S - dV| <= Δ and P(W = S) >= 3/(4(2Δ+1)). Since
P(W = S) = |A| θ^(-d) exp(-S/2σ²) for the set A of section 3,

    ln |A| >= d ln θ + S/(2σ²) - ln(4(2Δ+1)/3).                                   (6)

By (5), S = dσ²(1 + O(1/σ + ℓ/√d)), so S/(2σ²) = d/2 + O(d/σ + ℓ√d), and with (4)

    ln |A| >= d ln σ + (d/2) ln(2πe) - O(d/σ + ℓ √d).                             (6')

**The window.** w = m √(2λS) = (√2 + o(1)) σ² ℓ^(3/2) d^((1+κ)/2) = (√2 + o(1)) d ℓ^(-5/2).

**The third class.** For τ > 0, K <= Σ_{x in Z^d} exp((2S+2w-|x|²)/(2τ²)). With τ² = 2S/d,

    ln K <= d/2 + wd/(2S) + d ln(√(4πS/d) + 1).                                   (7)

Here S/d = σ²(1 + O(1/σ + ℓ/√d)) and wd/(2S) = O(w/σ²) = O(ℓ^(3/2) d^((1+κ)/2)), so

    ln K <= d ln σ + (d/2) ln(4πe) + O(d/σ + ℓ√d + ℓ^(3/2) d^((1+κ)/2)).          (7')

All the error terms in (6') and (7') are O(d/ℓ²), because κ < 1.

**Short vectors.** For s >= 1, Σ_{k in Z} exp(-sk²) <= 1 + 2e^(-s)/(1-e^(-1)) <= 1 + 4e^(-s). So L <= exp(4ws + 4d e^(-s)); with s = ln(d/w), if w <= d/e,

    ln L <= 4w (ln(d/w) + 1) = O(d ℓ^(-5/2) ln ℓ) = O(d/ℓ²).                      (8)

## 5. Proof of Theorem 1

For each integer d >= d_0(κ) take the parameters (3) and the S of section 4, and write K_d, A_d, L_d, λ_d. Let n be large and let d >= d_0 be the largest
integer with exp(λ_d) K_d <= n. (K_d >= |A_d| tends to infinity, so only finitely many d qualify, and d tends to infinity with n.) So

    n < exp(λ_{d+1}) K_{d+1}.

Proposition 3 gives a graph with n vertices.

*Books.* λ_{d+1} = O(d/ℓ²), and (d+1) ln σ_{d+1} - d ln σ_d = O(ℓ). From (7') for d+1 and (6') for d,

    ln(n/|A_d|) <= λ_{d+1} + ln K_{d+1} - ln |A_d| <= (d/2)(ln(4πe) - ln(2πe)) + O(d/ℓ²) = (d/2) ln 2 + O(d/ℓ²),

and with (8) the largest book B satisfies ln B <= (d/2) ln 2 + O(d/ℓ²).

*Size of d.* By (6'), ln n >= ln K_d >= ln |A_d| >= ((1-κ)/4) dℓ - 2d ln ℓ - O(d). By (7') for d+1, ln n = O(dℓ). So
ln ln n = ℓ + O(ln ℓ), and

    d <= (4/(1-κ)) · (ln n / ln ln n) · (1 + O(ln ln ln n / ln ln n)).

Therefore ln B <= (2 ln 2/(1-κ)) (ln n/ln ln n)(1 + O(ln ln ln n/ln ln n)), which is the bound of the theorem.

*Edges.* The graph has at least (n²/4)(1 - 8 exp(-λ_d)) edges. If κ = 0 then 8 exp(-λ_d) = 8/d, which tends to 0. If κ > 0, then by (7')
ln n <= λ_{d+1} + ln K_{d+1} <= dℓ for large d, so (ln n)^κ <= d^κ ℓ^κ <= d^κ ℓ - ln 8 = λ_d - ln 8 for large d, and 8 exp(-λ_d) <= exp(-(ln n)^κ). ∎

*Corollary 2.* Take κ = 0: for fixed c < 1/4 and n large the graph has at least c n² edges, so f_c(n) is at most its largest book. ∎

## 6. What the programs check

Nothing in the proof depends on a computation. The programs test the statements on examples.

* `src/graph_check.py` builds G from its definition for 14 parameter sets (d = 2 to 5), and checks Lemma 1, identity (2) on every triangle,
  Lemma 2 and (for |A| <= 150) the blow-up with t = 3. Three controls must be rejected: C replaced by all sums a+b, three spheres
  instead of one, one vertex of C deleted.
* `src/triples.c`, written separately and without shared code, recomputes |A|, |C|, the number of A-B edges and of triangles, the smallest and
  the largest book, K and L for the same 14 sets by loops over vectors. A table with altered entries must be rejected.
* `src/estimates.py` compares (6), (7), (8) with exact integer counts for d = 20, 40, 60, 100, 150, 200, and tests the comparison of sums and
  integrals behind (4), (5). Its second part evaluates the explicit bounds in floating point for d = 10^8 to 10^18: the constant
  R = ln B · ln ln n / ln n goes down from 4.10 to 2.20 (λ = 5) and from 8.57 to 3.15 (λ = d^(1/6) ln d). **Numerical evidence only.** It shows that the
  convergence to 2 ln 2 = 1.386 and to 1.664 is slow.

## 7. Limits

* The result is asymptotic; n_0 is not computed, and the term o(1) decreases slowly, like ln ln ln n / ln ln n.
* The order of the exponent, 1/ln ln n, is that of Fox and Loh. Only the constant changes.
* The lower bound for f_c(n), and the question f_c(n) >> log n, are not touched.

## References (opened)

* [FL] J. Fox, P.-S. Loh, On a problem of Erdős and Rothschild on edges in triangles, Combinatorica 32 (2012), arXiv:1106.0290v2.
* [AS] N. Alon, A. Shraibman, Algorithmic Number On the Forehead protocols yielding dense Ruzsa-Szemerédi graphs and hypergraphs, arXiv:2001.00387v1.
* [AMS] N. Alon, A. Moitra, B. Sudakov, Nearly complete graphs decomposable into large induced matchings and their applications, arXiv:1111.0253v2
  (same method for a related problem; section 2.1 read).
* [P] A. Potechin, A note on a problem of Erdős and Rothschild, arXiv:1412.1838v1 (lower bounds for densities close to 1/4; for fixed c < 1/4 at most a constant).
* Problem page: https://erdosproblemaday.com/problem/80
