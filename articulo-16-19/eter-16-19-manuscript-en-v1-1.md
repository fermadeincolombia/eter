# Resonant Memory Integrated into a Transformer for Industrial Anomalous Sound Detection: Observed Improvement on Known Machines and No Demonstrated Superiority on Unseen Machines

**Four pre-registered experimental stages of the ÉTER Laboratory (ÉTER-16/16b to ÉTER-19)**

Edwin Fernando López Tuberquia — ÉTER Laboratory / Repuestify S.A.S, Medellín, Colombia

*Version 1.1 (English) — December 15, 2026. Editorial revision of v1.0 (SHA-256 `d4b207d988e9bbf6eb234e5432d4a1d153c96f48948a0786613b9cf99ad61447`): terminology only, after the fidelity review; no number, table, reference or conclusion changed. Faithful translation of the Spanish version v0.3 (SHA-256 `31f7a36eee495a267d14b5d33af8cb394a489f1e8959fad6719ed00c74a6e4b9`, reviewed on December 15, 2026). Its text, without the internal editorial note, is deposited alongside as the companion Spanish version 1.0 (`eter-16-19-manuscript-es-v1-0.md`, SHA-256 `b7b0a77331b843fad5bad2769b88f3e6cf728e4b08013f58a9ada10fb9c73ef1`). Both are language versions of the same work; the translation adds no conclusions. All numbers come from the files published at github.com/fermadeincolombia/eter (folder `experimentos/`). No numerical value was changed after the test sets were opened.*

---

## Abstract

We tested whether a small resonant memory helps a Transformer detect machine faults from their sound. The memory consists of 32 uncoupled, second-order linear oscillators, computed exactly via FFT.

**Common method (ÉTER-17 to 19):** the memory was integrated into the Transformer, the learning objective was to predict the next frame of the mel spectrogram, and the prediction error was the anomaly signal. Earlier, ÉTER-16b had tested a different design: a coordinator that chose among separate detectors.

**Protocol:**
- each experiment followed a rule written and reviewed before any code;
- there were size controls (a Transformer with the same number of trainable parameters) and placebos;
- code was frozen with SHA-256 fingerprints and the reserved seeds were opened only once;
- in ÉTER-19, scores were sealed with a hash before the labels were read.

**Results:**
- **Known machines (MIMII, 16 units).** The resonant memory outperformed the equally sized Transformer, with confidence intervals excluding zero:
  - ÉTER-17: +2.8 AUC points (95% CI: 1.7 to 4.0);
  - ÉTER-18: +3.0 (95% CI: 2.4 to 3.5), with +5.2 on the difficult machines and at 1.17 times the cost.
- **Unseen machines.** Superiority was not demonstrated:
  - DCASE 2021 (ÉTER-18): +1.1 (CI: −0.1 to 2.2);
  - DCASE 2023, the decisive test of ÉTER-19: +0.21 (between-machine CI: −1.11 to +1.54).
  - On DCASE 2023, all models scored between 53.6 and 54.9 AUC, close to chance.
- **Fixed vs. learned oscillators.** Within an equivalence margin of ±1 point fixed before the test, training the oscillators gave no relevant improvement over keeping them fixed (90% CI: −0.01 to +0.62).
- **Sign of the differences.** Between ÉTER-17 and ÉTER-19 there were six descriptive comparisons of means between the resonant model and the comparable Transformer. All six estimated differences were non-negative. This pattern does not constitute cumulative evidence of superiority: the held-out tests are not independent and several intervals include zero.

We publish the negative result of ÉTER-19 in full.

---

## 1. Introduction

A machine sounds different before it fails. An experienced technician recognizes this because they know how *that* machine sounds when it is healthy. Unsupervised anomalous sound detection attempts the same: learn only from normal sounds and flag what deviates. This is the problem addressed by the DCASE Task 2 challenges and by the MIMII, MIMII DUE and ToyADMOS2 datasets [1–5].

The idea behind ÉTER comes from industrial maintenance. Instead of neurons that only switch on and off, it uses elements that **resonate**, like strings. The signal excites a medium, the medium stores the recent history in its vibration, and that vibration helps predict what comes next. Mathematically, each oscillator is a linear filter: its output is the convolution of the input with its impulse response.

