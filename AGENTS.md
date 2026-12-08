# Agent instructions

Single entry point for assistants working in this repo. **Deep dives stay in linked docs.**

---

## Git and go-live

Catalog repo **`paradigm-threat-timeline`** · branch **`main`** · publish origin **`pub1`** (`git://pub1.relaygateway.net:9418/paradigm-threat-timeline.git`; catalog `publish_origin`). Retired Spot remotes `iad1`/`hkg1` may be unreachable.

| Step | Action |
|------|--------|
| 1 | Checkout **`main`**. |
| 2 | **`git push pub1 HEAD:main`** first — server waits for mesh; **push failure = publish failed**. If tip already matches HEAD after peer notify, treat as published. |
| 3 | **`git push gitlab HEAD:main`** after pub1 succeeds, then **`github`**. |

After editing **`content/`**: run **`npm run validate-events`** (pre-commit runs it). Push refreshes Relay QUERY indexes.

---

## What to read for each task

| Task | Document |
|------|----------|
| Timeline maintenance (numbering, events, scripts) | [`docs/AGENT_INSTRUCTIONS.md`](docs/AGENT_INSTRUCTIONS.md) |
| Investigative / epistemic stance | [`docs/INVESTIGATIVE_STRATEGY.md`](docs/INVESTIGATIVE_STRATEGY.md) |
| Writing style, TL;DR, pacing | [`docs/CONTENT_STRATEGY.md`](docs/CONTENT_STRATEGY.md) |
| Prose emphasis in `content/` | [`docs/CONTENT_MARKDOWN_STYLE.md`](docs/CONTENT_MARKDOWN_STYLE.md) |
| Print budget / brevity | [`docs/PRINT_GOALS.md`](docs/PRINT_GOALS.md) |
| Book editions | [`docs/BOOK_EDITIONS_PLAN.md`](docs/BOOK_EDITIONS_PLAN.md) |
| Open questions / contradictions | [`docs/OUTSTANDING_QUESTIONS.md`](docs/OUTSTANDING_QUESTIONS.md) |
| Speculative conclusions | [`docs/CONCLUSIONS.md`](docs/CONCLUSIONS.md) |
| Investigations (separate repo) | [`../paradigm-threat-files/docs/INVESTIGATIONS.md`](../paradigm-threat-files/docs/INVESTIGATIONS.md) |
| Æther vocabulary | [`../paradigm-threat-files/docs/LLM_AETHER_VOCABULARY_MAXWELL_DEBATE.md`](../paradigm-threat-files/docs/LLM_AETHER_VOCABULARY_MAXWELL_DEBATE.md) |
| Blog entries | [`../paradigm-threat-files/docs/BLOG.md`](../paradigm-threat-files/docs/BLOG.md) |
| Dead-URL replacement sweep | [`../paradigm-threat-files/docs/DEAD_URL_REPLACEMENT_SWEEP.md`](../paradigm-threat-files/docs/DEAD_URL_REPLACEMENT_SWEEP.md) |
| Russian book/appendix export (glossary, protect, QA) | [`docs/RUSSIAN_EXPORT.md`](docs/RUSSIAN_EXPORT.md) |

**Hard rules:** Timeline repo does **not** host investigations — link to **paradigm-threat-files** with root-relative paths (`/history/…`). Never implement **CONTENT_STRATEGY** recommendations without user approval.

### Russian exports (short)

1. `npm run export` (English).
2. `npm run export:russian-remote` (LibreTranslate `:5588`) **or** `npm run export:russian-argos-local` if relays are down.
3. Glossary/protect is automatic via `scripts/ru_translate_glossary.py`; curated fixes via `scripts/postprocess_ru_docx.py`.
4. Extend glossary + `_CALQUE_FIXES` when QA finds new hard fails — see [`docs/RUSSIAN_EXPORT.md`](docs/RUSSIAN_EXPORT.md).

*Last updated: 2026-12-08*
