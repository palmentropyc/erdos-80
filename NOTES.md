# Notes, problem 80

## Ideas
* Starting point: Fox–Loh Theorem 1.1 and Alon's Remark 2 in the same paper (blow up A and B, leave C alone).
* First step: keep their box [r]^d and optimise the parameters. The number of sums a+b is up to 2^d times the number of vectors, so
  the blow-up factor is 2^d; with d = r^(4+o(1)) (window o(d)) the constant is 4 ln 2 = 2.77. An estimate, not written as a proof.
* Second step: one sphere. The sums a+b with <a,b> near 0 have norm close to 2S, and the ball of that norm has 2^(d/2) times the points of
  the sphere of norm S. This gives 2 ln 2.
* In the box one can also keep only the typical sums (remark of the referee): r^d e^(d/2+o(d)) of them, constant 2. So the sphere improves 2 to 1.386.
* Identity (2) of PROOF.md: on a sphere the error vector e satisfies |e|² = 2<a,b> - 2<a,c-a>, so the window gives the bound for the books
  directly, and w = 0 gives a graph with every edge in exactly one triangle.
* Why σ = d^((1-κ)/4)/ln² d: the window is about σ² d^((1+κ)/2) times logarithms and must be o(d), or L is no longer e^(o(d)).
  A larger σ makes ln n larger for the same d, which lowers the constant; so σ is as large as this method allows, up to logarithms.
* Why the sphere (heuristic, not proved): for independent X, Y with the same continuous distribution, the entropy power inequality gives
  h(X+Y) - h(X) >= (1/2) ln 2 per coordinate, with equality for Gaussians. So other product shapes should not beat the factor 2^(d/2).
* Coarser third class (heuristic): rounding a+b to a sublattice of index D divides |C| by D but multiplies the number of short vectors by at least D. No gain.
* Alon–Moitra–Sudakov Theorem 2.6: N = C^k vertices, missing at most N^(2 - 1/(2C^4 ln C) + o(1)) edges, sets V_z with maximum degree 10.5^k. With k = C^(4+o(1)):
  ln ln N = (4+o(1)) ln C; books 10.5^k give the constant 4 ln 10.5 = 9.4, and through their matchings 8 ln 10.5 = 18.8. Estimates.

## Doubts
* Slow convergence: at ln n = 10^19 the explicit bounds still give 2.2 (λ = 5) and 3.1 (λ = d^(1/6) ln d). Only the limit is claimed.
* Novelty of the constant: the method is standard, and a remark in a paper that we did not find could contain it.

## Sources and searches (27 December 2026)
* erdosproblemaday.com/problem/80 and its four submissions: merm77 (M_2(16)), wve4re (M_2(13..15), M_3(14), M_3(15)), nm3i3h (n = 12), cuy75w (n = 11).
  Finite values only. The site erdosproblems.com was not opened.
* Plasma wiki, record E0080: known bounds as in PROOF.md; lists the gap for fixed c < 1/4 as open.
* `zfile.py 80`, `ztitle.py 80`: no record about problem 80.
* `prior.py` with 'Erdős Rothschild edges in triangles book size', 'dense graph every edge in a triangle small books', 'Fox Loh edges in triangles',
  'Ruzsa-Szemerédi graphs dense induced matchings construction': DataCite returned arXiv:1412.1838, arXiv:2001.00387 and unrelated records;
  **OpenAlex answered 429 (too many requests) to every query, so that source was not searched.**
* Semantic Scholar, papers that cite Fox–Loh: 1111.0253, 1412.1838, 2001.00387, 1211.3487, 2105.09194, 2508.14366, 2610.39759 and one more; none gives a
  constant below 14. Papers that cite 2001.00387: 2111.08262, 2302.11476 and two without arXiv number (titles only read). Papers that cite 1412.1838: the
  answer was an empty list. Papers that cite 1111.0253: 429 on both attempts; the referee got the list (78 papers, titles read; the closest,
  arXiv:2612.34390, is about matchings of size N/4 and unrelated).
* arXiv API: abs "every edge" + triangle + book; abs Rothschild + triangles + Erdos; abs "Ruzsa-Szemeredi" + dense. Nothing on this question.
* Web searches (three): nothing with a better constant. arXiv:2605.02652 (books versus triangles near n/6): words 'Loh', 'log log' do not occur; other regime.
* `ghprior.sh 80`: opened nyapicom/erdos80-books and acikgozibrahim032-hub/erdos80-fox-loh-lean4 (Lean versions of the Fox–Loh construction, weaker or
  qualitative constants), backlands420 and davidbp87-droid (finite values), oneski/left-to-solve-dossiers, lefttosolve2/open-math-agents (file names only),
  xccElephant report (formalisation of part i), eliottcassidy2000/math (13 notes: densities near 1/4 and restricted classes of graphs; searched for
  'log log', '14/', 'sphere', 'lattice': nothing on fixed c < 1/4), aadrianvv/kiwi-math-slopdrop (project extremal-booksize, 9 chapters
  with supporting notes: edge deficit f n with f = n^a, a < 1 fixed, or densities from 1/4 on; its prior-work notes quote Fox–Loh as n^(O(1/ln ln n)) and
  list the papers that cite it in OpenAlex by title, without one on fixed c < 1/4).
* AccelerateHumanity/open-math-swarm, results/erdos: 660, 679, 1013, 1120; no 80. research.luminaryoddities.org (front page) and the file list of
  1337isnot1337/solved-conjectures: no entry for 80 found.

## Errors found while testing
* The first version of graph_check.py had a parameter set with no A-B edge and controls that did not violate the bound. Both were replaced; the
  structural checks had passed from the start.

## After the referee's report (27 December 2026, a second Claude agent with its own programs)
* It re-derived the whole proof and found no gap; its programs confirm Lemma 1, Lemma 2 and identity (2) on 220 random parameter sets, Proposition 3 on 8 sets,
  and the estimates (6), (7), (8) for d = 12 to 50.
* Changed: what is new and what is not. Identity (2) is the parallelogram law of the earlier papers; the factor 1/(1-κ) follows from Lemma 3.1 of Fox and Loh;
  the box with typical sums gives 2, so the comparison with 2.77 alone was too favourable to us.
* It scanned the eight submissions on problem 600 for bounds of this type: none.
* Still not searched: OpenAlex (429), papers that cite arXiv:2102.00421 (429), the journal version of Fox and Loh.
