# Code guide

The package-local README is preserved upstream model documentation and is embedded by the Go source. The student-project overview is in the [root README](../README.md).

| File | Purpose |
| --- | --- |
| `sg_finalproject.go` | Model, configuration, phase switch, loops, metrics, and GUI |
| `sg_env.go` | Grammar-generated sentence inputs and role/filler queries |
| `sg_probe_env.go` | Word-probe environment |
| `sg_words.go` | Shared word, role, filler, and ambiguity vocabularies |
| `typegen.go` | Generated GUI/type metadata; do not hand-edit |
| `sg_rules_svo.txt`, `sg_rules_sov.txt` | Training grammar variants |
| `sg_tests_svo.txt`, `sg_tests_sov.txt` | Handwritten test sentence variants |
| `sg_probes.txt` | Shared representation-probe sentences |
| `trained.wts.gz` | Embedded weights loaded by the existing toolbar button |

`ConfigEnv` constructs the training/test/probe environments and `TrainL2`. `SwitchToL2` changes the environment used for training. `SentSeqActive` and `SentSeqPassive` construct the timed inputs/queries and require review for SOV support. `Init` and `NewRun` reset model/run state; they should not be treated as weight-preserving phase switches.

The extra `svo_trained.wts` checkpoint is now under `results/checkpoints/`; no source reference to that filename was present, so its relocation does not alter the existing embedded checkpoint loader. The embedded checkpoint's relationship to the test export is not established.
