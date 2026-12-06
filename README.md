# ÉTER — resonant neurons that hear machines before they fail

*Versión en español: [LEEME.md](LEEME.md)*

ÉTER is an open research lab by **Edwin Fernando López Tuberquia** (mechanical engineer, ten years in mining
maintenance, Antioquia, Colombia). The idea: instead of neurons that switch on and off, use neurons that **resonate**,
like strings. A signal enters, excites the field, the field moves, and that movement gives the answer.

The first target is the one I know best: **machines**. A machine sounds different before it fails.

## How this lab works (pre-registration)

Every experiment follows the same discipline:

1. **The rule is written and published before the code.** Question, models, controls, seeds, thresholds and verdicts.
2. An independent reviewer audits the rule (annex) **before** any result is seen.
3. The code is validated on a few seeds; **one** registered programming fix is allowed; no threshold changes.
4. The code is **frozen with sha256 hashes**, then the reserved exam seeds are opened, once.
5. The verdict is the one the rule gives. **Failures are published too.**

## Results so far (real data: MIMII industrial sounds, 16 machines; ÉTER-18 also DCASE 2021 unseen machines)

| Experiment | Question | Official verdict |
|---|---|---|
| ÉTER-16 | Can a learned coordinator pick the right "ear" per machine? (4 machines) | **Not executable**: too few machines to learn from. Exam not opened. |
| ÉTER-16b | Same, with all 16 MIMII machines at 6 dB | **None.** The coordinator was worse than always using the Transformer (−1.6 AUC, 95% CI −2.1 to −1.0). |
| ÉTER-17 | A bank of 32 learned, coupled oscillators **inside** a same-size Transformer | **None** (2 of 8 rules failed). But on the held-out exam the resonant Transformer beat the plain Transformer by **+2.8 AUC (95% CI 1.7 to 4.0)**, beat a wider Transformer of the same size (+2.9) and a placebo (+4.1); **+5.0 on the hardest machines**. It failed because one valve dropped 5.9 points (limit 5) and it cost 2.34× (limit 2×). Coupling and learning the oscillators did **not** help. |
| ÉTER-18 | Simpler and faster: 32 **uncoupled** oscillators computed exactly by FFT, with a gate that starts at 0; tested also on **machines never seen** (DCASE 2021 gearbox and ToyTrain) | **"Fast resonant memory that hears better (on MIMII)"**: rules 1–5 PASS. On MIMII (seeds 301–305) it beat the Transformer by **+3.0 AUC (95% CI 2.4 to 3.5)**, a wider Transformer of the same size by +3.2 (CI 2.4 to 4.0) and the placebo by +4.0; **+5.2 on the hard machines**; worst machine −4.3 (limit −5); cost 1.17× (limit 2×). **Rule 6 FAILED: on machines never seen (DCASE gearbox/ToyTrain) only +1.1 (CI −0.1 to 2.2).** Rule 7 failed too: frozen random oscillators did as well as learned ones (+0.2). |

Full rules and results: [`experimentos/`](experimentos/). Code: [`codigo/`](codigo/).

## Honest notes

- Resonant linear layers computed by convolution are related to state-space models (S4, LRU, LinOSS). ÉTER does not
  claim to invent that family; it tests, with reserved exams, placebos and unseen machines, whether a small physical
  resonant memory helps to hear faults.
- Results on public datasets are preliminary. MIMII seeds reshuffle the same clips, so the independent test of ÉTER-18
  is the unseen DCASE machines.
- The code of ÉTER-16b (`eter16b.py`, `correr16b.py`) ran on a cloud machine that was deleted; their sha256 hashes are
  in the results and the files will be added when recovered.
- Earlier experiments (1 to 15c: oscillators, string networks, a simulated workshop) also had pre-written rules; none of
  them is used as evidence here. They will be added under `archivo/`.

## Run ÉTER-18

```bash
python3 -m venv venv && source venv/bin/activate
pip install torch numpy scipy scikit-learn
cd codigo
python3 descargar_mimii16.py            # MIMII, 16 machines at 6 dB (reads only the chosen clips from Zenodo)
python3 descargar_dcase18.py --solo-revisar && python3 descargar_dcase18.py   # DCASE 2021, source domain only
python3 mels18.py --datos ~/lab_datos   # mel spectrograms + frozen manifests
python3 correr18.py pruebas             # exact-FFT, causality, stability and size checks; stops if any fails
python3 correr18.py calcular --conjunto A --semillas 0 1 && python3 correr18.py evaluar --semillas 0 1
```

## Data

This repository contains **no audio**. Scripts download the public datasets from Zenodo. See [DATOS.md](DATOS.md).

## Thanks

To the reviewer who audits every rule before the code ("el teatrero"). Experiments ran on cloud credits from
Microsoft for Startups (Azure) and Google Cloud. I used Claude (Anthropic) to help write code and translate.

## License

Code and documents: MIT ([LICENSE](LICENSE)). Datasets keep their own licenses ([DATOS.md](DATOS.md)).
