# Erdős problem 80: a better constant in the Fox–Loh upper bound

f_c(n) is the largest m such that every graph with n vertices and at least c n² edges, each edge in a triangle, has an
edge in at least m triangles. For fixed c < 1/4 Fox and Loh (2012) proved f_c(n) <= n^(14/ln ln n).

**Result (proved by hand).** For every fixed c < 1/4, f_c(n) <= n^((2 ln 2 + o(1))/ln ln n), and 2 ln 2 = 1.386...
More generally, for 0 < κ < 1 and large n there are graphs with (n²/4)(1 - exp(-(ln n)^κ)) edges, every edge in a triangle and none
in more than n^((2 ln 2/(1-κ) + o(1))/ln ln n) triangles. At the density of Fox and Loh (κ = 1/6) the constant is 1.664 instead of 14.
By our estimate, re-optimising the known construction in a box gives 2.77, or 2 with a smaller third class; the use of one sphere gives 2 ln 2 = 1.386.
The order 1/ln ln n does not change, and the lower bound is not touched.

* `PROOF.md`: statement, known results, proof, limits. `body.md`: short version. `NOTES.md`: searches and discarded ideas.
* `src/graph_check.py`, `src/triples.c`: the construction on 14 small examples, by two separate programs, with controls.
* `src/estimates.py`: the lattice-point estimates against exact counts, and the constant for large dimensions (numerical).
* `./run_all.sh` runs everything (about 25 seconds; python3 standard library and a C compiler) and fails if any check fails.

**Use of AI.** Claude Opus 5.6 in Claude Code found the construction and wrote the proof, the programs and the text, at the request of
Daniel Seijo. No human mathematician has checked it. There is no formal (Lean) proof.
