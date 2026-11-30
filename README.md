# ContextLM

A 90-day, local-first AI engineering project. ContextLM takes a query,
source text, and a token budget, then selects passages and returns their source
IDs so a downstream model can answer with less context.

- ContextLM-Tiny: train a 1–10M parameter transformer from scratch.
- ContextLM-Core: adapt a 0.5–1.5B parameter pretrained model. Base model TBD.

## Start here

With Python 3.10 or newer, run:

```sh
python3 experiments/day01_tokenizer.py
```

The exercise has no dependencies. Follow the [Day 1 lab](experiments/day01.md)
and see the [90-day roadmap](ROADMAP.md).
