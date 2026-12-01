# PostgreSQL graph retrieval and browser generation

The question “Who reads the file for SQL COPY with a file name?” resolves to a typed file-reader relationship. Its named graph is the ID of the PostgreSQL 18 paragraph that supports the fact. The matching paragraph is ranked first. Select **Generate a draft from these sources** to run quantized FLAN-T5-small on your own device. The first use downloads approximately 95 MB of weights. No account, credential, payment method or hosted inference service is needed.

The published course brief allows a graph-only project. Oxigraph 0.5.13 stores seven curated RDF quads. The Docker build imports the versioned N-Quads into an on-disk Oxigraph index, and the deployed service opens it read-only. Local development loads the identical dataset into an in-memory Oxigraph store. Question terms select entities and relation types. Only paths whose evidence IDs are active in the selected SQLite corpus can affect ranking. TF-IDF provides the original lexical baseline and fallback. The API exposes graph paths, quotations and source IDs. Each of the seven relationships has a supporting paragraph. The remaining excerpts can still be retrieved lexically. Embedding and vector storage are unnecessary for this architecture.

[Course brief](https://github.com/kaw393939/is373-studio/blob/main/docs/projects/individual.md) · [Graph data](../../corpus/relationships.nq) · [Database and retrieval](../../app/features/review_graph.py) · [Source manifest and license](../review-2/source-import.md).

The web worker runs Transformers.js 2.17.2 and ONNX Runtime Web 1.14.0 with one WebAssembly SIMD thread. The pinned model revision is `311454e83bc784267fd7eef5940ee854144abbec`. Greedy decoding stops at 64 new tokens. Only evidence behind answer citations goes into the model. When typed facts match, the model receives those facts with the question. Otherwise it gets the cited paragraphs. Opening the trace shows the exact paths and IDs. Refusals have no generation button. On download or device failure the reader can still inspect the source excerpts. Generative output can omit details or make mistakes. Check it against the cited passage.

[Model and license](https://huggingface.co/Xenova/flan-t5-small/tree/311454e83bc784267fd7eef5940ee854144abbec) · [Worker](../../app/static/model-worker.js) · [Bundled runtime and notices](../../app/static/model-runtime/).

## Setup

Run `python3 studio.py setup`, `python3 studio.py check`, then `python3 studio.py run --plain`. Open `/rag`, select and import reviewed excerpts, ask a question, then generate. First use needs HTTPS access to the public model files and a compatible browser. The server never sends the question to a model provider.

Use the existing isolated Compose deployment and volume as described in [the deployment guide](../review-2/deployment.md). Build only `review` and use `up -d --no-deps review`. On a **fresh** production corpus, a trusted operator runs `sudo docker compose -f compose.review.yaml exec -T review python -m app.features.publish_review` once. It publishes the bundled passages transactionally. Public import requests in production can only select records already published. On an existing volume, verify the saved count, IDs and digest and query before running the publisher. Graph publication occurs at image build time. A source revision requires reviewing and republishing its edges. HTTP clients cannot edit the graph. The single-worker production app limits public query/selection requests to 120 combined per rolling minute. Browser generation uses the visitor’s CPU and memory.

## Evaluation

The first local generation trial supplied both the SQL and psql paragraphs. The model incorrectly answered “psql” for SQL COPY with a filename. The revised input uses the matched, citation-backed graph fact. With the same question and model, the answer changed to “PostgreSQL server.” The JSON indexing question produced “jsonb support indexing.” The encryption question refused before model execution. This comparison checks two specific grounded answers and one refusal. It does not measure general accuracy.

[Initial local model outputs](local-generation-initial.json) · [Revised local model outputs](local-generation.json) · [Full local checks](local-graph-checks.txt).

Codex implemented and tested this release. Shiv requested the no-cost choice, private group evidence and explicit public contact consent.

## Hosted results

The deployed HTTPS page produced “PostgreSQL server” and “jsonb support indexing” from the real model. Encryption refused before generation. [Actual model outputs](hosted-ready-generation.json). [API evaluation](hosted-graph-checks.json), [browser checks](hosted-graph-browser.json), [graph/chunk restart evidence](restart-graph-check.json) and [deployment log](graph-deployment.txt) record the completed release. An initial browser attempt during restart received HTTP 502. The ready-service rerun passed. Ubuntu and Windows passed for runtime fe8d4e4 in [run 46718414208](https://github.com/ssp344/my-app-studio/actions/runs/46718414208).
