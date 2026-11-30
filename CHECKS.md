# Actual presentation checks

- Standalone build: passed using Python standard library; no dependency installation.
- Real Chromium: page served successfully; section navigation targets resolved; search returned a matching section and followed its anchor.
- Desktop (1280px) and narrow (390px) screenshots captured; narrow document overflow assertion passed. No JavaScript page errors observed.
- These checks exercise the research presentation only. No RAG import, embedding, retrieval, generation or hosting check has run.
- Independent source verification and actual peer feedback/response remain pending.

## GitHub Pages preparation

Static output moved to `docs/`; builder and local preview instructions updated. Rebuild passed. Live deployment remains pending repository Pages settings and GitHub publication.

## Review 2 local retrieval check · November 30, 2026

AI executed an actual import of the PostgreSQL 18 aggregate tutorial into SQLite
and asked: “How do I filter groups after calculating totals?” The keyword baseline
ranked the paragraph explaining WHERE versus HAVING first. See
[evidence/where-having-check.json](evidence/where-having-check.json) for the source
hash, fetch time, retrieved chunk IDs and full passages.

Generation returned `setup_required`; no OpenAI model answer was generated.
Independent learner verification, broader SQL/pandas coverage and hosted checks
remain pending. This one retrieval result does not establish general accuracy.

### Successful generation follow-up

Daniel executed the check locally on November 30. The saved result records
`generated`, model `gpt-4.1-mini-2025-04-14`, 357 input tokens and 72 output
tokens. AI compared the supplied answer with the retrieved evidence: the claims
about WHERE before aggregation and HAVING after aggregation are supported.
Daniel subsequently confirmed that he read the original WHERE/HAVING explanation and it matches the answer; see RESEARCH.md. Public hosting and
pandas support remain pending. The `/saved-check` link reuses this actual run
without making another model request.

### Hosted browser generation · November 30, 2026

Daniel submitted the real question through http://159.223.105.162. The supplied
browser result records `generated`, model `gpt-4.1-mini-2025-04-14`, response
`resp_03926772b24d149f016b0df480e38087d2a9709ae10846258b`, and 428 total tokens.
The displayed answer distinguishes WHERE before aggregation from HAVING after
aggregation and cites the retrieved passages. This confirms one hosted browser
flow; broader accuracy and pandas coverage are untested. The earlier saved
check is a separate local run.