This family is related to the linear state-space models used in deep learning: S4 [7], LRU [8] and especially LinOSS [9], which is built from forced harmonic oscillators. ÉTER does not reproduce those models and does not claim to have invented the family. Nor does it use their parameterizations or training methods: it employs a small bank of discrete second-order oscillators inside a one-block Transformer. What it does is test, with held-out tests, size controls, placebos and unseen machines, whether a small, physical resonant memory helps to listen for faults.

## 2. How the laboratory works

1. **The rule is written before the code.** It fixes the question, models, controls, seeds, thresholds and the exact wording of every possible verdict.
2. **Critical review before seeing results.** An artificial intelligence tool (ChatGPT, by OpenAI) provides a critical methodological review. Its observations are recorded in an annex to each rule. There was no independent human audit (§11).
3. **Validation with a few seeds**, which are not the test seeds. A single, logged programming correction is allowed. No threshold changes.
4. **Code is frozen with SHA-256 fingerprints**, and only then are the reserved seeds opened, once.
5. **The verdict is the one the rule states.** What fails is also published.

ÉTER-19 added one more lock. The scores of all models were sealed with SHA-256 (`cb616250…e169`, commit `bf29235`) before the label file was opened. An automated code audit verified that a single function could read the labels and that only the final evaluation step called it.

## 3. Architecture (R18, used since ÉTER-18)

- **Input:** 64-band mel frames from 16 kHz audio, with an FFT size of 1,024, hop of 512 (31.25 frames per second) and natural logarithm. A one-block Transformer (d = 64, 4 heads) predicts the next frame from 8 frames of context.
- **Resonant memory:** 32 independent oscillators, with s_j[t] = a_j s_j[t−1] + b_j s_j[t−2] + (E·m[t])_j, where a_j = 2 q_j cos f_j and b_j = −q_j². Since q_j < 0.98, each oscillator is stable by construction.
- **Exact FFT computation:** the output is the causal convolution with h_j[k] = q_j^k · sin((k+1) f_j) / sin f_j. In ÉTER-19 the kernel spans K = 311 frames (10 s). Tests confirm it: the result equals the step-by-step computation (error 5.9·10⁻⁸) and is causal (0.0).
- **Gate:** token(t) = m[t] + g ⊙ LayerNorm(proj(s[t])) + pos. The vector g has 64 values and starts at 0, so the model uses the memory only if it helps.
- **Budget:** to fit the resonant model into the same number of trainable parameters as the control Transformer (±10%), the inner layer of its Transformer is reduced (112 vs. 128).
- **Training:** 20 epochs, Adam with learning rate 1e-3, batches of 256 windows, CPU only.
- **Score (ÉTER-19, "fingerprint"):** with the model frozen, the mean μ and standard deviation σ of the per-band error are computed for each machine over 30 healthy clips. The score is S = mean of (e − μ)/σ; a higher value means more anomalous.
- **Orientation verified in the frozen code** (`eter19.puntaje`, `eter19.auc`, `examen19.etiquetas`). AUC is computed with label 1 for faults (MIMII) or anomalies (official DCASE file). There is no accidental inversion of the metric.

The Transformer sees 8 frames (0.25 s); the resonant memory integrates up to 10 s of history. This is revisited in §8.2.

## 4. Data and licenses

| Dataset | Use | Units |
|---|---|---|
| MIMII [1], 6 dB (fans, valves, pumps, slide rails) | Training and measurement on known machines | 16 |
| DCASE 2021 Task 2 [2]: gearbox (MIMII DUE [5]) and ToyTrain (ToyADMOS2 [4]), sections 00–02 | Unseen machines (ÉTER-18); replication in ÉTER-19 | 6 |
| DCASE 2023 Task 2 [3], evaluation set, section 00, source domain: Vacuum, ToyTank, ToyNscale, ToyDrone, bandsaw, grinder, shaker | **Decisive external test of ÉTER-19** | 7 |

Licenses:

| Dataset | License | Source |
|---|---|---|
| MIMII | CC BY 4.0 | Zenodo record 3384388 and NYU archive (DCASE 2019) |
| MIMII DUE | CC BY-NC-SA 4.0 | Zenodo record 4740355 |
| ToyADMOS2 | authors' own license (LICENSE.pdf) | Zenodo record 4580270 |
| DCASE 2023 Task 2 | CC BY 4.0 in the Zenodo metadata and CC BY-NC-SA on the challenge page | the more restrictive one is applied |

