# Peer review

- Reviewer: GitHub user `mtm5913` (peer feedback prepared with AI assistance).
- [Issue 1: duplicate navigation](https://github.com/dan38-cmyk/RAG-Research/issues/1): The right-side list duplicated the left-side section links. The peer suggested removing one list and checking navigation on desktop and mobile.
- Response/change: AI removed the right-side list and kept the left-side navigation. Desktop and narrow-layout rechecks are recorded below.
- [Issue 2: verify source claims](https://github.com/dan38-cmyk/RAG-Research/issues/2): The peer asked for documented learner verification and a correction to the outdated pending status.
- Response/change: Daniel previously confirmed that he read the PostgreSQL tutorial and that its WHERE/HAVING explanation matched the answer; the [source verification record](RESEARCH.md#learner-source-verification--november-30-2026) preserves his observation. AI updated the outdated status and rebuilt the research site. This verification covers that explanation, not every source claim.
- Local recheck (AI-run Chromium): At 1280 px and 390 px, all seven retained section links had matching targets, no duplicate right-side navigation was present, and the page had no horizontal document overflow. This automated check does not replace a physical-device or full accessibility review. The published HTML, CSS and JavaScript were then checked against those locally tested files and matched after normalizing line endings; the published page showed the peer follow-up and no duplicate navigation.
