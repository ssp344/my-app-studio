> Historical extractive release. [Current graph and generation release](graph-release.md).

# Review 3 checked release — December 1, 2026

This release continues `review-2-build`. The portfolio and assistant use the existing isolated deployment at `/home/deploy/apps/is373-individual-review`, Compose project `is373-individual-review`, file `compose.review.yaml`, service `review`. Review 1/2 records and evidence stay intact.

## Changed behavior and regression

Previously “Does jsonb automatically encrypt credit card numbers?” returned a storage paragraph as `supported_excerpt`. `regression-before.txt` preserves two failing tests on the old code. The revised guard requires content-term coverage in the quoted excerpts (and command identity from headings), using a small explicit normalization vocabulary. Unknown terms are retained and must be covered. It refuses unsupported predicates and mixed supported/unsupported questions. `regression-after.txt` records the passing tests. Ranked passages remain visible on refusal but are not presented as answer citations. The UI says “Matched excerpts · verify the source.”

This is a conservative lexical check, **not semantic entailment**. It can reject valid paraphrases and can still accept misleading questions whose words all occur in the text. The narrow corpus and these limits remain visible. It does not prove correctness for arbitrary questions.

Selected-source filtering occurs before ranking and answer selection. A source-filter regression imports everything, selects only JSON, and checks that COPY evidence cannot supply an answer. A COPY-only comparison also refuses if client-side evidence is missing. Existing positive questions still require real citations with text in the answer and matching source URLs.

## Persistence

`restart-check.json` records the hosted container's actual stored IDs, count, and SHA-256 digest of JSON-serialized `(id, record)` rows sorted by ID. Before/after restart: 15 records and digest `9d3c74e216686b13d81c9fed2961468ef7be43453acd595c2639ad9ca23788b6`. Only `review` restarted. A short initial connection-refused response during startup was retried; the successful query happened **before reimport**, then the import inserted zero. Unrelated container IDs stayed unchanged. This is service-restart persistence, not a disaster-recovery/backup test.

## Scope and assignment gap

[Individual brief](https://github.com/kaw393939/is373-studio/blob/main/docs/projects/individual.md) requires real retrieval and generation and a chosen vector or graph database; [milestones](https://github.com/kaw393939/is373-studio/blob/main/docs/course/milestones.md) describe Checked Release. The app remains **TF-IDF/cosine, SQLite, extractive output**, without an LLM, learned embeddings, pgvector, or a graph database. It does not satisfy the full generative RAG brief. Three manuals contribute 15 paragraphs, not five full documents; the equivalent small corpus scope needs instructor acceptance.

The existing review container has a 192 MB/0.5 CPU cap on a 961 MB shared server. Inspection found no provider-related environment variable names, `ollama`, `llama-server`, or system Ollama model directory. Local environment inspection also found no model-provider variable names. Secret values were not printed. No paid account, new credential or model download is assumed authorized. Completion needs an approved model/provider, private credentials and an explicit usage budget or approved no-cost endpoint; then real embeddings/vector storage (or the justified graph alternative), generation, provenance validation, request limits and hosted tests. No model-backed behavior is claimed.

The earlier [source/import research](../review-2/source-import.md) compares graph and vector choices. Paragraph boundaries preserve the full original explanation and source fragment; content hashes and version-18 provenance remain unchanged. TF-IDF is a transparent keyword baseline, not a learned embedding model. Typed graph relationships would model command → file-reader and retain passage evidence, but that alternative is unimplemented. The new guard versus the previous topic-only guard is the bounded comparison: same corpus and questions; old negative failures, new refusal, retained positive citations. It is not a vector/graph performance experiment.

## Permissions and limits

Review pages, sources, fixed-snapshot activation (`/api/review/import`), and queries are intentionally public. Activation can only insert the three bundled licensed public snapshots; there is no caller-controlled URL/file import, delete, overwrite, account data, private corpus, or admin action in this API. Source IDs are validated before mutation. Member/admin roles belong to the reused bookstore foundation. Local full checks exercise anonymous 401, member 403, admin 200, direct page/API requests, signup role rejection, and live-session role changes. Public proxy routing exposes only the review routes; bookstore login/admin paths on this hostname are outside that router and must not be mistaken for tested hosted bookstore access.

The prototype has query length/source-count bounds and a container resource cap, but no dedicated public review rate limiter. A paid generation endpoint must not be enabled before authentication/quotas and request limits are added. Account/session data and credentials are excluded from evidence. The PostgreSQL notices, raw snapshots and chunk metadata are retained unchanged. Group OpenStax material is not added to the individual corpus.

## Setup and recovery

Use Python 3.12+ and `python3 studio.py setup`, then `python3 studio.py check`. Start locally with `python3 studio.py run --plain --port 8001`; open `/portfolio` and `/rag`. The full local check uses isolated temporary accounts, not production data. On this laptop an existing environment with the same pinned dependencies was reused. A first sandbox attempt could not launch Chromium or bind a test server; the authorized full run is recorded separately.

Deployment transfers only `app/`, `studio_tools/`, `corpus/`, `Dockerfile.review`, `requirements-runtime.txt`, `.dockerignore`, `compose.review.yaml` and a `SOURCE_REVISION` marker. Keep `.env.review` private and unchanged. From the existing directory run `sudo docker compose -f compose.review.yaml config --quiet`, `sudo docker compose -f compose.review.yaml build review`, and `sudo docker compose -f compose.review.yaml up -d --no-deps review`. Do not use `down`, `-v`, or restart shared services. Rollback replaces the same source bundle from the prior commit and rebuilds only `review`; keep the volume and `.env.review`. Never solve a persistence failure by reimporting first.

## Attribution

Shiv supplied this release scope, the exact failing question and preservation requirements. Verified group contributions are the existing planning reviews/approvals and documentation activity linked from the portfolio. Codex wrote the guard, regression/browser checks, revised case studies, deployment/evidence and record. New tests are Codex observations. No new student interpretation, peer feedback, group build outcome, or Canvas submission is asserted.

## Observed release results

Deployed code: `aed645b47217ef19cf2e06d8cb34a15f2ab4f122` ([PR #8](https://github.com/ssp344/my-app-studio/pull/8)). The source hashes in `deployment.txt` match this checkout. `restart-fixed-check.json` repeats the 15-record/identical-digest restart check on the fixed code, with a query before reimport and zero inserts afterward. `hosted-checks.json` records eight HTTPS question cases, six invalid requests, three isolation cases, matching license text, and healthy pre-existing sites. `hosted-container-permissions.json` distinguishes actual service anonymous denials from disposable deployed-code member/admin checks; no production account was altered.

`hosted-browser.json` records all four pages at 390×844, skip-to-main, keyboard Work/Direction navigation, the group case link, displayed refusal, positive JSON citation and changed-source state. Screenshots were visually inspected. A first browser evidence script tried to read text from a collapsed trace using `inner_text`; the script was corrected to use `text_content` and rerun. One HTTPS check during restart received an unavailable non-JSON response; post-readiness checks passed. These interrupted checks are not represented as passes.

[CI run 46714921048](https://github.com/ssp344/my-app-studio/actions/runs/46714921048) passed `check` (Ubuntu) and `windows` for the deployed code revision. `ci.json` is authenticated readback of the jobs and steps. Later documentation/evidence revisions are distinguished from deployed runtime code.

Final hosted link inventory: 35 links, 30 public HTTP 200; fragments found where checked. Five private group links returned anonymous HTTP 404 and were verified separately through authenticated GitHub reads. Public contact remains unconfirmed. See `links.json`; private access is not counted as public success.