- The DCASE 2023 discrepancy has not been legally resolved. The URL, access date and statement of each source are kept.
- Audio is not redistributed. Manifests with the SHA-256 of every file and the download scripts are published.
- The MIT license of the repository covers the laboratory's code and documents, not the datasets.
- Use is for research only.

## 5. Experiments and results

### ÉTER-16 and 16b: choosing the detector from outside
A coordinator had to choose, for each machine, among three detectors: Gaussian (A), Transformer (C), and a bank of 64 random resonators with a linear head (K).
- **ÉTER-16 was not executed.** Validation showed that, with four machines, the coordinator had no sufficient basis for learning. The test set was not opened.
- **ÉTER-16b** (16 machines, seeds 101–105): the coordinator was worse than always using the Transformer (−1.6 AUC, CI −2.1 to −1.0). Verdict: NONE.
- **The resonator bank K:** in the evaluated configuration, used as a standalone detector, it did not outperform the Transformer (77.9 vs. 82.5 on average) and fell below chance on one valve (AUC ≈ 21 in validation).
- **What came next:** this result motivated investigating resonant memory as a component integrated into a higher-capacity architecture. It does not show that every standalone resonant detector is useless.

### ÉTER-17: oscillators inside the Transformer — verdict NONE
32 coupled, learned oscillators inside an equally sized Transformer. Held-out test with seeds 201–205.

| Comparison | AUC difference | 95% CI | Rule |
|---|---|---|---|
| R − Transformer | +2.8 | 1.7 to 4.0 | pass |
| R − wide Transformer (same size) | +2.9 | 2.2 to 3.5 | pass |
| R − placebo | +4.1 | 3.2 to 4.9 | pass |
| R − frozen | +0.6 | −0.7 to 1.9 | fail |
| R − uncoupled | −0.4 | −1.9 to 1.0 | fail |

- The gain is concentrated on the difficult machines: +5.0 (0.0 on the easy ones).
- **The verdict was NONE** because of two rules written in advance: one valve (valve_id_02) dropped 5.9 points (the limit was 5) and the cost was 2.34 times that of the Transformer (the limit was 2).
- **Transparency note:** the test set was opened before the methodological review was finished because the compute credit was about to expire. No line of code and no threshold was changed.

### ÉTER-18: uncoupled, via FFT, with a gate
Held-out test with seeds 301–305, sets A (MIMII) and B (DCASE 2021) at the same time.

| # | Rule | Result | Pass? |
|---|---|---|---|
| 1 | MIMII: R18 − Transformer ≥ +2, 95% CI excludes zero | +3.0 [2.4 ; 3.5] | yes |
| 2 | MIMII: R18 − wide Transformer ≥ +1.5 | +3.2 [2.4 ; 4.0] | yes |
| 3 | MIMII: R18 − placebo ≥ +2 | +4.0 [3.3 ; 4.7] | yes |
| 4 | No machine more than 5 points below | worst −4.3 (valve_id_02) | yes |
| 5 | Cost ≤ 2× | 1.17× | yes |
| 6 | **Unseen machines:** R18 − Transformer ≥ +1, 95% CI excludes zero | +1.1 [−0.1 ; 2.2] | **no** |
| 7 | Learning the oscillators ≥ +1 | +0.2 [−0.2 ; 0.5] | **no** |

- On MIMII, the gain lies in the difficult machines (+5.2). Valves id_00, 04 and 06 rise by 12 to 28 points.
- The gate offers some protection: without it, valve_id_02 would have dropped −5.6.

### ÉTER-19: per-machine fingerprint and external test — NEGATIVE result
- **Question:** with an "ear" learned only on MIMII and a fingerprint of 30 healthy sounds from each new machine, does a **fixed** resonant memory (F) listen better than a Transformer with the same number of trainable parameters (wide C)?
- **Controls:** an equally sized memory that **does not oscillate** (N), and the same memory computed on **another** clip (D-P).
- **Design:** 100 training runs (seeds 401–410, two oscillator draws).
- **Statistics:** the unit of analysis is the machine, with between-machine and per-seed CIs.
- **Testing order:** hypotheses are tested in a fixed order, H1 → H2 → H3.

