# The Kobon Triangle Problem — Literature Register

**Compiled:** 2026-12-03
**Scope:** every paper, preprint, technical report, dataset and expository source I could verify that directly addresses the Kobon triangle problem, plus the immediately adjacent arrangement-theory literature it depends on.
**Verification rule:** each entry was checked against at least one of Crossref, arXiv, OpenAlex, Zenodo, OEIS or the publisher page during compilation. Items marked *unverified* were not independently confirmed and are flagged as such.

---

## 0. Status snapshot (why the literature matters)

The problem: place *k* lines in the Euclidean plane in general position; maximize the number of pairwise interior-disjoint triangles whose sides lie on the lines. Write this maximum as N(k).

**What is settled now (as of late 2026):**

| Claim | Status | Source |
|---|---|---|
| N(k) ≤ ⌊k(k−2)/3⌋ | Proven (Tamura; published via Felsner–Kriegel and Clément–Bader) | Tamura, cited in Felsner–Kriegel 1999 |
| Better even-k bounds for **simple** arrangements | Proven | Bartholdi–Blanc–Loisel 2008; Blanc 2011 |
| N(11) = 32 (33 impossible) | Proven, but see §9 caveat | Savchuk 2025 + Parpalak–Utkin 2026b + Mat 2026 |
| N(14) = 54 | Proven (55+ impossible even for pseudolines) | Maiorana 2026; Parpalak–Utkin 2026b |
| N(k) exact for k = 3–15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 41, 43, 45, 49 | Established | OEIS A006066; MathWorld |
| N(22) = 143 and N(28) = 238 | **Claimed**, preprint only | Liu–Zhang 2026 |
| General formula / asymptotic constant | **Open** | — |

**Best-known values, small k** (OEIS A006066; "UB" = best proven unrestricted upper bound):

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N(k) | 1 | 2 | 5 | 7 | 11 | 15 | 21 | 25 | 32 | 38 | 47 | 54 | 65 | ≥72 | 85 | ≥93 | 107 | ≥117 |
| UB | 1 | 2 | 5 | 7 | 11 | 15 | 21 | 25 | 32 | 38 | 47 | 54 | 65 | 74 | 85 | 96 | 107 | 120 |

For k = 16 and 18 the gap is real: the simple-arrangement bounds (72 and 94) are attained or nearly attained, but unrestricted arrangements might in principle do better. For k ≥ 21, exactness holds for the odd values listed above; even values are a mixture of exact, claimed and open.

The bibliographic centre of gravity has shifted twice: from the 1977–1999 geometric-combinatorics papers, and again in 2025–2026 to SAT/CP-based construction and exhaustive exclusion, published mostly as arXiv/Zenodo preprints rather than journal articles.

---

## 1. Origin and early expositions

1. **Fujimura, K.** *The Tokyo Puzzles.* New York: Charles Scribner's Sons, 1978. — The problem's origin; Fujimura (1903–1983) was a Japanese puzzle writer and mathematics teacher. No formal theorem, just the puzzle.
2. **Gardner, M.** *Wheels, Life and Other Mathematical Amusements.* New York: W. H. Freeman, 1983, pp. 170–171, 178. — Popular exposition that put the problem into the Western recreational-mathematics literature and attributed it to Fujimura.
3. **Grünbaum, B.** *Arrangements and Spreads.* Providence, RI: AMS, 1972. — Foundational monograph on line arrangements; supplies the combinatorial vocabulary later used for triangle counts.
4. **Grünbaum, B.** *Convex Polytopes*, 2nd ed. New York: Springer, 2003, p. 400. — Records a 10-line arrangement with 25 triangles. (The 1967 first edition is sometimes cited instead; the relevant page is in the 2003 edition.)

---

## 2. Core peer-reviewed papers

Chronological. These are the papers any serious treatment must cite.

