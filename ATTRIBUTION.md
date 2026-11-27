# Attribution

## Upstream model and infrastructure

This coursework project is an adaptation of a supplied Sentence Gestalt simulation. The module identifies itself as `github.com/compcogneuro/sims/v2`, and source headers credit The Emergent Authors. The original BSD 3-Clause license is retained.

The original model explanation and references are preserved at [sentence_gestalt.md](docs/upstream/sentence_gestalt.md). They describe template/upstream behavior, not newly measured results from this final project. In particular, the original narrative's sample test outcomes should not be presented as student-run results without matching evidence.

The network architecture, core training algorithms, GUI, logging infrastructure, and generated metadata should be attributed to the supplied framework rather than represented as an independently developed neural-network library.

Upstream sources identified in the original materials:

- Computational Cognitive Neuroscience simulations: https://github.com/compcogneuro/sims
- Emergent: https://github.com/emer/emergent
- Leabra: https://github.com/emer/leabra
- Cogent Core: https://cogentcore.org/

## Final-project adaptation

Selina Hui identifies this as her PSYC450 final project and confirms that its main question concerns the effect of SVO training on subsequent SOV learning. She reports making most project-specific changes while starting from a template. The supplied code includes an extra SOV training environment, a weight-preserving switch function, paired grammar files, and test variants. The exact division of every line between the starting template and project changes has not been reconstructed.

The included final report, authored by Selina Wai Yan Hui and dated December 13, 2025, documents the intended protocol, parameter modifications, learning curves, testing, and word-probe analysis. Its seven figures are preserved in `docs/figures/`. The project README summarizes those materials separately from the archived CSV baseline and identifies unresolved code/report differences. The original report has not been rewritten.

## Organization and analysis additions

The project-focused front page, methods/run guides, result inventory, baseline summarizer, and derived baseline figure were added during repository organization. They summarize the supplied files without retraining or revising the scientific experiment.