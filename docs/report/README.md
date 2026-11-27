# Final report and figure guide

**The Cost of Stability: A Connectionist Model of Cross-Linguistic Influence in Sequential Bilingualism**  
Selina Wai Yan Hui · PSYC450 · University of Southern California · December 13, 2025

[Original final report (Word)](final_report.docx) · [Code/report comparison](code_report_comparison.md)

The original document is preserved unchanged. Seven inline images were extracted in document order without resizing, cropping, or altering their contents. The descriptions below distinguish the submitted narrative from observations supported directly by the figures and available files.

## Reported protocol

The report describes 1,000 epochs of SVO training, a GUI switch to SOV without resetting weights, and 1,000 epochs of SOV training. It describes L1/L2 testing and a Gestalt activation cluster analysis. Those protocol details are reported historical settings; an exact code/configuration record for the report runs is not available.

## Figure inventory

| Figure | Report label | What can be stated from the supplied evidence |
| --- | --- | --- |
| 1 | L1 prediction SSE over training | The displayed error falls markedly and plateaus above zero; the text's near-zero description is not supported by the visible scale |
| 2 | L1 proportion correct | Correctness rises and remains variable; an approximately 90% claim is a report-level approximation rather than a stable exported estimate |
| 3 | L1 test errors | A binary-error trial plot; a matching checkpoint/log identity has not been established |
| 4 | Initial L2 exposure | The legend shows PctErr and PredSSE, despite the caption referring to PctCor; errors are high at the start and decrease over the displayed approximately 30 epochs |
| 5 | Longer L2 acquisition | Both plotted errors decrease but remain nonzero; the shown window reaches approximately epoch 600, not a complete 1,000-epoch export |
| 6 | L2 test errors | A trial-error plot labeled as L2 by the report; the matching SOV test CSV/configuration is not included |
| 7 | Gestalt representations after L2 learning | A word-probe dendrogram without paired L1/L2 condition labels; it does not directly test language-specific pattern separation |

## Figure 1 — Reported L1 prediction error

![Report Figure 1](../figures/report_figure_01.png)

The graph spans approximately 1,000 epochs. PredSSE decreases strongly but visibly remains above zero. No exact asymptotic value is estimated here from pixels.

## Figure 2 — Reported L1 correctness

![Report Figure 2](../figures/report_figure_02.png)

PctCor increases, with substantial late-epoch variability. Do not equate this screenshot with the archived test CSV's 95/117 correct queries: the observation sets and provenance are different.

## Figure 3 — Reported L1 test errors

![Report Figure 3](../figures/report_figure_03.png)

Dense overlapping trial labels limit visual inspection. The separate archived CSV can be summarized exactly, but it has not been matched to this image and should not be treated as its verified underlying data.

## Figure 4 — Reported early L2 exposure

![Report Figure 4](../figures/report_figure_04.png)

The displayed curves are error fraction and prediction SSE. High initial errors followed by decline are consistent with adaptation to a changed task, but the plot lacks a matched unpretrained-SOV control and does not isolate an additional cost caused by prior SVO learning. The displayed window alone also does not verify that the intended weights were retained at the phase transition.

## Figure 5 — Reported L2 learning curve

![Report Figure 5](../figures/report_figure_05.png)

The plot shows approximately 600 epochs with residual, fluctuating errors. Preserve the distinction between the report's stated total training budget and this displayed window. An exact final average or significance comparison requires the associated numeric export and run records.

## Figure 6 — Reported L2 testing

![Report Figure 6](../figures/report_figure_06.png)

The image contains many error bars. A precise error rate, systematic SVO-bias classification, or matched L1/L2 comparison should be calculated from the original query/target/response export, not inferred from the density of bars.

## Figure 7 — Word-probe clustering

![Report Figure 7](../figures/report_figure_07.png)

The leaves contain word labels, including nouns, verbs, and function words. They do not provide two labeled observations for each word under SVO versus SOV sentence context. The plot can support descriptive discussion of representation structure, but it does not by itself show that L1 and L2 fail to separate or establish the cause of behavioral errors. That stronger claim would require condition-specific activation records and a suitable comparison.

## Interpretation for the portfolio

The project demonstrates adaptation of a cognitive model, manipulation of an artificial grammar, analysis of learning behavior, and consideration of representational explanations. A supported summary is: the report describes improved SVO performance, high errors on initial SOV exposure, subsequent adaptation, and residual test difficulty. Negative-transfer and attractor-mechanism claims remain hypotheses to test with matched controls, aligned implementations, repeated runs, and condition-specific representations.
