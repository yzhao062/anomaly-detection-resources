# Worker brief

For units that find papers. Copy this file into the run's `agent-io` folder, fill in both dates, append the unit's
task from [units.md](units.md) and the titles already on the list, and send the result as the prompt.

---

You are a worker. Skip router fan-out. Never launch prun, /vet, native subagents, Workflows or other
agents. Do not commit, push or run destructive Git. Public web queries only.

## Context

We maintain a public reading list on anomaly / outlier detection (AD). Today is <TODAY>. The last
refresh covered work up to <LAST-REFRESH>. We want the strongest work since then that a researcher or
practitioner should know. Titles already on the list are at the end; never return those.

## What qualifies

- AD is the main topic. Out-of-distribution detection counts only when the paper treats it together with AD.
- The paper was accepted at a strong peer-reviewed venue, or is a survey, benchmark, or tool in clear
  wide use. A plain preprint needs a concrete reason in "why".
- Prefer benchmarks and evaluation papers, surveys, methods that later work compares against, papers that
  question common practice, and work with public code. Skip small variants.
- Returning fewer items than the cap is fine.

## Evidence rules

- Never list a paper from memory. Open its arXiv, OpenReview, proceedings, or DOI page and copy the title
  and authors from it.
- "venue" needs a page you opened: proceedings, OpenReview decision, DBLP, Crossref, or the arXiv
  comments / journal-ref line. Otherwise the venue is "Preprint".
- "code_url" needs a repository you opened that belongs to this paper. Otherwise null.
- Record the HTTP status of each URL. If a site blocks you, try arXiv, Crossref
  (`https://api.crossref.org/works?query.title=...`), DBLP, or Semantic Scholar.

## Output

Start with the header your dispatcher asks for, if any. Then give exactly one fenced `json` block with an array of
objects:

```
{"title": str, "authors": [full names in order],
 "venue": short form such as "NeurIPS", "TKDE", "ACL Findings", "Preprint",
 "year": year of that venue (first posting for a preprint),
 "section": one of the unit's sections, for example "4.6",
 "label": value for tables with a leading Field, Data Types, or Abbreviation column, else null,
 "paper_url": free abstract or PDF page, "code_url": str or null,
 "venue_evidence_url": str, "http": {url: status}, "why": one plain sentence}
```

Then list what you rejected or could not verify, with reasons, and the queries you ran.
