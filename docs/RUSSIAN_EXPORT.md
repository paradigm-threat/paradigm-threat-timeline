# Russian export (EN → RU)

How to regenerate Russian book/appendix DOCX (+ PDF), and how to keep quality from collapsing under Argos / LibreTranslate.

**Canonical downloads:** Relay `https://paradigm-threat-timeline.pub1.relaygateway.net/export/` (GitHub Pages mirrors the same `export/` tree).

---

## Commands

| Step | Command |
|------|---------|
| 1. English DOCX + PDF | `npm run export` |
| 2a. RU via LibreTranslate relay (preferred when `:5588` is up) | `npm run export:russian-remote` |
| 2b. RU via local Argos (fallback) | `npm run export:russian-argos-local` |
| 3. Curated XML postprocess only | `python3 scripts/postprocess_ru_docx.py` |
| 4. Publish | `git push pub1` → `gitlab` → `github` |

Relay URL override:

```bash
PARADIGM_TRANSLATE_URL='http://pub1.relaygateway.net:5588,http://mesh1.relaygateway.net:5588' \
  npm run export:russian-remote
```

Probe: `bash scripts/export-russian-remote.sh --probe`

Server-side Argos (atlanta3 / LibreTranslate venv): `bash scripts/run-docx-translate-on-atlanta3.sh [export/timeline-book.docx]` — scp’s `translate_docx_argos_on_server.py` **and** `ru_translate_glossary.py`.

---

## Two-pass quality pipeline (required)

1. **Machine translate** with glossary wrap (`scripts/ru_translate_glossary.py`):
   - **Skip** keyword lines, `Original title:` / `Оригинальное название:`, bare `{.class}`, pure URL lines, hashtag-only lines.
   - **Protect** hashtags, URLs, `/repo/paths`, `{.classes}`, ALLCAPS acronyms (`SIGINT`, `NSA`, `CERN`, `RoM`, …).
   - **Force glossary** for high-confusion EN phrases before MT (see table below).
   - **Post-segment** calque fixes (same list as postprocess).
2. **`postprocess_ru_docx.py`** — XML string replace inside the DOCX (TL;DR→Кратко, Norse paragraph, leftover calques). Runs automatically at the end of `run_russian_export`; always run after local Argos.
3. **Human spot-check** — TOC chapter titles, final antibody/clearance tables, any line still >~35% Latin outside citations. Re-run postprocess or extend the glossary; do not ship known hard fails.

Disable glossary wrap only for debugging: `PARADIGM_TRANSLATE_NO_GLOSSARY=1`.

---

## Glossary (force before / restore after MT)

Maintain in **`scripts/ru_translate_glossary.py`** → `GLOSSARY_PHRASES` (longest first). Mirror hard fails in `POST_GLOSSARY_REPLACEMENTS` and `scripts/postprocess_ru_docx.py` (`_CALQUE_FIXES`).

| English | Russian (forced) | Why |
|---------|------------------|-----|
| SIGINT Antibody | антитело SIGINT | Argos → «ЗНАЧИТЕЛЬНОЕ антитело» |
| Concrete threads | Конкретные нити | → «Бетонные нити» |
| intelligence technique | разведывательная техника | → «техника интеллекта» |
| rocky history | непростая история | → «каменистую историю» |
| convert into Monotheism | обратить в монотеизм | → «превратиться в…» |
| living political fuse | живой политический запал | → «политического взрыва» |
| Plausible parallel collateral | правдоподобное параллельное прикрытие | → «обеспечение» |
| easier clearance | проще допуск | → «более легкий зазор» |
| Deep State | Глубинное государство | consistency |
| The Blip / Blip | блип | leftover English in body |
| MudFlood | грязевой потоп | leftover English |
| Indian boarding school(s) | школ(ы)-интернат(ы) для индейцев | «индийских» = India |
| finalize Orbits | стабилизируют орбиты | «работа над Orbits» |
| stick-man / squatting-man | человек-палка / приседающий человек | petroglyph terms |
| Revelation of the Method | «Откровение метода» | RoM |
| War of the Worlds / Secret War | Война миров / Тайная война | titles |
| controlled opposition | контролируемая оппозиция | leftover EN |
| Trail of Tears / Orphan Trains | Тропа слёз / Сиротские поезда | |

When QA finds a new hard fail: add to **both** `GLOSSARY_PHRASES` (if EN source is stable) **and** `POST_GLOSSARY_REPLACEMENTS` / `_CALQUE_FIXES` (if only the bad RU string is stable).

---

## Protect tokens (do not translate)

| Kind | Examples |
|------|----------|
| Hashtags | `#PriscaSapientia` — never translate tag bodies (`#five` ↛ `#пять`) |
| URLs | `https://…` |
| Repo paths | `/science/nukes/investigations/…` |
| Markdown crumbs | `{.book-illustration}` |
| Acronyms | `SIGINT`, `NSA`, `CERN`, `SAFIRE`, `RoM`, `MFEE`, … |
| Bibliographic English titles | Prefer leave on `Original title:` / source lines (skip prefixes) |

---

## Known calques still worth a human pass

- **timeline** → often «временная линия/шкала»; prefer **хронология** in product sense (partially post-fixed).
- **gap** (plasma ring shadow) vs **clearance** (security) — both can become «зазор»; glossary fixes clearance; astronomy may need «разрыв».
- Imperative aspect: «объявляйте» → «объявлять» (RoM definition line).
- Filename underscores sometimes eaten by DOCX generation — fix in generators, not MT.

---

## Prefer relay when available

LibreTranslate on Relay (`:5588`) with the same glossary wrap is preferred over raw public Google (`deep-translator` hits rate limits). Local Argos is the offline fallback (`export:russian-argos-local`).

---

*Last updated: 2026-12-08*
