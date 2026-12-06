# Actual presentation checks

## Hosted follow-up · December 6, 2026

The updated interface is now publicly verified at http://159.223.105.162/. Health reports 30 stored chunks and model configuration present; the explicit evidence-only request returned stored passages without generation. [Hosted Chromium checks](evidence/review-ready-hosted.json) passed for the evidence-only view/source link and 390px overflow. No new model answer, human review or retry is claimed. This supersedes the earlier not-yet-deployed status below; historical local and model-generation receipts retain their original scope.

## Current preparation · December 6, 2026

See [REVIEW-READY.md](REVIEW-READY.md). Six isolated HTTP/request tests passed; six local Chromium assertions passed, with [recorded browser results](evidence/review-ready-browser.json). No paid model calls were made. Saved generated output was used as a citation-rendering UI fixture only. No deployment or new human review is claimed. Earlier check entries below retain their original scope and dates.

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

## Review 3 ? Checked release ? December 1, 2026

- **My computer / AI-run local check:** Imported the PostgreSQL aggregate tutorial twice. Both imports contained 30 chunks; IDs and the source hash were unchanged, and the second import had no duplicate IDs. The check used a local SQLite database.
- **My computer / AI-run restart check:** Started the local server, retrieved four matching passages, stopped it, and started it again. The second run returned the same four chunk IDs and one source. Generation was deliberately unconfigured for this check; no local model request was made. This does not establish persistence on the hosted server.
- **Hosted app / AI-run supported question:** Asked ?How do I filter groups after calculating totals?? The generated answer distinguishes WHERE and HAVING and cites chunks `pg18-7024a1b24abc-023` and `pg18-7024a1b24abc-015`. AI compared the answer with those passages: the distinction is supported. [Full response and sources](evidence/hosted-check-1.json).
- **Hosted app / AI-run unsupported question:** Asked ?What was Amazon internal DEA target last week?? The answer said the evidence did not contain that information; it did not invent a target. Two unrelated SQL passages were retrieved, illustrating that keyword overlap alone is not proof of relevance. [Full response](evidence/hosted-check-2.json).
- **Hosted app / AI-run limited permissions check:** `GET /admin`, `GET /import`, and `POST /import` returned 404; a cross-origin `POST /ask` returned 400. The question endpoint is publicly accessible and no user role system is implemented. A request without an Origin header is not covered by the browser-origin check. HTTP does not encrypt traffic; do not enter sensitive information. These checks do not prove complete security or access restrictions.
- **CI:** The repository?s GitHub Pages deployment workflow succeeded, but it builds/publishes the research site and does not establish that the RAG app passed application tests.
- **Hosted server / Daniel-run restart check:** Daniel checked the SQLite database on the DigitalOcean server, restarted `is373-rag.service`, and confirmed the service was active. The database had 1 source and 30 chunks both before and after the restart. These counts confirm the stored records remained; they do not by themselves verify every record or a post-restart generated answer.
- **Hosted server / Daniel-run repeat import:** Daniel reran the PostgreSQL tutorial import as the service account `www-data`. Before and after, the database contained 30 chunks and the sorted chunk IDs had SHA-256 `9591e483c7618cb9eaa891946f23351354ce02b068b1ca5ac31be10398994612`. The import reported source SHA-256 `7024a1b24abc5a31e6428c500df560158633659273e9face565f9e08f1d375ae`. The matching counts and IDs show this repeat did not duplicate the chunks.
- **Still pending:** Independent human review; broader accuracy and pandas coverage.
