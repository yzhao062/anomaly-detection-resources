# Refresh log

Newest first. Each entry gives the coverage, what changed, and leads to look at next time.

## 2026-12-25

**Coverage:** papers from 2024 to December 2026, plus earlier work where a section was thin (image and video from
2019, long-tail sections from 2021). All listed papers were checked for venue changes and all links for failures.

**Method:** Codex searched tabular, time series, and graph work. Agy searched LLM work, surveys, and tools, and
checked venues and links. A Claude Workflow searched the other topics and cross-checked the Codex and Agy papers,
except the surveys and tutorials, which the lead agent checked against arXiv, Crossref, and the tutorial pages.

**Result:** 137 to 249 table rows and 127 to 233 references. 18 entries corrected, 16 links replaced, two unused
references and one abandoned tool (datastream.io) removed. LLM and agent work moved to section 1, section 4 was reordered, and a section on image and
video was added.

**Held back:**

| Lead | Why |
|---|---|
| INP-Former (CVPR 2025, arXiv 2503.02424), WinCLIP (CVPR 2023, arXiv 2303.14814), M3DM (CVPR 2023, arXiv 2303.00601) | Verified; cut by the cap for image and video |
| A Survey on Industrial Anomaly Synthesis (TMLR 2026, arXiv 2502.16412) | Verified; two industrial image surveys were already added |
| TimeRCD (ICML 2026, arXiv 2509.21190), IA-GGAD (NeurIPS 2025) | Verified; cut by the cap |
| Deep Clustering based Fair Outlier Detection (KDD 2021, arXiv 2106.05127) | Verified; cut by the cap |
| FoMo-0D (arXiv 2409.05672) | Its ICML 2026 follow-up was added instead |
| GAD in the Wild (arXiv 2605.07133), In a Streaming World (arXiv 2609.39215) | No confirmed venue yet |
| Feature selection, interactive detection | No qualifying new paper found |

**Reader suggestions:** issues #14 (UIUC lecture) and #19 (time series review) were added. Issue #10 (core router
book) covers a single application and issue #11 (contingency tables, R package archived on CRAN) is too specific for this
list. For pull request #54 (telemeval), we found no independent use or peer-reviewed paper. TimeEval was added after
pull request #53 named it.

**Links:** 39 links refused the script and are unconfirmed.
