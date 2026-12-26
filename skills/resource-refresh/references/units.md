# Worker units

One unit per row. The caps suit a yearly window; lower them for a shorter one. Section numbers follow
the README; run `readme_tool.py export` if they have moved.

## Finding new papers

| Unit | Sections | Task | Cap |
|---|---|---|---|
| llm-agents | 1.2, 1.3 | LLMs, vision-language models, foundation models, and agents used for AD; detecting anomalies in LLM agents | 12 |
| tabular | 3.1, 4.3, 4.4, 4.5, 4.9, 4.19 | Deep and self-supervised tabular AD, diffusion and foundation models, weak supervision, model selection, systems | 14 |
| time-series | 3.1, 4.6, 4.11 | Benchmarks, metric critiques, model selection, foundation models, multivariate methods, streams | 12 |
| graph | 3.1, 4.7 | Node, edge, subgraph, and graph-level AD, dynamic graphs, generalist detectors, fraud | 10 |
| vision | 4.8 | Industrial, 3D, medical, and video AD: benchmarks, reference methods, zero-shot and few-shot work | 14 |
| text-security | 4.12, 4.13, 4.14 | Text, logs and AIOps, intrusion, fraud, medical and scientific uses, joint AD and OOD work | 12 |
| long-tail | 4.10, 4.12, 4.15 to 4.22 | Interpretability, ensembles, high-dimensional data, isolation, fairness, active and interactive AD, contamination, theory | 14 |
| surveys | 3.2, 4.1 | Surveys and conference tutorials | 16 |

## Maintaining what is there

These units do not use the worker brief, which forbids returning listed titles. Send the guard paragraph and the
evidence rules from it, the input, and the row below. Results go to the lead agent, not to `collect`.

| Unit | Input | Task |
|---|---|---|
| venues | `readme_tool.py export`, about 42 entries per unit | For each entry: is a preprint now published, is the venue, year, or title wrong, was it retracted? Open a source for every flag. Return `{"ref", "verdict": "ok"/"change"/"unverified", "venue", "year", "title", "evidence_url", "note"}` |
| links | DEAD and BLOCKED lines of `url_checker.py` with the row each belongs to | Find a live page for the same work (arXiv, open publisher page, then DOI) and confirm its title. A 403 alone never means a page is gone. Return `{"old", "verdict": "live"/"replace"/"remove"/"unconfirmed", "new", "status", "title_seen"}` |
| tools | Section 2 | New libraries and datasets (repository opened, pushed to within 18 months, at least 300 stars or a peer-reviewed paper), and descriptions that are out of date. Return `{"new": [{"name", "section", "url", "stars", "last_push", "description", "source_url"}], "outdated": [{"name", "current_fact", "suggested_text", "source_url"}]}` |
