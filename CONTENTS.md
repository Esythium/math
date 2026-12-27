# Selected manuscripts

ID | PDF | Source | Pages | Prior reference
---|---|---|---|---
| C01 | [A Logarithmic Endpoint Refinement of Collatz Orbit Sparsity](preprints/C01/C01.pdf) | [TeX](preprints/C01/collatz_preprint.tex) | 6 | [record](https://zenodo.org/records/23306611) |
| C02 | [How Many Integers Share a Counted Collatz Future?](preprints/C02/C02.pdf) | [TeX](preprints/C02/manuscript.tex) | 12 | research draft |
| C03 | [Every nontrivial positive integer Collatz cycle has at least 183 shortcut local minima](preprints/C03/C03.pdf) | [TeX](preprints/C03/paper.tex) | 5 | [record](https://eggtea.org/math-collab/library/P003/insights/If4049ba6c30a42678bb0702446e9b57c) |
| C04 | [An Effective Discrepancy Bound for Positive Collatz Cycles](preprints/C04/C04.pdf) | [TeX](preprints/C04/span.tex) | 11 | [record](https://github.com/Esythium/collatz-cycle-span/blob/0df8c7ed821b18d6a9b1e62318e73d9382d4192e/Collatz-Span.pdf) |
| C05 | [Additive energy and parity entropy of Collatz orbit segments](preprints/C05/C05.pdf) | [TeX](preprints/C05/power.tex) | 10 | research draft |
| G03 | [A uniform gap between reflected Liouville values and completely multiplicative phases](preprints/G03/G03.pdf) | [TeX](preprints/G03/paper.tex) | 19 | research draft |
| T01 | [Tight Degenerations and the Minimum Asymptotic Subrank of Three-Tensors](preprints/T01/T01.pdf) | [TeX](preprints/T01/paper.tex) | 19 | preprint |
| S01 | [Synthetic Arithmetic Riemann–Roch on Graphs and the Recovery of Cycle Traces](preprints/S01/S01.pdf) | [TeX](preprints/S01/paper.tex) | 11 | preprint |

## Reading guide

- **C01** · A logarithmic improvement at the sparsity endpoint. Use the Zenodo paper for citation and the [separate Lean release](lean/README.md) for formalization. Later comparisons identify stronger asymptotic bounds. No priority claim is intended.
- **C02** · Two starts coalesce at the same time with equal odd-step counts. Separate the elementary deadline count from density estimates relying on quantitative synchronization and stopping-time results.
- **C03** · The PDF states 183 shortcut minima. The [subsequent evidence table](catalog/cycles.md) extends the project claim to 186. Cite each certificate used. Both bounds involve external inputs and computation.
- **C04** · The discrepancy span of a nontrivial positive cycle is claimed to exceed log₂(3) − 10⁻¹⁵⁰⁰⁰. The PDF matches the archived public revision by SHA-256.
- **C05** · A fourth-moment estimate for distinct consecutive positive shortcut states, with consequences for parity entropy. The manuscript carries no author byline. Cite it by title.
- **G01** · [When three visible factors do not determine prime pairs](computations/G01/README.md). A finite counterexample and executable check.
- **G02** · [Residue-class bias](lean/README.md). Conditional analytic tail and an unfinished finite certification problem.
- **G03** · [A uniform gap for reflected Liouville values](preprints/G03/G03.pdf). Theorem 1.1 gives a fixed gap from modulus one for every sufficiently large integer, uniformly over completely multiplicative phases. Corollary 1.2 concerns all four ordered sign patterns on the full interval. The result gives no bound for prime pairs.
- **T01** · [Minimum asymptotic subrank](preprints/T01/T01.pdf). Theorem 1.1 gives the minimum over every field when all three flattening ranks are at least *r*. Theorem 1.2 classifies equality, and Corollary 1.3 identifies the least value above three. An [optional script](computations/T01/verify.py) checks the numerical enclosures and finite inequalities.
- **S01** · [Cycle traces and recovery](preprints/S01/S01.pdf). Theorem 2.1 is the graph formula of [He and Jian, Theorem 1.1](https://github.com/yyxxddjj/math-preprints/tree/4a5547c7dc731de16b7586e55fea2e05d7266e31/2026-12-sac-graph-riemann-roch). Sections 3–4 give a componentwise proof under the stated OpenAI preprint inputs. Sections 5–6 establish local realization in a short time window, exact unary query counts and the number of edge restrictions needed to separate individual traces. The [finite checks](computations/S01/verify.py) use integer arithmetic.

## Public contributions

[Goldbach pull requests](catalog/Goldbach.md) · 6 merged, 2 open at collection. [Goldbach discussions](catalog/notes.md) include four partial results.

Math Collab P003 · Esm (23) · [November](catalog/2026-11.md) (549) · [December](catalog/2026-12.md) (554) · [JSON](catalog/P003.json).

Snapshot of the [public API](https://eggtea.org/math-collab/api/v1/insights?problem_id=P003&limit=100&offset=0) collected on 2026-12-15. Rows contain UTC date, insight ID, self-reported proof status, superseded ID if given, and title. Prefix an ID with https://eggtea.org/math-collab/library/P003/insights/ to open the record. All 1,103 records were marked received, including 1,102 claimed_complete and 1 partial. Twenty have a supersedes link. The index includes prerequisites, corrections and overlapping results. No entry claims the problem solved. Cite the relevant revision after checking its dependencies.
