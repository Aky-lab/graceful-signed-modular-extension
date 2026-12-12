# A forced signed modular extension at a prescribed leaf parent

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Verifier](verify.py) · [Changelog](CHANGELOG.md)

From any ordinary graceful donor and any prescribed parent, one path determines the signed modular extension uniquely up to negation. For prime modulus the draft characterizes exactly which extensions return to an ordinary graceful labeling by affine transformation and folding.

## Reproduce

Run `python verify.py` with standard Python 3. Build with `pdflatex -halt-on-error paper.tex` twice. The verifier checks 43,669 donor/parent pairs through nine donor vertices, compares the sumset and dilation criteria on 2,926 prime-modulus transversals, and checks the marked six-vertex example.

## Status and provenance

Preprint from the Aky-lab graceful-tree project, directed by Akram Younso. The GTC research agent developed the argument. Codex prepared the manuscript and checked the proof and computations. The general statements have written proofs; the script provides finite checks. Independent specialist review and priority assessment are open.

The modular labeling is a classical ρ-labeling. The specific claims for priority review are the unique signing with prescribed absolute ranks and the prime affine-fold criterion. See [Rosa’s original paper](https://www.researchgate.net/publication/244474213_On_certain_valuations_of_the_vertices_of_a_graph)..

## Release v1.0

Added an exact rectification test for all odd moduli using cosets and the components at the folding center.

The manuscript and its TeX source are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

We welcome research support for access to models and computing resources. Contact [Akram Younso](mailto:AkramYounso@protonmail.com).
