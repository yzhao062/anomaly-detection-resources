---
name: resource-refresh
description: Refresh this anomaly detection reading list. Finds new papers, tools, datasets, and tutorials with parallel workers, updates venues of listed preprints, repairs dead links, and writes the verified result into README.rst and README_CN.rst together. Use for a periodic refresh, 更新列表, 刷新内容, adding one paper to both files, or checking links and citations in this repository.
---

# Refresh the anomaly detection reading list

Run from the repository root. Claude Code or Codex can lead. The leading agent selects entries and is the
only writer of the two READMEs; workers return records with the pages they opened.

Three rules hold throughout:

- **Nothing from memory.** Every added or changed entry rests on a page opened in this run.
- **Both files together.** `README.rst` and `README_CN.rst` carry identical table rows and references. Edit
  rows with `readme_tool.py apply`, never by hand: a title wider than its column breaks an RST table.
- **Outward actions wait for the user.** Do not push, open or merge a pull request, or answer or close an
  issue without explicit approval.

## Files

| File | Use |
|---|---|
| [scripts/readme_tool.py](scripts/readme_tool.py) | `check`, `export`, `collect`, `verify`, `apply` |
| [scripts/find_and_verify.workflow.js](scripts/find_and_verify.workflow.js) | Claude Workflow: find then verify per topic, or verify other workers' finds |
| [references/worker-brief.md](references/worker-brief.md) | Prompt every worker gets |
| [references/units.md](references/units.md) | Topics, sections, and maintenance tasks to hand out |
| [references/refresh-log.md](references/refresh-log.md) | Date and coverage of each refresh, and leads held back |
| [url_checker.py](../../url_checker.py) | Link check |

`check` needs `docutils` for its render step and `url_checker.py` needs `requests`; install them in a scratch
virtual environment.

## Small change

To add or fix one entry, skip the fan-out: open the source, write a changes file, then run `verify`, `apply`,
and `check`.

## Full refresh

Run it every few months; the refresh log has the last date. When only the links need a check, do step 3 and repair
what it finds. A scheduled GitHub Actions job does not fit here, because GitHub disables schedules in a public
repository after 60 days without activity.

1. **Set the window.** Read the newest entry of the refresh log, which is the first one. Work on a branch. Run
   `readme_tool.py check` and fix structural problems first.
2. **Collect local leads.** Read open issues and pull requests for suggested resources; treat them as leads to
   verify. Read the [maintainer's publications](https://yzhao062.github.io/publications.html) for new AD work,
   since web search misses part of it. Look up archived repositories with
   `gh api repos/<owner>/<name> --jq '.archived, .pushed_at'`.
3. **Check links.** Run `url_checker.py`. `DEAD` needs a repair. `BLOCKED` means the host refuses scripts; keep
   the link unless a browser shows that the page is gone.
4. **Hand out units.** Follow the current `prun` skill for authorization, pools, and quota. Units that find papers
   get the filled worker brief. Units that maintain listed entries get their own task and output fields from
   `units.md`. Launch them together:

   | Work | Under Claude Code | Under Codex |
   |---|---|---|
   | Finding papers where judgment matters most (tabular, time series, graph) | Codex | Claude |
   | Venues, links, tools, surveys | Agy | Agy |
   | Vision, text and security, long tail | the Workflow script | native subagents, one finding and another verifying |

   After a change to the brief, run one unit first and read its result before launching the rest. Pass the
   registry's `worker` model and effort to the Workflow script
   (`.agent-config/repo/scripts/agent_models.py resolve --family claude --role worker`, present after the
   anywhere-agents bootstrap).
5. **Merge and verify.** Save the `items` a Workflow returns as one `.json` array. `collect` merges it with the
   workers' Markdown results and drops repeats and listed titles. `verify` compares title, authors, and code link
   with each paper page and prints the venue text found there. Resolve every `CHECK` line by hand. Then have a
   second agent, from another family where one is available, check venue, code ownership, and relevance. The
   Workflow script already does this for its own finds, and for other workers' finds when given `candidates` with an
   index range. It returns a verdict, corrections, and a strength from 1 to 5. A candidate without a verdict counts
   as unverified.
6. **Select.** Apply the corrections. Drop refuted and unverified items and, by default, strength 1 or 2; keep one
   of those only for a stated reason. Prefer one strong paper to three variants. Record held-back leads in the log.
7. **Apply.** Write one changes file and run `apply`, which edits both READMEs and ends with `check`.
8. **Update the prose by hand** in both files: tool descriptions, courses, conference links, and the
   introduction of section 1. Translate for `README_CN.rst`.
9. **Close the run.** `check` reports zero problems and `url_checker.py` reports no `DEAD` link that a worker
   could repair. Add a log entry, stage only the intended files, and run `/vet both`. Show the user the diff
   summary, open questions, and pull requests that need a decision. After an approved push, confirm on GitHub
   that both files render and that the contents links work.

## Changes file

```json
{
  "add": [{"section": "4.6", "title": "...", "authors": ["Full Name"], "venue": "KDD", "year": 2026,
           "paper_url": "https://...", "code_url": null, "label": null, "key": "optional"}],
  "update": [{"key": "Li2024NLPADBench", "venue": "EMNLP Findings", "year": 2025, "title": "optional",
              "links": [["PDF", "https://..."]], "reference": "optional full reference text"}],
  "remove": [{"section": "4.12", "key": "Yang2024Generalized"}],
  "links": [{"old": "https://dead", "new": "https://live"}]
}
```

`apply` stops without writing when a section, key, or link does not match. A title that is already listed
elsewhere gets a second row with the same reference. To move a row, remove it from one section and add it to the
other. `apply` labels `paper_url` PDF for arXiv and PDF links and HTML otherwise; give `links` to choose. `label`
fills a leading Field, Data Types, or Abbreviation column. Rows are sorted newest first, grouped by field where a
table has a Field column; section 1.1 and the key algorithms keep their own order. Updating a title or venue does
not rewrite the reference text, so pass `reference` as well.

## Order and maintainer work

- LLM and agent work comes first (section 1), then tools, benchmarks, and papers by topic. Within section 4,
  active topics precede those with little recent work. Reconsider this order at each refresh.
- Section 1.1 holds the maintainer group's LLM and agent work and says so in its introduction. Keep that label.
  Elsewhere the group's papers sit in the ordinary tables and meet the same bar as others.
- Renumbering a section changes its GitHub anchor. `check` reports contents links that no longer resolve.

## Known traps

- A preprint's year is its first posting; once published, use the venue's year.
- arXiv may keep an old title after publication. The proceedings title and author list win.
- CVF Open Access, ACM, OpenReview, and Springer often refuse scripts, and DBLP may return 202 with a
  challenge page. Crossref and the arXiv comments line usually settle the venue.
- GitHub builds anchors from the heading text, Chinese included. RST labels such as `.. _name:` give no
  working anchor there.
- A renamed repository still redirects, so a live link can carry an old owner name.
