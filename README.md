# Mathematics · Esythium

An independent collection of AI-assisted research manuscripts, formal proof references and reproducible computations in number theory.

**[Browse the collection](CONTENTS.md)** · [BibTeX](references.bib) · [Verification](lean/README.md) · [History](history.md)

| Question | Start here |
| --- | --- |
| How sparse can a Collatz orbit be? | [C01 · Orbit sparsity](preprints/C01/C01.pdf) |
| How many integers share the same counted future? | [C02 · Synchronization](preprints/C02/C02.pdf) |
| What would a positive cycle have to look like? | [C03 · Minima](preprints/C03/C03.pdf) and [C04 · Discrepancy](preprints/C04/C04.pdf) |
| How much additive structure can a trajectory have? | [C05 · Energy and entropy](preprints/C05/C05.pdf) |
| Can low-order divisibility counts identify prime pairs? | [G01 · Finite witness](computations/G01/README.md) |
| How closely can a completely multiplicative phase match reflected Liouville values? | [G03 · Fixed-sum correlations](preprints/G03/G03.pdf) |

## Scope and citation

The manuscripts retain their original claims and assumptions. Inclusion records neither peer review nor independent mathematical validation. The Collatz and binary Goldbach conjectures remain open in this work.

Prefer the original publication or versioned software record. The bibliography covers all six manuscripts. For C02, C05 and G03 it links to the original PDF revision in this repository. C05 has no printed author credit. Include the title, credited author, item ID, version and theorem or section. Report corrections against an exact revision.

The organization was inspired by [openai/math](https://github.com/openai/math). This project is independent of OpenAI. No collection-wide license has been assigned.
 
## Local checks

Run `python check.py` at the repository root on a clean checkout with Python 3.11. It checks the file manifest, relative Markdown links, local TeX inputs and indexed record IDs. For the finite mathematical test follow [G01](computations/G01/README.md). After reviewing an intentional change, update the manifest with `python check.py --write`.