| Rule (DCASE 2023, 7 machines) | Mean | 95% CI between machines | 95% CI across seeds | In favor | Result |
|---|---|---|---|---|---|
| R1: F − wide C | +0.21 | −1.11 to +1.54 | −0.47 to +0.89 | 4/7 | **FAIL** |
| R2: F − N (exploratory) | −0.62 | −2.91 to +1.66 | −1.44 to +0.20 | 3/7 | fail |
| R3: F − D-P (exploratory) | +0.42 | −0.82 to +1.66 | −0.24 to +1.07 | 4/7 | fail |
| R8: L − F (90% CI, ±1 margin) | +0.31 | −0.01 to +0.62 | — | 6/7 | **equivalent** |

| Mean AUC | F | L | N | D-P | C | wide C |
|---|---|---|---|---|---|---|
| A: MIMII (replication) | 85.5 | 85.3 | 82.7 | 81.4 | 81.2 | 81.2 |
| B: DCASE 2021 (replication) | 56.9 | 56.5 | 56.0 | 56.7 | 56.4 | 56.8 |
| C: DCASE 2023 (decisive) | 54.3 | 54.6 | 54.9 | 53.9 | 53.6 | 54.1 |

- **Cost (R5, pass):** median latency 7.63 ms for F, 7.15 ms for C and 7.37 ms for wide C; maximum 13.5, 12.9 and 13.6 ms. Same machine, 1 thread. **F was slightly slower than C**, within the limit.
- **Robustness to the oscillator draw (R6):** fails in both draws.

## 6. Descriptive synthesis of the six held-out tests

| Test | Dataset | Resonant − comparable Transformer | 95% CI | Statistical interpretation |
|---|---|---|---|---|
| ÉTER-17 | MIMII | +2.9 (vs. wide) | 2.2 to 3.5 | positive difference; CI excludes zero |
| ÉTER-18 | MIMII | +3.2 (vs. wide) | 2.4 to 4.0 | positive difference; CI excludes zero |
| ÉTER-18 | DCASE 2021 (unseen) | +1.1 (vs. C) | −0.1 to 2.2 | superiority not demonstrated |
| ÉTER-19 | MIMII (replication) | +4.3 (vs. wide) | −0.4 to 9.0 between machines; 3.0 to 5.6 across seeds | depends on the unit of analysis; with the machine as unit, the CI includes zero |
| ÉTER-19 | DCASE 2021 (replication) | +0.08 (vs. wide) | −3.1 to 3.3 | superiority not demonstrated |
| ÉTER-19 | DCASE 2023 (decisive) | +0.21 (vs. wide) | −1.11 to 1.54 | superiority not demonstrated |

*Note on the table:* the comparator is not the same in every row. Five rows compare against the wide Transformer (wide C), and the ÉTER-18 row on DCASE 2021 compares against the original Transformer (C), as fixed by that experiment's rule. The six magnitudes do not measure exactly the same contrast and should not be compared directly with one another.

In all six comparisons, the estimated mean differences were non-negative. This pattern does not constitute cumulative evidence of superiority, for three reasons:
- **The tests are not independent.** MIMII is reused and the design of each experiment grew out of the previous one. The table is a historical synthesis, not a test.
- **A CI that includes zero does not demonstrate equivalence.** The only equivalence demonstrated in this work, with a margin fixed in advance, is that of R8 (fixed vs. learned oscillators).
- **There were per-machine losses.** valve_id_02 dropped −5.9 in ÉTER-17 and −4.3 in ÉTER-18; ToyTrain_s00, −5.5 in ÉTER-19 (replication B). And ÉTER-16b's resonator bank K, used as a standalone detector, scored below the Transformer.

## 7. Discussion

**What was demonstrated:** on MIMII, with a held-out test and size and placebo controls, a small resonant memory inside a Transformer improves detection (+3.0 AUC in ÉTER-18), especially on the difficult machines, without harming any machine by more than 5 points and at 1.17 times the cost.