5. **Strommer, T. O.** "Triangles in arrangements of lines." *Journal of Combinatorial Theory, Series A* **23** (1977), 314–320. DOI: 10.1016/0097-3165(77)90022-X. — Early systematic study of triangular faces; start of the counting line of work.
6. **Purdy, G. B.** "Triangles in arrangements of lines." *Discrete Mathematics* **25** (1979), 157–163. DOI: 10.1016/0012-365X(79)90018-9. — First of Purdy's two papers on the number of triangular cells.
7. **Purdy, G.** "Triangles in arrangements of lines. II." *Proceedings of the American Mathematical Society* **79** (1980), 77–81. DOI: 10.1090/S0002-9939-1980-0560588-4. — Continuation; part of the pre-Tamura bound landscape.
8. **Füredi, Z.; Palásti, I.** "Arrangements of lines with a large number of triangles." *Proceedings of the American Mathematical Society* **92** (1984), 561–566. DOI: 10.1090/S0002-9939-1984-0760946-2. — **Key lower-bound paper.** Constructs arrangements with ~k²/3 triangles, showing Tamura's upper bound is asymptotically tight. Every modern lower-bound discussion descends from this construction.
9. **Harborth, H.** "Some simple arrangements of pseudolines with a maximum number of triangles." *Annals of the New York Academy of Sciences* **440** (1985), 31–33. DOI: 10.1111/j.1749-6632.1985.tb14536.x. — Pseudoline constructions attaining the maximum triangle count for infinite families of n.
10. **Roudneff, J.-P.** "On the number of triangles in simple arrangements of pseudolines in the real projective plane." *Discrete Mathematics* **60** (1986), 243–251. DOI: 10.1016/0012-365X(86)90016-6. — Projective-plane pseudoline count.
11. **Roudneff, J.-P.** "Arrangements of lines with a minimum number of triangles are simple." *Discrete & Computational Geometry* **3** (1988), 97–102. DOI: 10.1007/BF02187900. — Structural result linking extremal triangle counts to simplicity; also relevant to the dual "minimum triangles" question.
12. **Roudneff, J.-P.** "The maximum number of triangles in arrangements of pseudolines." *Journal of Combinatorial Theory, Series B* **66** (1996), 44–74. DOI: 10.1006/jctb.1996.0006. — The standard reference for the pseudoline version; the combinatorial ceiling that straight-line constructions are measured against.
13. **Forge, D.; Ramírez Alfonsín, J. L.** "Straight line arrangements in the real projective plane." *Discrete & Computational Geometry* **20** (1998), 155–161. DOI: 10.1007/PL00009373. — **Projective-plane breakthrough.** Maximum k(k−1)/3 for k > 3, plus a k → 2k−1 construction that yields infinitely many provably optimal projective arrangements from the 6-line/10-triangle pentagram seed.
14. **Felsner, S.; Kriegel, K.** "Triangles in Euclidean arrangements." *Discrete & Computational Geometry* **22** (1999), 429–438. DOI: 10.1007/PL00009471. — Clean treatment of Tamura's bound and the Euclidean arrangement setting; the usual modern citation for the ⌊k(k−2)/3⌋ bound.
15. **Bartholdi, N.; Blanc, J.; Loisel, S.** "On simple arrangements of lines and pseudo-lines in ℙ² and ℝ² with the maximum number of triangles." In *Surveys on Discrete and Computational Geometry*, Contemporary Mathematics **453**, AMS, 2008, pp. 105–116. DOI: 10.1090/conm/453/08797. arXiv:0706.0723. — **The even-k improvement** N(k) ≤ ⌊k(3k−7)/9⌋ for simple arrangements, plus structural results in both projective and affine settings. Foundational for all later exact-value work at even k.
16. **Blanc, J.** "The best polynomial bounds for the number of triangles in a simple arrangement of n pseudo-lines." *Geombinatorics* **21**(1) (2011), 5–14. arXiv:0801.2845. — Stronger even-n bound ⌊n(n−5/2)/3⌋ for simple arrangements; still the benchmark simple-arrangement bound. Explicitly noted (MathWorld) that arrangements with triple points can exceed it.

---

## 3. Kobon-specific technical reports and unpublished work

17. **Kabanovitch, V.** "Kobon Triangle Solutions." *Sharada* (Charade, publication of the Russian puzzle club Diogen) **6** (June 1999), 1–2. — Explicit optimal configurations for k = 12 (38 triangles) and k = 13 (47 triangles); circulated informally, cited everywhere, hard to obtain.
18. **Clément, G.; Bader, J.** "Tighter Upper Bound for the Number of Kobon Triangles." Draft, ETH Zurich, 21 December 2007. PDF: https://oeis.org/A006066/a006066.pdf. — Proposes improving Tamura's bound by one when k ≡ 0 or 2 (mod 6). **Widely cited but not peer-reviewed, and its proof has a known gap** — see §9.
19. **Bader, J.** "Kobon Triangles." ETH Zurich SOP project page, 2007 (archived). https://web.archive.org/web/20160303180311/http://www.tik.ee.ethz.ch/sop/people/baderj/?page=other.php. — Reports the first 17-line arrangement with 85 triangles, meeting the bound; includes SVG/PDF drawings. This is a project write-up, **not** a thesis.

