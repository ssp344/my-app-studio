# Final Products — December 4, 2026

Stable Canvas Website URL: https://shiv-is373.xyz/portfolio

- Article 1: https://shiv-is373.xyz/portfolio/career
- Article 2: https://shiv-is373.xyz/portfolio/rag
- Working assistant: https://shiv-is373.xyz/rag
- Group case: https://shiv-is373.xyz/portfolio/delivery

Continues Review 4 head `87174fb`; retains its explicit case links and import-first instruction. Adds both final articles and corrects group attribution using group main `7b5a1b4`, backend PRs #7/#8, the verification PR #10 retained in merged #12, and the anonymous guide #8 audit. Kushal owns frontend/integration/deployment; Amman owns database/revision/retrieval. No group source code was changed or group tests rerun here.

## Local checks

[Full attempt](local-checks.txt): formatting/lint, 107 application tests and 18 contracts passed, three browser tests failed to start Chromium because of macOS MachPort permissions. This is not a full pass. A Starlette TestClient deprecation warning remains. [Non-browser repeat](nonbrowser-checks.txt) includes the new career route in the existing route test; it omits browser checks. [Local evaluation](local-evaluation.json) records both exact questions, all ranked passages and citation metadata from an isolated temporary database. Automated checks are Codex results, never a peer retry.

## Release evidence

[Before deployment](deployment-before.txt) records live marker `fe8d4e49ede700d66f1877a7d4da41196bd051d4` and source hashes: this was the Review 3 runtime, not Review 4. Release uses the existing scoped source-bundle/Compose workflow, with the previous source archived in `/tmp/is373-before-final-products.tar`. Only service `review` is rebuilt/recreated; the existing volume, private environment, shared proxy and other applications are preserved. Final deployment, source matching, anonymous links and browser/model observations are recorded in this directory after the release.

## Evidence gaps

No actual Individual Review 4 peer-review GitHub issue was found; existing app issues #1/#3/#5 concern prior lessons. Kushal’s portfolio retry and RAG before/retry remain pending in `../review-4/peer-notes.md`. Group issue #11 is real but is a group release tracker, not an Individual peer issue. Private group GitHub links cannot be opened anonymously; instructor access remains unverified. The public group guide and its audit provide an anonymous project inspection path. The historical Together AI posting redirects to a jobs error, so its dated student record is retained without claiming a current opening. Equivalent corpus-scope acceptance and broader device/model accuracy remain unevidenced.

Codex authored final page changes and ran the recorded checks at Shiv’s request. No new student reflection or classmate result was invented. Canvas submission is left to Shiv.
