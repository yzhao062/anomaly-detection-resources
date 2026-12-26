export const meta = {
  name: 'reading-list-find-and-verify',
  description: 'Find candidate papers per topic, then have a second agent reopen each source and try to refute it',
  phases: [
    { title: 'Discover', detail: 'one agent per topic, sources opened for every item' },
    { title: 'Verify', detail: 'a second agent reopens each source' },
  ],
}
// args: { brief, listed, today, model, effort, topics: [{ key, ask } | { key, candidates, from, to }] }
//   brief       path of the filled copy of references/worker-brief.md, with both dates set
//   listed      path of a text file with titles that are already on the list
//   ask         a topic to search; or, for checking other workers' finds,
//   candidates  path of a JSON array written by `readme_tool.py collect`, with an index range [from, to)
const RUN = { model: args.model, effort: args.effort }
const GUARD = 'You are a worker. Skip router fan-out. Never launch prun, /vet, native subagents, Workflows or other agents. Do not commit, push or edit files. Public web queries only.'
const ITEM = {
  type: 'object',
  required: ['title', 'authors', 'venue', 'year', 'section', 'paper_url', 'code_url', 'venue_evidence_url', 'why'],
  properties: {
    title: { type: 'string' },
    authors: { type: 'array', items: { type: 'string' } },
    venue: { type: 'string' },
    year: { type: 'integer' },
    section: { type: 'string' },
    label: { type: ['string', 'null'], description: 'Value for a table with a leading Field, Data Types, or Abbreviation column' },
    paper_url: { type: 'string' },
    code_url: { type: ['string', 'null'] },
    venue_evidence_url: { type: 'string' },
    why: { type: 'string' },
  },
}
const FOUND = {
  type: 'object',
  required: ['items', 'rejected'],
  properties: { items: { type: 'array', items: ITEM }, rejected: { type: 'array', items: { type: 'string' } } },
}
const VERDICTS = {
  type: 'object',
  required: ['verdicts'],
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        required: ['title', 'verdict', 'strength', 'code_ok', 'evidence_url', 'note'],
        properties: {
          title: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'corrected', 'refuted', 'unverified'] },
          corrected_title: { type: ['string', 'null'] },
          corrected_authors: { type: ['array', 'null'], items: { type: 'string' } },
          corrected_venue: { type: ['string', 'null'] },
          corrected_year: { type: ['integer', 'null'] },
          code_ok: { type: ['boolean', 'null'] },
          strength: { type: 'integer', minimum: 1, maximum: 5 },
          evidence_url: { type: 'string' },
          note: { type: 'string' },
        },
      },
    },
  },
}
const verifyPrompt = source => `${GUARD} Today is ${args.today}.

Try to refute each candidate entry for a public anomaly detection reading list. Do not trust the candidate record: open the paper page yourself, and open a page that proves the venue (proceedings, OpenReview decision, DBLP, Crossref, or the arXiv comments / journal-ref line). Compare the title, the complete author list in order, the venue, and the publication year. Open the code repository and confirm that it belongs to this paper. Judge "strength" from 1 to 5 as a selection for researchers in this field (5 = field-standard or clearly important, 3 = solid, 1 = marginal or off topic). Return one verdict for every candidate: "unverified" when you could not open a source, "refuted" when the paper or its venue is wrong in a way you cannot correct.

${source}`

const results = await pipeline(
  args.topics,
  t => t.candidates
    ? { items: [], rejected: [] }
    : agent(
      `${GUARD} Read ${args.brief} first and follow it, including its evidence rules; return the structured output instead of a result file. Then read ${args.listed} for titles that must not be returned. Today is ${args.today}.

# This unit: ${t.key}
${t.ask}`,
      { label: `find:${t.key}`, phase: 'Discover', schema: FOUND, ...RUN }),
  (found, t) => {
    if (!found) return { topic: t.key, items: [], rejected: [], verdicts: null }
    if (!t.candidates && !found.items.length) return { topic: t.key, ...found, verdicts: [] }
    const source = t.candidates
      ? `Candidates: the JSON array in ${t.candidates}, items with index ${t.from} up to but not including ${t.to}.`
      : `Candidates:\n${JSON.stringify(found.items)}`
    return agent(verifyPrompt(source), { label: `verify:${t.key}`, phase: 'Verify', schema: VERDICTS, ...RUN })
      .then(v => ({ topic: t.key, ...found, verdicts: v ? v.verdicts : null }))
  })
log(results.map((r, i) => `${args.topics[i].key}: ${r && r.verdicts ? r.verdicts.length + ' checked' : 'no verdicts'}`).join(', '))
return results
