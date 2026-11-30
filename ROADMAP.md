# ContextLM roadmap

Work two hours a day on a flexible 90-day schedule, on a MacBook, with no paid infrastructure.
Keep experiments in this repo and record one result after each session for your project notes and posts.

| Days | Work |
| --- | --- |
| 1–7 | Build and inspect a tokenizer. |
| 8–17 | Implement a tiny transformer and its training loop. |
| 18–24 | Pretrain ContextLM-Tiny and record the results. |
| 25–33 | Build a golden dataset and fine-tune ContextLM-Core for evidence selection. |
| 34–39 | Try distilling evidence selection into a smaller model. |
| 40–51 | Build local inference with deduplication, token budgeting, and source IDs. |
| 52–57 | Serve a local API and demo. |
| 58–65 | Test with RAG and GraphRAG. |
| 66–71 | Compare context and budgeting strategies. Start with a manual budget, then try automatic budgeting and relevance-only selection. |
| 72–76 | Select relevant memory alongside retrieved passages. |
| 77–82 | Integrate into a small agent workflow. |
| 83–87 | Build reproducible evals and track quality, tokens, and latency. |
| 88–90 | Release the API, demo, and reproducible benchmarks. |

Aim for 50–75% fewer context tokens while retaining at least 95% of
full-context answer quality. Hold the questions and downstream model fixed.
Compare with full context, truncation, BM25, embeddings, the base SLM, and LLMLingua.
