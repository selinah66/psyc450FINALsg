# Running and reproducing the supplied artifacts

## Go model

Use the existing working coursework environment if available. The original `go.mod` declares Go 1.23.4 and pins Cogent Core, Emergent, and Leabra versions. These differ from the earlier SRN midterm's dependencies.

From the repository root, with compatible Go and native GUI/graphics dependencies installed:

```bash
go mod download
cd sg
go run .
```

Use the entire package rather than `go run sg_finalproject.go`, because the simulation also needs its environment, vocabulary, and generated type files. Run from `sg/`: several grammar calls use ordinary relative filenames rather than the embedded filesystem.

The original source embedded `*.png README.md` even though no PNG assets were supplied. This update changes that directive to embed `README.md` alone. It removes that specific unmatched-asset issue without changing model dynamics. Compilation and GUI launch still require local verification; this is not a claim that every dependency or API issue has been resolved.

## Phase and checkpoint handling

- The `Open Trained Wts` toolbar button loads `sg/trained.wts.gz` from embedded assets. It does not load `results/checkpoints/svo_trained.wts`.
- The standalone SVO checkpoint was moved out of the code folder because no code reference to its filename was found. Loading it requires the application's weight-file controls or a separately reviewed explicit loader.
- `Switch to L2` changes training to the SOV environment and preserves current weights inside that function. It does not change the SVO test setup or reset training-loop budgets.
- A new `Init` or `NewRun` initializes weights. The training stack's OnInit also calls `Init`; confirm a continuation path that does not undo the phase switch. No exact GUI continuation sequence is asserted here without runtime testing.
- The toolbar's README button still points to the upstream Sentence Gestalt documentation. Use the root README for this final project's purpose and the current `docs/methods.md` for SOV-specific issues.

Before interpreting a new transfer run, audit the emitted SVO and SOV input/role/filler streams, including passives, and decide whether a test measures SOV acquisition or SVO retention. These are scientific experiment settings, not changes made by reorganizing the repository.

## Summarize the saved baseline

From the repository root:

```bash
python3 analysis/summarize_baseline.py
```

This reads the archived CSV and rewrites two derived files: a summary JSON with source hash and a sentence-type summary CSV. It does not require Go, a GUI, or a trained model. With the supplied input, expected totals are 95/117, 60/65 current queries, and 35/52 review queries.

To regenerate the optional figure:

```bash
python3 -m pip install -r analysis/requirements.txt
python3 analysis/summarize_baseline.py --plot
```

Use `--input /path/to/export.csv --output-dir /path/to/output` for another export. The input requires Run, Epoch, Trial, SentType, Qtype, and binary Err columns. Run/epoch/trial keys must be nonempty and unique. Results aggregate across the rows supplied; inspect the run/epoch pairs in the JSON before treating an export as a single checkpoint evaluation.

The figure was generated with Python 3.12.14 and matplotlib 3.10.8. The non-plot analysis uses only the Python standard library. This does not establish the original experiment environment or a fresh dependency installation.

## Deployment files

The supplied custom domain `sims.compcogneuro.org`, root redirect page, and two GitHub workflow files were inherited from the upstream project. They are preserved under `docs/upstream/`, outside active workflow paths, rather than presented as a deployed student demo. The optional original build helper remains at `scripts/build_web.goal` and has not been run.

