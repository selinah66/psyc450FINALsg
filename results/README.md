# Included experimental evidence

| File | Contents | Provenance limit |
| --- | --- | --- |
| `raw/train_epc_log.tsv` | 500 logged training epochs, run 0, epochs 0–499 | No phase column, seed record, or unambiguous SVO/SOV condition label |
| `raw/svo_test_baseline_trialplotdata.csv` | 117 test queries, run/epoch 0/0, 13 sentence-type labels | Filename labels it an SVO baseline; loaded checkpoint is not identified |
| `checkpoints/svo_trained.wts` | Saved JSON network weights, network name SG, nine layers | Filename indicates SVO training; exact training/log relationship is not recorded |
| `../sg/trained.wts.gz` | Embedded gzip-compressed JSON weights, network name SentGestalt, nine layers | Existing toolbar loads this file; it is a distinct checkpoint from svo_trained.wts |
| `derived/` | CSV/JSON/PNG descriptions recomputed from the archived SVO test export | No new simulation or transfer evaluation |

The two weight files are not interchangeable provenance records merely because they contain the same layer names. The supplied files do not establish which weights generated the baseline CSV or correspond to the final training-log row.

The training log's final recorded `FillPctCor` is 0.8043. This is a logged training-epoch statistic and is not the same measure or observation set as the 95/117 correct baseline queries. No claim is made that the training log is exclusively SVO or SOV.

## Regenerate summaries

From the repository root:

```bash
python3 analysis/summarize_baseline.py
```

The standard-library analysis reads the recorded binary `Err` values. In the model source, `TrlErr` comes from `Filler.MSE(0.5)`, while the displayed response text lists units above 0.2 activation. Therefore, correctness is not computed by comparing the displayed Output and Filler strings.

Current/review categories come from the saved export's `Qtype` values. The overall summary includes start queries with a None target. Queries share sentences and run state; treating them as independent samples for a confidence interval would require additional justification.

For the optional plot, install `analysis/requirements.txt` and run with `--plot`. The checked environment used Python 3.12.14 and matplotlib 3.10.8; no fresh isolated installation was performed.

## Final-report findings are a separate evidence source

The [original final report](../docs/report/final_report.docx) and its [seven extracted figures](../docs/report/README.md) are now included. They describe sequential L1/L2 training, early L2 errors, adaptation, residual testing difficulty, and word-probe representations. These are historical reported observations, not values newly recomputed from the archived CSV.

The report's training budget and encoder size differ from the available code/log snapshot, and the raw numeric exports for its L2 figures are absent. No exact correspondence between report screenshots, the 500-row log, and the two checkpoint files has been established. See the [comparison](../docs/report/code_report_comparison.md).

For a stronger transfer claim, distinguish SVO-pretrained SOV learning from a matched randomly initialized SOV control, measure SOV acquisition separately from SVO retention, audit condition-specific input/query streams, and report variability across seeds. Those controls are not documented in the included report.
