# Mathematics · Esythium

Independent, AI-assisted work on the Collatz conjecture, reflected Liouville correlations, tensor subrank and synthetic arithmetic cohomology. The collection includes preprints, research drafts, reproducible computations and formal proof references.

**[Read the papers](https://esythium.github.io/math/)** · [Full catalog](CONTENTS.md) · [BibTeX](references.bib) · [Verification](lean/README.md) · [History](history.md)

For automated discovery, start with the [JSON index](https://esythium.github.io/math/papers.json) or its [raw mirror](https://raw.githubusercontent.com/Esythium/math/main/docs/papers.json). Each record includes the abstract, research question, result, scope, PDF checksum and versioned TeX links. Follow the [Atom feed](https://esythium.github.io/math/feed.atom) for manuscript revisions.

## Papers

The summaries describe claims in the linked versions. Please check assumptions and verification notes before using a result.

<!-- papers:start -->

### S01 · [Synthetic Arithmetic Riemann–Roch on Graphs and the Recovery of Cycle Traces](https://esythium.github.io/math/papers/S01/)

Esm · 27 Dec 2026 · Preprint · [PDF](preprints/S01/S01.pdf) · [TeX](preprints/S01/paper.tex) · [JSON](https://esythium.github.io/math/papers/S01/metadata.json)

**Which cycle traces can section lengths distinguish in synthetic arithmetic cohomology?** Unary observations recover sums of cycle traces on each vertex set. The paper counts the observations and edge restrictions needed to distinguish individual traces. The graph Riemann–Roch formula is due to He and Jian. Sections 3–4 give a componentwise proof using the cited frame and analytic inputs of OpenAI. Sections 5–6 address local realization, identifiability and exact observation counts. The script checks finite examples.

### T01 · [Tight Degenerations and the Minimum Asymptotic Subrank of Three-Tensors](https://esythium.github.io/math/papers/T01/)

Esm · 26 Dec 2026 · Preprint · [PDF](preprints/T01/T01.pdf) · [TeX](preprints/T01/paper.tex) · [JSON](https://esythium.github.io/math/papers/T01/metadata.json)

**What lower bound on asymptotic subrank follows from the minimum flattening rank?** Over every field, the minimum is 2√(r−1) for r ≥ 5 and 3.388285999080… for r = 4. The paper classifies the tensors attaining equality. Theorem 1.1 assumes that each of the three flattening ranks is at least r. Theorem 1.2 classifies minimizers after discarding unused dimensions. Corollary 1.3 gives the least value above three. The script checks numerical enclosures and finite inequalities.

### G03 · [A uniform gap between reflected Liouville values and completely multiplicative phases](https://esythium.github.io/math/papers/G03/)

Esm · 26 Dec 2026 · Research draft · [PDF](preprints/G03/G03.pdf) · [TeX](preprints/G03/paper.tex) · [JSON](https://esythium.github.io/math/papers/G03/metadata.json)

**How closely can a completely multiplicative phase match reflected Liouville values?** For every sufficiently large total, the normalized correlation stays uniformly below one in absolute value. All four ordered sign patterns occur with positive proportions. Theorem 1.1 and Corollary 1.2 concern the full interval. The phase can depend on the total. The argument uses the cited analytic inputs and gives no lower bound for prime pairs.

### C05 · [Additive energy and parity entropy of Collatz orbit segments](https://esythium.github.io/math/papers/C05/)

No byline · 13 Dec 2026 · Research draft · [PDF](preprints/C05/C05.pdf) · [TeX](preprints/C05/power.tex) · [JSON](https://esythium.github.io/math/papers/C05/metadata.json)

**What do additive energy and entropy reveal about the structure of a Collatz trajectory?** A weighted fourth moment bound saves a power for distinct consecutive states. A four-block argument separates parity entropy from logarithmic density. The statements also cover finite unions of complete positive cycles. The entropy argument uses the Subspace Theorem. Finiteness of the cycles remains open. This manuscript has no author byline. Cite it by title.

### C04 · [An Effective Discrepancy Bound for Positive Collatz Cycles](https://esythium.github.io/math/papers/C04/)

Esm · 12 Dec 2026 · Research draft · [PDF](preprints/C04/C04.pdf) · [TeX](preprints/C04/span.tex) · [JSON](https://esythium.github.io/math/papers/C04/metadata.json)

**How small can the discrepancy span of a nontrivial positive Collatz cycle be?** For primitive positive cycles avoiding 1, the discrepancy span exceeds log₂ 3 − 10^(−15000) at every period. The proof combines a recurrence, a Mahler measure bound and finite certificates. Larger spans and divergent trajectories remain open. The linked public PDF identifies the original version.

### C03 · [Every nontrivial positive integer Collatz cycle has at least 183 shortcut local minima](https://esythium.github.io/math/papers/C03/)

Esm · 10 Dec 2026 · Preprint · [PDF](preprints/C03/C03.pdf) · [TeX](preprints/C03/paper.tex) · [JSON](https://esythium.github.io/math/papers/C03/metadata.json)

**How many shortcut local minima must a nontrivial positive Collatz cycle have?** A census of step counts and seven windows rules out cycles with exactly 182 minima under the cited assumptions. Earlier exclusions then give the bound of 183. The proof uses external finite convergence, height and endpoint certificates. The subsequent evidence table reports 186 under additional inputs. That extension is separate from this PDF and the collection has no complete replay of the certificates.

### C02 · [How Many Integers Share a Counted Collatz Future?](https://esythium.github.io/math/papers/C02/)

Esm · 28 Nov 2026 · Research draft · [PDF](preprints/C02/C02.pdf) · [TeX](preprints/C02/manuscript.tex) · [JSON](https://esythium.github.io/math/papers/C02/metadata.json)

**How many integers share the same counted future under the Collatz map?** Two trajectories must meet at the same time after equally many odd steps. The paper bounds class sizes and counts the classes reaching a target by a fixed deadline. The uniform class-size bound uses quantitative two-adic synchronization. The matching lower bound for the class of one uses a pointwise stopping-time estimate. The fixed-deadline count is elementary.

### C01 · [A Logarithmic Endpoint Refinement of Collatz Orbit Sparsity](https://esythium.github.io/math/papers/C01/)

Esm · 12 Oct 2026 · Preprint · [PDF](preprints/C01/C01.pdf) · [TeX](preprints/C01/collatz_preprint.tex) · [JSON](https://esythium.github.io/math/papers/C01/metadata.json)

**How sparse can a Collatz orbit be in an interval of length X?** Counting odd-step layers gives a logarithmic gain in the interval bound for sets on which every iterate is injective. This restricts slow divergence. Theorem 2.2 concerns orbit sparsity and Corollary 5.2 gives a growth obstruction. Later work gives stronger asymptotic bounds. Cite the Zenodo paper and identify the separate Lean release when using the formalization.

<!-- papers:end -->

## Research records and stage drafts

Browse [research records](https://esythium.github.io/math/research/) or use the [machine-readable index](https://esythium.github.io/math/research/index.json) and its [raw mirror](https://raw.githubusercontent.com/Esythium/math/main/docs/research/index.json). This separate collection publishes AI-assisted research notes and stage drafts alongside the individually approved papers above. Each entry provides its statement, assumptions, basis, evidence, verification, limits and version history identifiers. Corrected and withdrawn records carry their current status.

### Recent records

<!-- research:start -->

- [固定深度保护率与受保护真源的三进读数](https://esythium.github.io/math/research/collatz/protected-source-depth-and-low-odd-weight/) · Research draft · Current · v1 · Collatz &#183; 三进低位 &#183; 保护盆地 &#183; 源高度 &#183; 逆树 &#183; 首达
- [保护门槛下的大盆地访客与尾常数变化](https://esythium.github.io/math/research/collatz/protected-basin-visitors-and-threshold-tails/) · Research draft · Current · v1 · Collatz &#183; 保护门槛 &#183; 同步性 &#183; 尾常数 &#183; 有限证书 &#183; 访客计数
- [指定奇偶前缀后的算术筛与反例三分](https://esythium.github.io/math/research/collatz/prefix-sieve-attractor-trichotomy/) · Research draft · Current · v1 · Collatz &#183; 三分判据 &#183; 吸引域密度 &#183; 奇偶前缀 &#183; 总奇重 &#183; 算术筛
- [固定有限枚源的首次全体相遇与完整合流树](https://esythium.github.io/math/research/collatz/finite-source-first-total-meeting/) · Research draft · Current · v1 · Collatz &#183; 合流树 &#183; 多源 &#183; 密度测度 &#183; 平方自由筛 &#183; 首次相遇
- [汇合类的全实频率衰减与指定加法和](https://esythium.github.io/math/research/collatz/confluence-class-moving-spectra/) · Research draft · Current · v1 · Collatz &#183; 双钟 &#183; 指定加法和 &#183; 汇合类 &#183; 频率估计 &#183; 首达标签
- [两枚粗糙起点的真相遇检验与多源识别](https://esythium.github.io/math/research/collatz/coarse-witness-first-meeting/) · Research draft · Current · v1 · Collatz &#183; 合流树 &#183; 多源 &#183; 粗糙数 &#183; 逃逸 &#183; 首次相遇
- [平衡格读数分离到达一&#12289;周期与逃逸](https://esythium.github.io/math/research/collatz/balanced-ticks-attractor-trichotomy/) · Research draft · Current · v1 · Collatz &#183; 圈分类 &#183; 平衡格 &#183; 日期窗 &#183; 自然密度 &#183; 逃逸轨道
- [真整数窗口与不精确前史的同余对&#12289;共同平移及断步下界](https://esythium.github.io/math/research/arithmetic-observations/collatz-exact-local-windows-and-inexact-history-pairs/) · Research draft · Current · v1 · Collatz &#183; arithmetic observations
- [Sparse Collatz preimages in individual residue classes&#44; including long binary prefixes](https://esythium.github.io/math/research/collatz/sparse-preimage-mixed-moduli/) · Research draft · Current · v1 · Collatz &#183; Fourier coefficients &#183; binary prefixes &#183; first hitting &#183; inverse tree &#183; uniform distribution
- [Power sums and the heaviest label at off&#45;centre cuts of sparse Collatz fibres](https://esythium.github.io/math/research/collatz/power-sums-at-off-centre-cuts/) · Research draft · Current · v1 · Collatz &#183; cut collision &#183; maximum atom &#183; power sums &#183; sparse inverse trees
- [Bounded path coupling and a Gumbel law for the largest local growth ratio before the first visit to 1](https://esythium.github.io/math/research/collatz/path-coupling-maximal-ratio/) · Research draft · Current · v1 · Collatz &#183; coupling &#183; extreme value &#183; first hitting &#183; inverse tree &#183; maximal segmental score
- [谷标签换边与周期分母类数下界](https://esythium.github.io/math/research/collatz/valley-switching-denominator-bounds/) · Research draft · Current · v1 · Collatz &#183; 分母类数 &#183; 换边计数 &#183; 有限真弧 &#183; 本原圈 &#183; 谷标签

<!-- research:end -->

## Computations and project records

- [G01 · Can low-order divisibility counts identify prime pairs?](computations/G01/README.md) Finite Goldbach witness and executable check.
- [G02 · Residue-class bias](lean/README.md) Conditional analytic tail and the remaining finite certification problem.
- [Goldbach contributions](catalog/Goldbach.md) · [Discussions](catalog/notes.md) · [Math Collab P003 snapshot](catalog/P003.json)

## Scope and citation

The manuscripts retain their original claims and assumptions. Inclusion records neither peer review nor independent mathematical validation. The Collatz and binary Goldbach conjectures remain open in this work.

Prefer the original publication or versioned software record. The bibliography covers the listed manuscripts. For C02, C05, G03, T01 and S01 it links to the original PDF revision in this repository. C05 has no printed author credit. Include the title, credited author, item ID, version and theorem or section. Report corrections against an exact revision.

The organization was inspired by [openai/math](https://github.com/openai/math). This project is independent of OpenAI. No collection-wide license has been assigned.

## Local checks

Run `python check.py` at the repository root on a clean checkout with Python 3.11. It checks the file manifest, relative Markdown links, local TeX inputs and indexed record IDs. For the finite Goldbach witness follow [G01](computations/G01/README.md). Run `python computations/T01/verify.py` for the optional numerical checks in [T01](preprints/T01/T01.pdf). Run `python computations/S01/verify.py` to check the finite differences and interpolation examples in [S01](preprints/S01/S01.pdf). After reviewing an intentional change, update the manifest with `python check.py --write`.

The [site builder](build_site.py) uses Python 3.11 and the standard library. For a new paper, commit its source and PDF first to obtain an immutable revision. Update [manuscript metadata](catalog/manuscripts.json), the bibliography, the catalog and the history. Use the manuscript date for the paper and the commit timestamp for its repository revision. Leave the authors list empty when the paper has no byline. Run `python build_site.py --write` followed by `python build_research.py --write` and review the generated README section and the files in `docs/` before refreshing the manifest. Run `python build_site.py` and `python build_research.py` to detect stale pages. GitHub Pages publishes `main/docs`. Publishing a catalog entry does not register a DOI.
