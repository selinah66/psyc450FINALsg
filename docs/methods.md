# Methods and implementation review

## Research objective

The author confirms that the final project asks whether SVO learning affects subsequent SOV learning. The files implement an exploratory extension of a supplied Sentence Gestalt/DeepLeabra model. The final report is included at `docs/report/final_report.docx`, with its original seven figures. This document distinguishes its reported experiment from the available source and machine-readable evidence.

## Architecture and task

`ConfigNet` creates Input (10 × 5), Role (9 × 1), Filler (11 × 5), deep Encode components (14 × 14 for the main encode layers), Decode (14 × 14), and Gestalt/GestaltCT components (16 × 16). EncodeP is reshaped to the Input shape. The shared vocabulary contains 50 input words, nine roles, and 55 filler labels including three extra labels.

The inherited model combines next-word prediction and semantic-role/filler questions with recurrent context and error-driven learning. It should be described as an adaptation of this model, not as a new implementation of the architecture or as a modern transformer language model.

## Grammar variants

`sg_rules_svo.txt` and `sg_rules_sov.txt` retain the same grammar structure but reorder the main Agent/Action/Patient productions. For example, a form corresponding to agent–verb–patient becomes agent–patient–verb. These are artificial-language conditions sharing vocabulary and semantic constraints, not a full contrast between English and Latin.

The two test files reorder their surface sequences too. However, the OnlineControl example also changes `soup` to `something` in the SOV file, so they are not strictly matched by word order alone. Review that lexical difference before attributing a test change solely to syntax.

## Phase switching

`ConfigEnv` creates `TrainL2` using `sg_rules_sov.txt`. `SwitchToL2` points the Train environment entry to it, initializes its sentence counters, and labels the run `L2_SOV_Phase`. It does not call the network's weight initializer inside that function.

This local function behavior is not a complete verification of GUI phase continuity. `Init` calls `ConfigEnv` and `NewRun`; `NewRun` calls `Net.InitWeights`. Starting a fresh initialization can restore the SVO setup and reset weights. `SwitchToL2` also leaves loop counters and the test environment unchanged. The GUI training stack's OnInit callback calls `Init`, so the exact control path used to continue learning needs testing in the working application.

## SOV input/query timing needs review

`SentSeqActive` uses the positional role sequence `Agent, Action, Patient`. With SOV text such as schoolgirl–koolaid–stirred, the second token is a Patient but is processed under the inherited Action current-query schedule; the verb arrives at the third position, where the inherited schedule labels a Patient current query. Filler targets still come from the grammar's semantic states, so this is not simply a reversal of target-label strings. It changes what information is available when a role is queried and how current versus review queries are interpreted.

`SentSeqPassive` also assumes that the Action is at position 1 and Patient at position 2 of the base sequence. Applying it directly to an SOV base sequence can put the verb in the position intended for the passive Patient. Both active question timing and passive construction therefore need order-aware handling before treating the implemented contrast as a clean change in surface word order.

These are observations from source inspection; the reorganization does not change the scientific input generator or regenerate historical results. Record the generated input/role/target stream under each condition and verify it against the intended experiment.

## Testing coverage

The configured test environment loads `sg_tests_svo.txt`. Clicking `Switch to L2` does not select `sg_tests_sov.txt`. Continued SVO testing could be useful for retention, but it does not by itself measure SOV acquisition. The report describes separate SOV testing, but the exact test-setting change used for those figures is not recorded in this source snapshot. The existing SOV test file alone does not reconstruct that configuration.

## Existing results and reproducibility

The supplied training log contains 500 rows. The saved SVO baseline has 117 queries across 13 sentence-type labels. Its recorded errors yield 95 correct overall, 60/65 current-query correct, and 35/52 review-query correct. See [results](../results/README.md) for provenance and denominator details.

The final report now supplies screenshots labeled as L1 learning, early L2 exposure, longer L2 learning, L1/L2 testing, and word-probe clustering. It describes 1,000 epochs per phase, initial L2 errors, subsequent adaptation, and residual test errors. The exact raw exports, code/configuration used for the report figures, matched scratch-SOV control, and repeated-seed comparison are not supplied. The author is unsure which code/configuration differences explain the discrepancies. Therefore, these remain reported exploratory observations rather than a reproduced or causally isolated negative-transfer effect. See [report figures](report/README.md) and the [code/report comparison](report/code_report_comparison.md).

The reorganization includes the unmodified report, unchanged extracted figure images, and a baseline summarizer with a descriptive figure generated from the existing CSV. It does not retrain the network, perform hypothesis tests, or introduce a validated model-performance claim. GUI execution and Go compilation were not available in the editing environment.