**Fixed and learned oscillators:** in ÉTER-19 they were equivalent within the pre-registered margin of ±1 AUC point. Under the evaluated conditions, learning their parameters gave no relevant improvement over fixing them. However, the experiments do not allow the advantage observed on MIMII to be conclusively attributed to the oscillatory character of the memory, as opposed to other properties of the temporal representation. On DCASE 2023, the non-oscillating memory (N) scored close to F (F − N = −0.62, no clear difference). Moreover, an uncoupled memory and a non-oscillating memory are distinct controls.

**What was not demonstrated:**
- that the advantage holds on unseen machines;
- that oscillation is the causal mechanism of the improvement;
- that it matters to compute the memory on the very sound being judged.

**Shared difficulty on DCASE 2023:** all models scored close to chance, with means between 53.6 and 54.9, which points to a generalization difficulty common to the architectures evaluated on that dataset.
- On Vacuum (≈ 37) and ToyTank (≈ 45), all models obtained AUC below 50.
- Under the scoring convention used (verified in the code, §3), this is compatible with an inversion of the ranking: in ranking terms, anomalous sounds tended to receive lower prediction errors than normal ones.
- The phenomenon suggests a limitation of the prediction-error-based scoring criterion. But these results do not allow the inversion to be attributed to the mel objective, nor do they rule out explanations related to the data (type of anomaly, recording conditions) or to the evaluation protocol.

**Limitations:**
- MIMII reshuffles the same clips across seeds.
- Independence at the level of the original recording could not be verified.
- The measured peak memory (≈ 674 MB) is that of the whole process, not of the model.
- The cost measurement is representative (one seed), not of all 100 runs.
- The methodological review was AI-assisted, without an independent human audit.

## 8. Future work

1. **ÉTER-21: predicting the representation instead of the signal.** It uses a JEPA-type objective [10, 11] while keeping the resonant memory. The decisive test will be on the same 7 DCASE 2023 machines, with the same files and partitions. It will be declared that this set was already used in ÉTER-19, and the new scores will be sealed before the labels are revealed. The unit of analysis is the machine.
2. **Efficiency with long contexts.** The resonant memory of ÉTER-19 integrates information from up to 311 frames (about 10 s), whereas the comparison Transformer uses 8 frames of context.
   - **The hypothesis:** a temporal memory based on causal convolution could provide a wider integration horizon without requiring the attention cost of a Transformer over an equivalent sequence. The cost of standard attention grows with the square of the sequence length [6, 8].
   - **What is not demonstrated:** that advantage. The resonant memory has not been compared with a Transformer processing the same 311 frames under equivalent conditions, and in the published measurement F was not faster than C.
   - **How it will be measured:** with its own protocol, equal task, pre-registered performance margin, model memory footprint, p50 and p95 latency, energy per inference and identical hardware.
3. **Score diagnostics.** Deliberately inverting the score on Vacuum and ToyTank, as an exploratory analysis with its own rule. It does not change the ÉTER-19 verdict and does not count as an official improvement.
4. **ÉTER-20: bearing vibration.** There are frozen rules for dataset eligibility and degradation stages (XJTU-SY). There will be no model code until the eligibility evidence is complete.

## 9. Availability

- **Repository:** github.com/fermadeincolombia/eter, with rules, review annexes, code, manifests, test logs and complete JSON outputs. A tagged version of the repository will be created for this article and archived on Zenodo.
- **Key fingerprints:**
  - ÉTER-19 rule: `e9bc79cf7c3e95643544dcd7056ad47d336146a6869acc81f2ce44214ce61b56`;
  - sealed scores: `cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169`;
  - ÉTER-19 freeze: `df922dc59706705092be8cf8a9a883ce1669e9344f1e7892d0017bf894ac24ee`;
  - ÉTER-18 freeze: `553e9037294f242bbfd10034792c65fd389844f42f2e03004cbab613c5ae0e8e`.
- **Commits:** 6d02214 (ÉTER-18 result), bf29235 (ÉTER-19 seal), e04ff16 and 5af55b7 (ÉTER-19 result).
- **Pending:** the ÉTER-16b code ran on a machine that has since been deleted; its SHA-256 fingerprints are in the result.

## 10. Contributions

E. F. López Tuberquia conceived the project and the resonant-memory hypothesis. He also decided the questions and criteria of each experiment, supervised their execution and is responsible for the content. The use of AI tools is declared in §11.

