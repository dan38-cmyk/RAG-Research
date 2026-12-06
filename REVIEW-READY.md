# SQL assistant · Ready-for-review branch

## Hosted follow-up · December 6, 2026

The updated interface is now publicly verified at http://159.223.105.162/. Health reports 30 stored chunks and model configuration present; the explicit evidence-only request returned stored passages without generation. [Hosted Chromium checks](evidence/review-ready-hosted.json) passed for the evidence-only view/source link and 390px overflow. No new model answer, human review or retry is claimed. This supersedes the earlier not-yet-deployed status below; historical local and model-generation receipts retain their original scope.

Prepared December 6, 2026 from `50c8629`, preserving the existing saved generation/hosted checks and Megan’s earlier issue links. New work is on `review4-ready`; it is not claimed deployed.

## What changed

- Distinct **Generate an answer** and **Inspect evidence only** actions, with no provider call in evidence-only mode.
- Generated citations, including multiple IDs inside one bracket group, link directly to the stored evidence displayed below.
- Clear absent-generation and network-error states, recovered retry controls, accessible labels/focus/status and narrow layouts.
- Invalid JSON/object/type/length/content-type validation returns controlled 400 responses. Same-host HTTPS browser origins can inspect evidence when the app is behind HTTPS.
- A bounded `/health` response reports corpus count/configuration presence without exposing a key. `RAG_RUNTIME` supports isolated checks and `--port` supports loopback previews.

## Actual checks and limits

- `python -m unittest discover -s tests -v`: **6 tests passed**. They use disposable SQLite data, real local HTTP requests and a mocked generator. They assert no generation for evidence-only or rejected requests, safe HTTPS-origin handling, normal generation flow and no secret exposure in health.
- [6 real local browser assertions](evidence/review-ready-browser.json): actual imported PostgreSQL corpus, no-key state, clickable citation anchors, 390px overflow, visible connection failure/retry and no JavaScript errors. A saved real hosted response was replayed **only as a UI fixture** for citation rendering. No new paid generation or public deployment was executed.
- The page was inspected in desktop and narrow screenshots. Sources are still one PostgreSQL aggregate tutorial; keyword overlap is still the retrieval baseline. No vector, graph or pandas capability was added.
- Source imported locally from the approved URL into ignored runtime files for the current checks; current source hashes may differ from historical evidence because the upstream page changes. Do not silently replace the saved historical run or pretend it is the current live result.

## Reproduce before review

```sh
python -m unittest discover -s tests -v
python -m rag_app.run import
python -m rag_app.run serve --port 8020
```

Open http://127.0.0.1:8020. Evidence-only mode needs no key. For actual generation use the previously configured server environment; never paste keys into Git, screenshots or chat. The app does not load `.env` automatically. Existing daily provider limits remain in force.

## Ask Megan to try

1. Answerable question: “How do I filter groups after calculating totals?” Observe the retrieved passage and generated answer; click a citation and inspect its original source.
2. Unsupported question: “What was Amazon's internal DEA target last week?” The model should state that the source does not establish a target. Any irrelevant passages are a limitation, not evidence supporting an answer.
3. Report a specific issue in GitHub; after an actual fix, retry the same question. Preserve what she actually saw. The new Improve task/retry is pending even though earlier research-site reviews are already recorded.

## Deployment boundary

Push/merge of code does not restart or update the existing `is373-rag.service`. Updating its reviewed files and restarting only that service is a separate existing-server action. Preserve the service environment/key and SQLite runtime, and verify the new health/interface after rollout. No server, proxy, hostname or environment was changed by this branch.
