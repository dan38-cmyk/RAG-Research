# Data analyst learning assistant — Daniel Nizami

## Current review-preparation branch

[Review tasks, changes and actual check results](REVIEW-READY.md). The `review4-ready` branch adds an evidence-only action, clickable answer-to-passage citations, controlled error states and request validation. Six request tests and six local browser assertions passed. The new code is not yet claimed deployed; previous hosted generation evidence below remains historical evidence of the earlier version.

Standalone Review 1 Plan record. This is my individual work, separate from the group content system and from the portfolio application.

- **[Read the research](RESEARCH.md)**: sources, comparisons, decisions and changed/checked/next.
- **[Contributions and AI assistance](LEARNING.md)**.
- **[Checks and limitations](CHECKS.md)**.
- **[Peer review](PEER-REVIEW.md)** — feedback, response, and recheck.

## Browse the research website locally

Python 3.12+; no Node or extra packages required:

```sh
python build.py
python -m http.server 8010 --directory docs
```

Open http://localhost:8010. Stop with Ctrl+C. Use port 8011 for a second site running at the same time.
The `docs/` output is ready for GitHub Pages. Enable **Settings → Pages → Deploy from a branch → main → /docs → Save**.

Expected address after successful publication: https://dan38-cmyk.github.io/RAG-Research/
This address is not verified live until Pages is enabled and deployment completes.
On GitHub, read RESEARCH.md directly; HTML files display as source.

## State

The written plan was reviewed by Daniel. Peer feedback and Daniel?s verification of the PostgreSQL WHERE/HAVING explanation are recorded in the linked records. Other source claims and broader accuracy are not all independently verified. Models and hosting constraints in the original RAG plan are proposals; see the later implementation and checks for actual behavior.

## Review 2 · working local SQL assistant

The first implementation uses SQLite paragraph storage and keyword retrieval.
The vector/pgvector design remains a proposed alternative. pandas coverage and
public hosting are pending. OpenAI generation is implemented but has not run.

Python 3.12+, no additional packages needed:

```sh
python3 -m rag_app.run import
python3 -m rag_app.run check
python3 -m rag_app.run serve
```

Open http://127.0.0.1:8020 and submit the prefilled question. The interface shows
source metadata, the retrieved stored passages and the generation status.
The import retains the original HTML and license in ignored `runtime/` files.
Reimport replaces the source's chunks transactionally rather than duplicating them.

If Python reports a certificate error on macOS, run the Python installation's
`Install Certificates.command`; keep HTTPS certificate verification enabled.

### Enable model answers later

Set `OPENAI_API_KEY` and `OPENAI_MODEL` in the terminal/server environment, then
restart the app. `.env.example` lists the settings; the app does not automatically
load `.env`. Keep keys out of Git and browser code. Choose an available low-cost
text model in your API account. This implementation uses the Responses API,
`store=false`, a 40-second connection timeout and an 800-output-token cap.
API access and billing must be enabled separately.

Run `python3 -m rag_app.run check` again after configuration. It saves the retrieved
chunks and actual provider answer/model/usage in
[evidence/where-having-check.json](evidence/where-having-check.json). Inspect every
answer claim against the passages and record your own review. The current evidence
records successful retrieval and `setup_required` for generation.

This server binds to localhost. Public hosting and access/spending controls must
be configured before exposing paid inference. A localhost URL is not the hosted
app URL required by Review 2.
