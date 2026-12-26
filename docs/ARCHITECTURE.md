# JGrassroot: System Architecture (2026-12-26)

Private research system for long-term tracking of Japanese grassroots sentiment.
All docs in this repo are written for collaborating agents, in English.
No public-facing material.

## Stack
- Python 3.12 (backend + data + collection + LLM pipeline).
- Display: TypeScript + React + Vite (or static export); cloud map via
  deck.gl / PixiJS (WebGL point layer) + ECharts (time series).
- Storage: SQLite (job queue / review state / raw metadata) + DuckDB/Parquet
  (comments + vectors) to start; migrate to PostgreSQL + pgvector when scale
  forces it. No Redis / Kafka / Elasticsearch.
- Japanese preprocessing: SudachiPy (tokenization/lemmatization),
  fastText/langdetect language filter, simhash/MinHash for copypasta dedup.
- Deploy: local Linux / private VPS, Docker Compose (collector / worker / web).

## Collector coupling: two-table contract + plugin registry
- Unified Raw Schema: every collector (YouTube, Hatena RSS, 5ch archive
  import, sentinel) writes only to `raw_items`
  (source, external_id, thread_id, parent_id, published_at, fetched_at,
  text_raw, meta_json, cohort_type, batch_id), preserving hierarchy + batch.
- Job queue: `jobs` state machine
  pending -> cleaned -> sampled -> encoded -> reviewed -> published.
  Collectors insert job rows per finished batch; workers poll. Swapping a
  source means swapping one collector plugin; downstream unchanged.
- Sentinel isolation: non-reproducible leads (e.g. FB/IG Japanese daily)
  go to `sentinel_leads` only, feeding candidate terms for the next sampling
  round. Never mixed into the raw_items denominator.

## LLM division of labor (never the whole job)
1. Deterministic rules first: language/length/dedup/copypasta in code,
   cutting 70%+ of useless tokens.
2. Structured-output coding on sampled items only, forced JSON Schema:
   topic, stance (criticism/defense/passive-acceptance/neutral),
   attribution, action_intent (vent/help-seeking/escape/mobilize),
   sarcasm_flag (suspected irony / insufficient context, never hard-judged),
   evidence_span (quoted source sentence).
3. Small model batch-codes everything; strong model reviews high-uncertainty
   / suspected-irony items; human blind-labels 200-300 gold items
   (confusion matrix, kappa, version drift).
4. Clustering human-in-the-loop: multilingual-e5 / bge-m3 embeddings +
   HDBSCAN first; LLM only drafts folk-phrase cluster names and the
   "three findings" text. Naming, conclusions, source links are human calls.

## Repo boundary (this repo vs local-only)
In this repo: schema/ (contracts + versioned codebook YAML), pipeline/
(deterministic cleaning, stratified sampling, IPW weights, LLM structured
coding, gold-set evaluation, clustering/export), collectors/interface.py +
collectors/mock/ (abstract interface + synthetic data), web/ (cloud map /
time slider / theory cards / material library, read-only aggregates),
docs/ + tests/ (contract tests, golden regressions).
Never in this repo: real collector implementations (anti-bot, sessions,
cookies, proxies), raw corpus and backups, env vars / API keys, sentinel
scrapers, rate-limit logs, local schedulers.
Guardrails: local collectors live outside this git tree (entry point /
COLLECTOR_MODULE_PATH mount); CI runs gitleaks + path blacklist so no agent
can accidentally commit cookies/data/raw/scrapers. The two sides couple only
through the Ingestion Contract (JSONL / Parquet schema in schema/).

## Sources
Three discourse layers + sentinel (see docs/SOURCES.md): A grassroots
(YouTube/5ch/Hatena/note comments, mood coding), B media & commentary
(editorials, magazines, web media; frame/claim coding), C institutional
(academia, government surveys/white papers, think tanks, VC theses;
category/budget coding). Unlike the Douyin-only reference project, Japan's
open information environment makes B and C first-class primary sources.
Layers keep separate denominators; cross-layer timing is a core output.

## Current state (2026-12-26)
- Local collector exists (yt-dlp, 46-channel registry); pilot collected
  245 videos / 22,052 comments into local SQLite, prefiltered 14,069,
  coding queue 12,948, open-coding sample 500 + LLM draft codebook v0
  (42 mood clusters) done locally.
- Pending: ETL pilot data into raw_items contract (no re-collection),
  jobs state machine, sentinel_leads table, SudachiPy/simhash cleaning,
  IPW weights, action_intent/evidence_span in full coding, embedding
  clustering, web cloud map.