---

## 4. The computational wave, 2025–2026

This is where the frontier currently lives. Treat as preprints unless noted.

20. **Savchuk, P.** "Constructing Optimal Kobon Triangle Arrangements via Table Encoding, SAT Solving, and Heuristic Straightening." arXiv:2507.07951 [math.CO], 2025 (v2). https://arxiv.org/abs/2507.07951. — Introduces a compact table notation for pseudoline arrangements, a SAT encoding (Kissat), and a heuristic straightening procedure. Finds new optimal arrangements for k = 23 and 27; enumerates all arrangements for k = 3, 5, 9, 15, 17; proves no simple perfect 33-triangle arrangement exists for k = 11. **The methodological turning point.**
21. **Parpalak, R.; Utkin, D.** "The 18·2^t + 1 Triangle-Maximal Series of Straight Lines." arXiv:2604.22035 [math.CO], 23 April 2026. https://arxiv.org/abs/2604.22035. — Infinite family of line counts for which the maximum is attained; generalises earlier sporadic constructions.
22. **Parpalak, R.; Utkin, D.** "Enumeration and Classification of Triangle-Maximal Pseudoline Arrangements." arXiv:2607.29236 [math.CO], 31 July 2026. https://arxiv.org/abs/2607.29236. — Classification programme for extremal arrangements; the combinatorial backbone behind their later exclusion results.
23. **Parpalak, R.; Utkin, D.** "Non-simple Arrangements of Lines and Pseudolines with Many Triangles." arXiv:2611.03096 [math.CO], 2 November 2026. https://arxiv.org/abs/2611.03096. — **Most important recent paper for exact values.** Handles arrangements with triple points and parallels: rules out 33 triangles for k = 11 without simplicity, rules out ≥55 for k = 14 even for pseudolines, matches constructions for k = 6, 8, 10, 12, constructs a 20-line/117-triangle arrangement exceeding Blanc's simple bound, and states a conjecture on the even-k deficiency.
24. **Liu, Y.; Zhang, Y.** "Two New Exact Values for the Kobon Triangle Problem: K(28) = 238 and K(22) = 143." Zenodo preprint, 16 June 2026. DOI: 10.5281/zenodo.20723644. — Combines the Bartholdi–Blanc–Loisel bound with a new local sign-parity lemma to rule out the BBL-maximal counts for n ≡ 4 (mod 6); SAT corroboration for the symmetric case. **Claimed exact values, not yet peer-reviewed.**
25. **Liang, K.; Liu, Y.; Zhang, Y.** "On the symmetries of optimal simple Kobon arrangements for n = 28." Zenodo preprint, 3 July 2026. DOI: 10.5281/zenodo.20706765. — Structural study supporting the n = 28 claim; shows any 239-triangle 28-line arrangement must be asymmetric.
26. **Liu, Y.** "Triangular cells and the classical Kobon count: a desingularization calculus." Zenodo preprint, 3 July 2026. DOI: 10.5281/zenodo.21181451. — Formalises how to pass between arrangements with degeneracies and simple ones; aimed at the non-simple case.
27. **Anottra, H. S.** "A Structurally Unique Asymmetric 93-Triangle Arrangement for the n = 18 Kobon Triangle Problem." Zenodo preprint, 21 September 2026. DOI: 10.5281/zenodo.22878542. — New 18-line construction; relevant to the 93-vs-94 gap.
28. **Zarzuelo Urdiales, A.** "Verified constructions and incidence bounds for Kobon triangles." Zenodo, 25 October 2026. DOI: 10.5281/zenodo.23355254. — Affine refinement of the Füredi–Palásti construction, giving the general lower bound N(k) ≥ ⌊k(k−3)/3⌋ + 1 + (k mod 2) for k ≥ 4 (per OEIS).
29. **Mat, A. T.** "Eleven lines cannot form 33 Kobon triangles: an independent SAT check (code, data, proof records and paper)." Zenodo software + paper, 10 November 2026. DOI: 10.5281/zenodo.24105025. — Independent replication of the k = 11 exclusion, with certificates. Important because the original argument leaned on Clément–Bader lemmas.
30. **Alkauskas, G.** "Regular triangle unions with maximal number of sides." arXiv:2510.22584 [math.CO], 2025. https://arxiv.org/abs/2510.22584. — Adjacent: triangle unions and maximal-side configurations; cites Kobon as motivation.

