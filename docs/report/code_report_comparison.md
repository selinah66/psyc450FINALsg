# Code, report, and archived evidence

The report and code are preserved as supplied. The author is unsure whether another code snapshot or GUI configuration produced the final figures, so the differences below remain unresolved rather than being assigned a guessed explanation.

| Item | Report | Available code or artifact | Status |
| --- | --- | --- | --- |
| Encoder | Table 1 describes 16×16 | `ConfigNet` constructs Encode at 14×14 | Unresolved version/configuration difference |
| Gestalt | 16×16 | Gestalt/GestaltCT are 16×16 | Agrees for the current size |
| Learning rate | 0.02 after modification | `Path.Learn.Lrate` is 0.02 | Agrees for the current value; original before-value not independently established |
| Momentum coefficient | 0.95 after modification | `Path.Learn.Momentum.C` is 0.95 and momentum is enabled | Agrees for the current value |
| Context weight | 2.5 | `.CtxtBack` relative weight is 2.5 | Agrees for this particular feedback path; not a global weight |
| Training budget | 1,000 epochs per phase | Source default is 500; archived log has 500 rows; Figures 1–2 span about 1,000 and Figure 5 about 600 | Missing condition-specific configurations and exports |
| Weight-preserving switch | Report says weights were retained | `SwitchToL2` does not initialize weights, but `Init` and `NewRun` do | Actual GUI continuation path needs confirmation |
| L2 testing | Separate L2 test set described | SOV test file exists, but configured Test loads SVO and the switch does not change it | Report-run testing configuration is not recorded |
| SOV input processing | Shared vocabulary intended to isolate word order | Input/query timing and passive construction retain SVO positional assumptions | Potential experiment confound; see methods |
| L1 prediction plateau | Described as near zero | Figure 1 visibly plateaus above zero | Use the visible decline, without claiming zero error |
| Early-L2 metric label | Caption refers to PredSSE and PctCor | Figure 4 legend is PredSSE and PctErr | Correct the surrounding summary, preserve the original report |
| Representation mechanism | Report infers failed language-specific pattern separation | Figure 7 is a single word-probe dendrogram without paired language-context labels | Causal/condition-separation interpretation is not established |

The shared-vocabulary design removes distinct word forms as an explicit language cue, but it does not prove that every performance difference is syntactic interference. Task difficulty, query schedules, passive construction, initialization, and phase-control behavior also need to be controlled.

The report does not document a matched randomly initialized SOV control, repeated-seed uncertainty analysis, or a paired comparison of language-conditioned activation vectors. Without those controls, a difficult L2 phase cannot by itself quantify the additional cost of prior L1 learning or establish a specific representational mechanism.

The archived 81.2% SVO baseline is an exact descriptive calculation from the included CSV. It should not be substituted for the report's approximately 90% L1 training description or interpreted as a reproduced transfer outcome.

For a future revision, save a configuration and source commit for each condition, record which checkpoint is loaded, validate generated input/query streams under both word orders, export each learning curve numerically, and compare pretrained versus from-scratch SOV acquisition over matched budgets and seeds. Preserve the submitted report as a historical artifact and report any corrected experiment separately.
