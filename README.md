# The Cost of Stability

## SVO-to-SOV Transfer in a Sentence Gestalt Model

**Selina Wai Yan Hui · PSYC450: Neural Network Models of Social and Cognitive Processes · USC · December 2025**

A final-project adaptation of a Sentence Gestalt model exploring how prior subject–verb–object (SVO) learning affects adaptation to subject–object–verb (SOV) input. The two artificial-language conditions share vocabulary, allowing the project to examine learning under a change in word order.

[Final report (Word)](docs/report/final_report.docx) · [Report figures and findings](docs/report/README.md) · [Methods](docs/methods.md) · [Run instructions](docs/running.md) · [Attribution](ATTRIBUTION.md)

## Project at a glance

| Item | Description |
| --- | --- |
| Research question | How does an SVO-trained network respond when exposed to SOV input? |
| Framework | Course/template Sentence Gestalt simulation using Go, Emergent/DeepLeabra, and Cogent Core |
| Tasks | Next-word prediction and semantic role–filler queries during sentence processing |
| Reported design | Sequential SVO training followed by SOV training without intentionally resetting weights |
| Reported training budget | 1,000 epochs per phase; the exact code/configuration used for those runs is not established |
| Included evidence | Final report, seven original report figures, an archived 500-row training log, a 117-query SVO baseline export, and two weight files |

The English-like and Japanese-like conditions are simplified word-order analogues, not full natural-language models. The source also uses a Latin/SOV comment; the implemented contrast is between artificial SVO and SOV grammars.

## My contribution

I adapted a supplied Sentence Gestalt template for a sequential SVO-to-SOV learning project, explored model and training settings, analyzed learning curves and role-assignment errors, and interpreted word-probe representations in the final report. The project includes paired grammars and a GUI training-environment switch. The underlying network architecture, learning framework, GUI infrastructure, and generated code come from the supplied model and upstream developers; see [attribution](ATTRIBUTION.md).

## Findings described in the final report

- **SVO learning:** prediction error decreased and role/filler correctness increased during the initial training phase.
- **Response to changed word order:** early SOV exposure showed high error followed by adaptation over training.
- **Residual difficulty:** the reported SOV test plot contains substantial role/filler errors after training.
- **Representational exploration:** a word-probe dendrogram was used to discuss the organization of Gestalt activations.

![Training curves labeled as L2 acquisition in the final report](docs/figures/report_figure_05.png)

*Original report Figure 5, extracted without changing the image. The plot displays PctErr and PredSSE over a window extending to approximately epoch 600. It is a historical screenshot, not a newly reproduced run. See the [figure guide](docs/report/README.md) for the report's interpretation and evidence limits.*

These exploratory observations motivate questions about prior-learning effects. They do not isolate the effect of SVO pretraining from the inherent difficulty of the SOV task: no matched SOV-from-scratch control or repeated-seed comparison is documented in the supplied report. The word-probe plot also does not independently establish a causal mechanism or an absence of language-specific representations.

## Code and report versions

The final report is preserved as submitted. Some reported settings and figure descriptions differ from the available source and logs—for example, a 16×16 encoder in the report versus 14×14 in the source, and 1,000 epochs per phase versus a 500-epoch source default and 500-row archived log. The author could not confirm whether another code version or GUI configuration produced the report figures.

The code also retains an SVO-oriented query schedule, and its L2 switch leaves testing on SVO unless changed separately. These details need reconciliation before claiming that this checkout exactly reproduces the report. See the [code/report comparison](docs/report/code_report_comparison.md).

## Repository guide

| Location | Contents |
| --- | --- |
| `sg/` | Go model, environments, vocabulary, paired grammars, probes, embedded default weights, and [code guide](sg/CODE_GUIDE.md) |
| `docs/report/` | Original final report, figure guide, and code/report comparison |
| `docs/figures/` | All seven report images, extracted unchanged |
| `results/raw/` | Original archived training/test logs |
| `results/checkpoints/` | Additional saved SVO weights |
| `analysis/summarize_baseline.py` | Recomputes descriptive summaries of the archived SVO test CSV |
| `results/derived/` | Baseline summary CSV/JSON and plot |
| `docs/upstream/` | Original template model documentation |
| `go.mod`, `go.sum` | Original module identity and pinned dependencies |

## Archived baseline, separate from report findings

The saved SVO test CSV contains 117 role/filler queries across 13 sentence-type labels. Its recorded Err flags give:

| Query group | Correct / total | Correct proportion |
| --- | ---: | ---: |
| All queries | 95 / 117 | 81.2% |
| Current queries | 60 / 65 | 92.3% |
| Review queries | 35 / 52 | 67.3% |

These counts summarize the archived CSV only. They are not the report's approximately 90% L1 training claim or a new SVO-to-SOV transfer score. Queries within sentences are not independent samples; checkpoint and run correspondence with the report figures is unverified. See [results provenance](results/README.md).

## Run and inspect

With a compatible Go/Cogent Core GUI environment, launch from the code directory:

```bash
cd sg
go run .
```

The grammar files are read using relative paths. GUI execution and training were not verified during reorganization. See [run instructions](docs/running.md) for dependency and phase-switch details.

To reproduce the archived baseline summary without Go or third-party Python libraries, run from the repository root:

```bash
python3 analysis/summarize_baseline.py
```

To regenerate its descriptive plot:

```bash
python3 -m pip install -r analysis/requirements.txt
python3 analysis/summarize_baseline.py --plot
```

## Provenance

The original report, figures, source copyright notices, BSD 3-Clause license, grammar files, weight files, and logs are preserved. The only model-source change during organization removes an unmatched PNG embedding pattern; no learning rules or experimental results were changed. Inherited upstream deployment files are excluded from this organized copy.
