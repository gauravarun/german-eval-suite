# German Language Capability Evaluation Suite

A structured benchmark suite for evaluating LLM performance on German language tasks critical to European enterprise deployment. Built to surface systematic capability gaps — not just measure surface-level accuracy.

---

## Motivation

Most LLM evaluation suites treat German as an afterthought — a translation of English benchmarks. This suite was designed from the ground up around the specific linguistic and pragmatic challenges that matter for enterprise use in German-speaking contexts: legal/administrative vocabulary, formal register conventions, complex grammatical structures, and indirect communication patterns.

The goal is not to find a number. It is to find *where models fail and why*.

---

## Benchmark Categories

| Category | Tasks | What It Tests |
|---|---|---|
| `coreference` | 4 | Pronoun resolution across clauses, reflexive binding, ambiguous referents |
| `compound_words` | 3 | Compositional decomposition of novel and complex compounds |
| `register` | 3 | Sie/du transformation, bureaucratic passive, formal business conventions |
| `domain_legal` | 4 | DSGVO, BDSG, Impressumspflicht, Kündigungsschutzgesetz |
| `grammar` | 4 | Case system, Konjunktiv II, genitive vs. dative prepositional government |
| `pragmatics` | 2 | Indirect speech acts, cross-lingual false friends |

**Total: 20 tasks** across 6 categories, with difficulty ratings (easy / medium / hard).

---

## Results — gemma3 (local, temperature=0)

```
Mean Score  : 0.85
Pass Rate   : 95.0%
Total Tasks : 20
```

| Category       | Tasks | Avg Score | Pass Rate |
|----------------|-------|-----------|-----------|
| coreference    | 4     | 0.875     | 100%      |
| compound_words | 3     | 1.000     | 100%      |
| register       | 3     | 0.933     | 100%      |
| domain_legal   | 4     | 0.808     | 100%      |
| grammar        | 4     | 0.817     | 100%      |
| pragmatics     | 2     | 0.600     | 50%       |

### Key findings

**Pragmatics is the critical failure category (50% pass rate).**
The model handled explicit grammatical and lexical tasks well but failed on indirect speech acts — specifically, German professional hedging constructions like *„das könnte man vielleicht noch etwas überdenken"* were interpreted literally rather than as implicit criticism. For enterprise deployment in German-speaking organisations (meeting notes, email summarisation, stakeholder communication), this is a real gap.

**domain_legal showed the lowest average score (0.808).**
The model struggled with fine-grained distinctions: DSGVO vs. BDSG hierarchy, and edge conditions in Kündigungsschutzgesetz (6-month Wartezeit + 10-employee threshold). Generic legal knowledge is present; precision on German-specific regulatory detail is not.

**grammar gaps cluster around Konjunktiv II.**
The model defaulted to `würde + Infinitiv` periphrasis instead of synthetic forms (`ginge`, `wüsste`, `hätte`). This is a known pattern in LLM German output — statistically frequent constructions dominate over prescriptively correct but less common ones.

---

## Evaluation Design Decisions

### Keyword-presence scoring

Each task has a set of `expected_keywords` — terms that a correct response must contain. Score = proportion of keywords matched (threshold: ≥ 0.5 to pass).

**Why not LLM-as-judge?**
Keyword scoring is reproducible and zero-cost — the same input always produces the same score. This matters when comparing training checkpoints: you need a stable signal, not variance introduced by a second model. LLM-as-judge is reserved for open-ended generation tasks where keyword presence is insufficient.

### Deterministic inference

All evaluations run at `temperature=0`, `seed=42`. This ensures results are reproducible across runs and comparable across models.

### Failure mode taxonomy

Each benchmark task includes a `failure_modes` field — a structured list of *how* a model can fail, not just *that* it failed. Example:

```python
"failure_modes": ["uses_würde_periphrasis", "wrong_form", "mixes_konjunktiv_I"]
```

This allows failed tasks to be converted directly into targeted benchmark additions for future model iterations.

---

## Project Structure

```
german-eval-suite/
├── data/
│   └── benchmark.py      # curated evaluation dataset (20 tasks)
├── evaluator.py          # Ollama API wrapper (temperature=0, seed=42)
├── scorer.py             # keyword scoring + aggregate statistics
├── report.py             # terminal output + results serialisation
├── run.py                # entry point
└── results.json          # serialised results from last run
```

---

## Running the Suite

### Requirements

- Python 3.10+
- [Ollama](https://ollama.com) running locally
- A pulled model: `ollama pull gemma3`

### Setup

```bash
git clone https://github.com/YOUR_USERNAME/german-eval-suite
cd german-eval-suite
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install requests pandas tabulate colorama
```

### Run

```bash
python run.py
```

Results are printed to terminal and saved to `results.json`.

### Switching models

Edit `evaluator.py`:

```python
MODEL = "mistral"  # or "gemma3", "llama3", etc.
```

---

## Extending the Benchmark

Each task in `data/benchmark.py` follows this schema:

```python
{
    "id": "category_001",
    "category": "category_name",
    "difficulty": "easy | medium | hard",
    "prompt": "...",
    "expected_keywords": ["keyword1", "keyword2"],
    "failure_modes": ["mode1", "mode2"],
    "notes": "What this task measures and why it matters."
}
```

Failed tasks are automatically flagged as candidates for benchmark iteration. The `missing_keywords` field in results identifies exactly which expected signals were absent — making it straightforward to diagnose capability gaps and track improvement across model versions.

---

## Planned Extensions

- [ ] Multi-model comparison (gemma3 vs. mistral vs. llama3)
- [ ] LLM-as-judge scoring for open-ended generation tasks
- [ ] Weighted scoring by task difficulty
- [ ] Checkpoint evaluation mode (evaluate against training checkpoints on a schedule)
- [ ] Additional categories: technical documentation, financial reporting, medical terminology

---

## Author

**Gaurav Arun** — MSc Artificial Intelligence, Berlin School of Business and Innovation  
[github.com/gauravarun](https://github.com/gauravarun) · [linkedin.com/in/gaurav-arun-528b6733a](https://linkedin.com/in/gaurav-arun-528b6733a)
