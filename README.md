# Project 09 — LLMs as privacy attackers and as anonymisers (SynthPAI)

*Privacy-Preserving NLP · Université Paris Cité · project in pairs · ≈ 10 hours*

**Links to the course.** Session 3 (attribute inference by LLMs, Staab et al. 2024; LLM-based anonymisation, Staab et al. 2025); Session 2 (text anonymisation); Session 1 (inference risk).

**Compute.** CPU + an LLM (local Ollama 7–8B or API). Ollama uses an available GPU automatically and falls back to CPU when no supported GPU is present; no GPU check is required.

**Notebook.** `p09-synthpai-llm-inference.ipynb` (baseline + tasks + report questions).

## Local setup (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# 如果 PyPI 直连较慢，可追加：-i https://pypi.tuna.tsinghua.edu.cn/simple
curl -fsSL https://ollama.com/install.sh | sh   # macOS: installs the Ollama app
ollama pull llama3.1:8b
```

The notebook starts Ollama if needed and does not require a GPU. If you use another model, set `LLM_MODEL` before launching Jupyter:

```bash
export LLM_MODEL="llama3.1:8b"        # or qwen2.5:7b, etc.
export OLLAMA_HOST="http://localhost:11434"
jupyter lab
```

## Context

Staab et al. (2024) showed that current LLMs infer personal attributes (location, age, income, occupation…) from innocuous Reddit comments with near-human accuracy, at a tiny fraction of the cost. In follow-up work (2025) they showed that *adversarial* anonymisation, where an LLM rewrites the text using feedback from an LLM attacker, protects better than classical PII anonymisers. Real data for such experiments cannot be shared; SynthPAI provides human-verified synthetic comments in its place.

## Research question

How much better than a classical classifier is an LLM attacker, and which anonymiser (rule-based, one-shot LLM, adversarial LLM loop) best reduces inference while preserving meaning?

## Dataset

**SynthPAI** (Yukhymenko, Staab, Vero & Vechev, NeurIPS 2024 Datasets & Benchmarks): 7,823 synthetic comments in 103 threads by 300 LLM agents with synthetic profiles (age, sex, location, place of birth, education, occupation, income level, relationship status), with human labels of what is inferable. Link: <https://huggingface.co/datasets/RobinSta/SynthPAI> (`synthpai.jsonl`); code <https://github.com/eth-sri/SynthPAI>. Licence: CC BY-NC-SA 4.0.

Put the files under `data/` next to the notebook, or set the environment variable `PRIVNLP_DATA` to your data folder. If the files are missing, the notebook runs on a small synthetic stand-in with the same schema (`SMOKE_TEST = True`), which only shows that the code runs. All reported results must come from the real data.

## What the baseline does

Comments grouped per author. A TF-IDF + logistic regression baseline with cross-validation by author. An LLM attacker with a Staab-style prompt (step-by-step reasoning, then a JSON guess) and simplified scoring. Two anonymisers: rule-based masking and a one-shot LLM rewrite, compared on attacker accuracy and a crude utility measure. The LLM backend is pluggable: Ollama (local), any OpenAI-compatible API, or a mock for testing.

## Your tasks

- **Core:** the full attribute set with a real model, compared with the classical baseline.
- **Core:** the adversarial anonymisation loop (1–3 rounds) and its privacy/utility curve.
- **Core:** better utility measures (LLM judge, survival of non-attribute content).
- **Improvement:** model size vs attack strength.
- **Improvement:** a typology of the clues used by the attacker.
- **Stretch:** DP-based rewriting compared with the LLM anonymiser.

Core tasks are required. Then choose at least one improvement task. The notebook gives a skeleton cell for each task and more detail on what is expected.

## Questions to answer in the report

1. Why is SynthPAI synthetic, and what does this choice gain and lose for research on attribute inference?
2. Why does PII masking (rule-based) leave most inferable attributes intact? Give examples from your runs.
3. The adversarial anonymiser uses the attacker itself. What guarantee does this give, and against which attackers does it not?
4. Is sending real users' comments to a third-party LLM API for anonymisation compatible with GDPR? Discuss processor/controller roles and data minimisation; compare with a local model.

## Suggested 10-hour plan

| Hours | Step |
|---|---|
| 1 | Download the data, run the baseline end to end on the real data, read the two main references |
| 4 | Core tasks (all of them) |
| 3 | One or two improvement tasks (stretch tasks only if time allows) |
| 2 | Report, figures, clean notebook, slides |

## Deliverables

1. The notebook executed on the real data, with your code for the tasks.
2. A report of at most 4 pages (PDF): problem, method, results (tables and figures), answers to the questions, limits, and who did what.
3. A 10-minute presentation (5–6 slides).

**Grading:** experimental correctness and rigour 40 %, analysis and privacy reasoning 40 %, clarity of report and code 20 %.

## Pitfalls and data ethics

LLM outputs vary: fix the temperature at 0, cache the answers to disk, and report the model name and version. A 7–8B local model takes seconds per profile. Budget your time and start with 50 authors.

## References

- R. Staab, M. Vero, M. Balunović, M. Vechev (2024). Beyond memorization: violating privacy via inference with large language models. *ICLR*.
- H. Yukhymenko, R. Staab, M. Vero, M. Vechev (2024). A synthetic dataset for personal attribute inference. *NeurIPS Datasets & Benchmarks*.
- R. Staab, M. Vero, M. Balunović, M. Vechev (2025). Language models are advanced anonymizers. *ICLR*.