Additional preprint (not numbered above because it is superseded by item 28):

- **Zarzuelo Urdiales, A.** "New Lower Bounds for Even Kobon Numbers." Archivara preprint, March 2026. https://archivara.org/paper/48b411c9-0e03-4592-931e-179b9a1c2312. — Earlier even-k lower-bound note; the Zenodo paper (item 28) is the version to cite.

---

## 5. Surveys, expository and problem-list material

31. **Moreno Díaz, J. P.; Prieto-Martínez, L. F.** "El problema de los triángulos de Kobon." *La Gaceta de la Real Sociedad Matemática Española* **24** (2021), 111–130. DOI: 10.63427/xijk6462. — The only dedicated expository article I found: history, bounds, explicit constructions, open questions. Best single entry point for a newcomer.
32. **Prieto-Martínez, L. F.** "A list of problems in plane geometry with simple statement that remain unsolved." arXiv:2104.09324 [math.HO], 2021. https://arxiv.org/abs/2104.09324. — Places Kobon among a curated list of accessible open plane-geometry problems.
33. **Efraimidis, I.** "Extensión del problema de Kobon a la geometría esférica." *La Gaceta de la Real Sociedad Matemática Española* **28** (2025), 324. DOI: 10.63427/nfes9720. — Spherical-geometry analogue; a genuinely different variant, not just a restatement.
34. **Felsner, S.; Goodman, J. E.** "Pseudoline Arrangements." Chapter 5 in *Handbook of Discrete and Computational Geometry*, 3rd ed., Chapman and Hall/CRC, 2017. — Standard reference for the pseudoline machinery (allowable sequences, stretchability) that the Kobon problem is usually embedded in.
35. **Pegg, E. Jr.** "Math Games: Kobon Triangles." MAA Online, 8 February 2006. https://www.mathpuzzle.com/MAA/45-Kobon/mathgames_02_08_06.html. — Influential column that revived interest and collected early constructions; also the source for several Kabanovitch/Grabarchuk configurations.
36. **Weisstein, E. W.** "Kobon Triangle." MathWorld. https://mathworld.wolfram.com/KobonTriangle.html. — Continuously updated, and currently **more accurate than Wikipedia** on the Clément–Bader gap and the 2026 results.
37. **OEIS A006066** (Kobon triangles), **A032765** (Tamura bound), **A048872** (non-isomorphic projective line arrangements). https://oeis.org/A006066. — The de facto live database: comments record who found each arrangement, with dates and caveats.

---

## 6. Complexity and stretchability background

38. **Shor, P. W.** "Stretchability of pseudolines is NP-hard." In *Applied Geometry and Discrete Mathematics: The Victor Klee Festschrift*, DIMACS Series **4**, AMS, 1991, pp. 531–554. — Why the pseudoline-to-line step is not free.
39. **Schaefer, M.** "Complexity of some geometric and topological problems." *Graph Drawing 2009*, LNCS **5849**, Springer, 2010, pp. 334–344. DOI: 10.1007/978-3-642-11805-0_32. — Stretchability is complete for the existential theory of the reals (∃R); explains why SAT/CP approaches must be paired with numerical straightening.

---

## 7. Theses

**No dedicated doctoral, master's or bachelor's thesis on the Kobon triangle problem was located.** Searches covered OpenAlex (`type:dissertation`), the ETH Research Collection, Crossref, general web search in English, German and Spanish, and the citation lists of every survey above.

The closest items:

- **Bader (2007)** — ETH Zurich SOP project report, not a thesis (§3, item 19).
- **Maiorana (2026)** — GitHub technical write-up with exact rational coordinates for fifteen non-isomorphic 14-line/54-triangle arrangements, plus verification scripts: https://github.com/rufio72/kobon_triangles_k14. This functions as a short technical paper but is not a degree thesis.
- **King (2026)** — GitHub repository of integer line arrangements and exact verification scripts: https://github.com/frasertking/kobon-results.

If a thesis exists, it is likely in a local institutional repository not indexed by these services (e.g. a Spanish *TFG/TFM* or a Japanese graduation thesis). That remains the one gap in this register; I would need the institution or author name to chase it.

