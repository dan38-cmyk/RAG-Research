# Peer review

- Reviewer: GitHub user `mtm5913` (peer feedback prepared with AI assistance).
- [Issue 1: duplicate navigation](https://github.com/dan38-cmyk/RAG-Research/issues/1): The right-side list duplicated the left-side section links. The peer suggested removing one list and checking navigation on desktop and mobile.
- Response/change: AI removed the right-side list and kept the left-side navigation. Desktop and narrow-layout rechecks are recorded below.
- [Issue 2: verify source claims](https://github.com/dan38-cmyk/RAG-Research/issues/2): The peer asked for documented learner verification and a correction to the outdated pending status.
- Response/change: Daniel previously confirmed that he read the PostgreSQL tutorial and that its WHERE/HAVING explanation matched the answer; the [source verification record](RESEARCH.md#learner-source-verification--november-30-2026) preserves his observation. AI updated the outdated status and rebuilt the research site. This verification covers that explanation, not every source claim.
- Local recheck (AI-run Chromium): At 1280 px and 390 px, all seven retained section links had matching targets, no duplicate right-side navigation was present, and the page had no horizontal document overflow. This automated check does not replace a physical-device or full accessibility review. The published HTML, CSS and JavaScript were then checked against those locally tested files and matched after normalizing line endings; the published page showed the peer follow-up and no duplicate navigation.

## December 6: insufficient-evidence response (issue 3)

Megan reported [issue 3](https://github.com/dan38-cmyk/RAG-Research/issues/3): the Amazon DEA question correctly received a refusal but showed a success status and unrelated passages.

Change: responses generated without a citation to a retrieved chunk receive `insufficient_evidence`. The interface shows that status and collapses candidates under ?not supporting evidence.? Supported HAVING answers retain their citation links. This citation gate is conservative: citation presence alone does not prove correctness, and a valid uncited answer is also flagged.

Actual AI checks: nine real HTTP/request tests passed, including uncited/unknown-citation refusals and a cited HAVING response. Two local browser scenarios passed with mocked API responses; no fresh paid generation is claimed. See [check receipt](evidence/review-fixes.json). Reproduce: `python -m unittest discover -s tests`, then `python tests/review_browser.py` with Playwright/Chromium available.

Pending: publication and live deployment, Megan?s same-question retry and issue closure. The issue remains open; no human retry is claimed.
