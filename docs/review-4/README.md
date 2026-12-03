# Review 4 local improvements

These Review 4 changes are prepared for the separate `review-4-improve` branch. No deployment or Canvas submission is included. The public site still shows the earlier UI; use the local preview to test the fixes.

## Portfolio check

The work cards now contain explicit, underlined button links named after PostgreSQL docs assistant and Physics Study-Guide Content System. Rendered HTML checks confirmed the labels and both destinations returned HTTP 200. Browser regression assertions cover keyboard activation at 1280px and 390px, but could not execute because Chromium startup was denied by macOS (MachPortRendezvousServer, permission denied). Visual layout remains unverified.

## RAG check

An instruction next to the disabled search button tells the reader to click “Import selected excerpts” first. The button references that text with aria-describedby. Rendered HTML checks passed. The existing import/search state logic was preserved.

Codex ran both exact questions against the local HTTP API after importing all three sources. “Does jsonb support indexing?” returned supported_excerpt with chunk pg18-json-f9c8cfba826f39e5 and the PostgreSQL 18 JSON Types introduction citation. The answer quotes that jsonb supports indexing. “Does jsonb automatically encrypt credit card numbers?” returned insufficient_evidence with no answer citations. Full retrieved passages and answers are in [question-traces.json](question-traces.json). These are Codex checks, not Shiv’s earlier test or Kushal’s retry.

## Overall checks

Black and Pylint passed. 107 application tests and 18 lesson contracts passed. Three Chromium tests encountered startup errors, so the full check did not pass. The app browser tool also failed to connect. See [local-checks.txt](local-checks.txt).

## Preview

From this clone, run `python3 studio.py run --plain --port 8014`. Open http://127.0.0.1:8014/portfolio and http://127.0.0.1:8014/rag. If the preview is already running, use it. In plain mode, refresh after template or CSS edits. Ctrl+C stops the server in its terminal.

To rerun checks using the browser installed inside this clone, run `PLAYWRIGHT_BROWSERS_PATH="$PWD/.cache/ms-playwright" python3 studio.py check` from a terminal that permits Chromium startup.

## Actual peer evidence

Shiv reported that Kushal mistook text for a link after following Explore the work to Selected course work. Shiv reported encountering the disabled search button during his own test. Kushal’s retry results for both projects remain pending. Codex implemented these two requested UI changes and ran the checks above. No peer outcome is inferred.

## Repeated evaluation and publication evidence

[Repeated evaluation](repeated-evaluation.json) records the actual imported source set, both exact questions, ranked passages, citation metadata and answers from a fresh temporary local database. Reproduce it with `.venv/bin/python -m scripts.evaluate_review4`. [Evaluation script](../../scripts/evaluate_review4.py).

[Repeated non-browser checks](repeated-checks.txt) passed Black, Pylint, 107 application tests and 18 contracts. This fast run deliberately omits Chromium and does not replace the failed full-run browser evidence above. Browser generation was not rerun for this UI-only change.

[Anonymous public-link checks](public-link-checks.json) confirm that all four hosted review routes return HTTP 200, but the named case-study link and RAG instruction are absent from the live pages. Both repositories are anonymously readable. The private group repo returns 404 anonymously; the authenticated permission check for kaw393939 returned none. The dated Together AI posting redirects to a jobs error page, so it remains historical research rather than a current opening.

[Peer notes and exact retry prompts](peer-notes.md) keep actual supplied feedback separate from pending results.

## Fix rationale and alternatives

The portfolio uses explicit links with project names because Kushal confused the previous presentation with a link. Keeping only the generic label would not identify which case study opens; relabeling alone would retain the large-card interaction. The selected explicit button is a small, visible action with normal keyboard link behavior. These are implementation tradeoffs considered for this write-up, not additional peer feedback.

The RAG instruction explains the prerequisite where Shiv got stuck. Automatically importing on search would change the source-selection flow. An error shown only after clicking would not help a disabled button. The selected instruction preserves the existing import/search behavior. Its effect on Kushal remains untested.

No new Review 4 GitHub issue was opened. The peer-note issue record, source diff, tests and evaluation here document the two actual issues without an invented issue URL. Earlier lesson issues and Review 3 PRs are historical evidence, not Review 4 checks.