---

## 8. Online resources, galleries and verification code

- **Johannes Bader's Kobon page** (archived): constructions, proofs, k = 17 illustration — https://web.archive.org/web/20160303180311/http://www.tik.ee.ethz.ch/sop/people/baderj/?page=other.php
- **Parpalak & Utkin solution gallery** — https://ud1.github.io/kobon-solutions/gallery/ — drawings for k = 14, 20, 26, 32, 35, 36, 38, 43, 50.
- **Parpalak & Utkin, 18·2^t+1 series gallery** — https://parpalak.github.io/triangle-maximal-18-series/gallery/
- **Roman Parpalak, Arnold's Puzzle** — https://arnold.games/ — browser puzzle for Arnold's black/white region problem, which is equivalent in spirit and linked to Kobon; includes a Russian-language report on their research.
- **Fraser King, kobon-results** — https://github.com/frasertking/kobon-results
- **Andrea Maiorana, kobon_triangles_k14** — https://github.com/rufio72/kobon_triangles_k14
- **S. Honma's Japanese pages** (archived) — constructions for k = 10 (25) and k = 11 (32): https://web.archive.org/web/20171111045123/https://www004.upp.so-net.ne.jp/s_honma/triangle/triangle2.htm
- **David Eppstein's Geometry Junkyard** — https://ics.uci.edu/~eppstein/junkyard/triangulation.html — informal entry point.
- **OEIS illustration archive** — https://oeis.org/A006066 — SVG/PDF drawings for k = 5, 17, 19, 21, 22, 23, 24, 27, 31, 33 and the 97-line/3071-triangle arrangement.

---

## 9. Live caveats and disputed points

These matter if you plan to build on the literature rather than just cite it.

1. **The Clément–Bader argument has a gap.** Their proof that Tamura's bound is unattainable for k ≡ 0, 2 (mod 6) relies on a lemma whose step 3 fails for the arrangement of a triangle's three sides and three medians: the centroid lies in six pairs of triangles sharing a side, not at most two (recorded in OEIS A006066, 2026, and in MathWorld). The *conclusions* for k = 6, 8, 10, 12 have since been re-established by other means (exhaustive enumeration for k = 6; Bartholdi–Blanc–Loisel/Blanc bounds; Parpalak–Utkin 2026b), so the numerical table is not in doubt — but do not cite Clément–Bader as a proof without this caveat.
2. **The k = 11 result has two independent supports.** Savchuk's SAT search excludes simple perfect arrangements; Parpalak–Utkin extend the exclusion to non-simple arrangements; Mat (2026) provides an independent SAT check with certificates. The conclusion N(11) = 32 is solid, but the *route* through Clément–Bader's reduction is not.
3. **The n = 22 and n = 28 exact values are preprint claims.** Liu–Zhang's parity lemma is new and has not been independently verified in the sources I checked. OEIS currently records only lower bounds (≥143, ≥238) with upper bounds 146 and 242 — i.e. OEIS has not adopted the exactness claim.
4. **Zenodo is not peer review.** A large fraction of the 2026 frontier is self-published with verification code attached. The code is the actual evidence; treat the prose as a claim.
5. **Wikipedia is stale.** Its "known constructions" table still shows k = 8 with a gap and does not reflect the 2026 exclusions; OEIS and MathWorld are the better live sources.

---

## 10. Search log (for reproducibility)

- Wikipedia API: article wikitext + rendered reference list, 2026-12-03.
- OEIS: A006066 JSON (full comment/link/reference/formula fields), A032765, A048872.
- Crossref: 13 DOI lookups for volume/page/author verification; bibliographic queries for "Kobon triangle" and "arrangements of lines with a large number of triangles".
- arXiv API: `all:"Kobon"` (2 hits) plus id_list checks for 2507.07951, 2510.22584, 2604.22035, 2607.29236, 2611.03096, 0706.0723, 0801.2845.
- OpenAlex: title search "Kobon" (24 works), full-text search "Kobon triangle" (18 works), dissertation filter (0 relevant).
- Zenodo API: records 20723644, 23355254, 24105025, 22878542, 20706765, 21181451.
- MathWorld: full article text, including the current exact-value table and the Clément–Bader gap note.
- Web: ETH archive (Bader page), Parpalak arnold.games, Spanish/German thesis queries (no relevant hits).