## 11. Declaration on the use of artificial intelligence tools

- **ChatGPT (OpenAI):** used for critical review of the methodology before each held-out test, analysis of the coherence of interpretations, identification of possible inconsistencies, and editorial review of this manuscript.
- **Claude (Anthropic):** used as an assistant to draft the rules, write and test the code for the experiments and the automated audits, extract figures from the published outputs, and draft this manuscript and its English translation.
- **Author's responsibility:** the scientific conception, experimental decisions, supervision of procedures, validation of results, and responsibility for the final content lie with the author.
- **Limits of AI use:** the tools' suggestions were considered critically. They were not treated as experimental evidence or as a substitute for independent verification. All figures come from the outputs of frozen code published in the repository; this states their provenance and does not mean that an AI tool verified them independently. The author is accountable for their correspondence with the records.

## 12. References (verified on December 15, 2026)

[1] H. Purohit, R. Tanabe, T. Ichige, T. Endo, Y. Nikaido, K. Suefusa, Y. Kawaguchi, "MIMII Dataset: Sound Dataset for Malfunctioning Industrial Machine Investigation and Inspection," in *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2019)*, pp. 209–213, 2019. arXiv:1909.09347.

[2] Y. Kawaguchi, K. Imoto, Y. Koizumi, N. Harada, D. Niizumi, K. Dohi, R. Tanabe, H. Purohit, T. Endo, "Description and Discussion on DCASE 2021 Challenge Task 2: Unsupervised Anomalous Sound Detection for Machine Condition Monitoring under Domain Shifted Conditions," in *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2021)*, 2021. arXiv:2106.04492.

[3] K. Dohi, K. Imoto, N. Harada, D. Niizumi, Y. Koizumi, T. Nishida, H. Purohit, R. Tanabe, T. Endo, Y. Kawaguchi, "Description and Discussion on DCASE 2023 Challenge Task 2: First-Shot Unsupervised Anomalous Sound Detection for Machine Condition Monitoring," in *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2023)*, 2023. arXiv:2305.07828.

[4] N. Harada, D. Niizumi, D. Takeuchi, Y. Ohishi, M. Yasuda, S. Saito, "ToyADMOS2: Another Dataset of Miniature-Machine Operating Sounds for Anomalous Sound Detection under Domain Shift Conditions," in *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2021)*, 2021. arXiv:2106.02369.

[5] R. Tanabe, H. Purohit, K. Dohi, T. Endo, Y. Nikaido, T. Nakamura, Y. Kawaguchi, "MIMII DUE: Sound Dataset for Malfunctioning Industrial Machine Investigation and Inspection with Domain Shifts due to Changes in Operational and Environmental Conditions," in *Proc. IEEE Workshop on Applications of Signal Processing to Audio and Acoustics (WASPAA)*, 2021. arXiv:2105.02702.

[6] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, I. Polosukhin, "Attention Is All You Need," in *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, pp. 5998–6008, 2017. arXiv:1706.03762.

[7] A. Gu, K. Goel, C. Ré, "Efficiently Modeling Long Sequences with Structured State Spaces," in *Proc. International Conference on Learning Representations (ICLR 2022)*, 2022. arXiv:2111.00396.

[8] A. Orvieto, S. L. Smith, A. Gu, A. Fernando, C. Gulcehre, R. Pascanu, S. De, "Resurrecting Recurrent Neural Networks for Long Sequences," in *Proc. 40th International Conference on Machine Learning (ICML 2023)*, PMLR 202, pp. 26670–26698, 2023. arXiv:2303.06349.

[9] T. K. Rusch, D. Rus, "Oscillatory State-Space Models," in *Proc. International Conference on Learning Representations (ICLR 2025)*, 2025. arXiv:2410.03943.

[10] Y. LeCun, "A Path Towards Autonomous Machine Intelligence," position paper, version 0.9.2, June 27, 2022. OpenReview: BZ5a1r-kVsf.

[11] M. Assran, Q. Duval, I. Misra, P. Bojanowski, P. Vincent, M. Rabbat, Y. LeCun, N. Ballas, "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture," in *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2023)*, pp. 15619–15629, 2023. arXiv:2301.08243.