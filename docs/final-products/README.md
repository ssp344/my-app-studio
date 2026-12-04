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

## Final observed results

Runtime commit `c356f14f6ad5b6d1e28af1e8166772b7a48c43bc` is live. [Source comparison](deployed-source-match.json) matches all 51 deployed bundle files to this checkout. Later evidence-only commits do not change that runtime. The original production, QA, calculator and proxy container IDs were unchanged.

[CI run 47404799536](https://github.com/ssp344/my-app-studio/actions/runs/47404799536) completed successfully at that exact runtime commit: Ubuntu passed formatting/lint, 107 application tests, 18 contracts and 3 Chromium journeys; Windows passed formatting/lint, 105 application tests, 18 contracts and 3 Chromium journeys, with 2 expected platform skips (POSIX TIME_WAIT and Unix file permissions). A TestClient deprecation warning remains. [CI metadata](ci.json) · [check summary](ci-summary.txt). The browser journey covers the career route, phone 390px and desktop 1280px case-link keyboard activation, refusal/citation and source-selection state. It does not execute model inference; that was checked separately below.

[Anonymous HTTPS checks](anonymous-checks.json): all five routes passed HTTP 200; top article links and Review 4 import instruction present. Fifty-two distinct page links checked: 41 ordinary links returned 200; 10 private group links returned 404 as disclosed; one historical employer link returned 200 at its jobs error redirect, also disclosed. The record retains full question traces and idempotent imports. A first request during container startup received 502; these are the successful ready-service results. No account cookies were used.

[Hosted browser/model observations](hosted-browser-model.json): import reused 15 chunks, zero inserts. The actual FLAN-T5 draft for “Does jsonb support indexing?” was **“jsonb support indexing”**. Opened its PostgreSQL 18 JSON Types citation and verified the original indexing statement. “Does jsonb automatically encrypt credit card numbers?” showed insufficient evidence, empty citations/graph paths and no generation control; its trace listed uncovered terms automatically/card/credit/encrypt/numbers. The missing evidence is an encryption/card-protection/key-management basis, not a missing JSON topic match. Landing page and both articles were navigated and visually inspected. In-app viewport sizing was inconsistent and is disclosed; exact 390px checks come from CI, not an invented in-app mobile measurement.

[Deployment log](deployment.txt) · [group contribution verification](group-contributions.json). Both article links were added near the top of Individual Improve and in the new Final Products section in the course record. No Canvas submission.
