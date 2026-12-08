# paradigm-threat-timeline

**Assistants:** start at [`AGENTS.md`](AGENTS.md).

**Paradigm Threat: The Third Story** — A cross-chronology investigation challenging the official timeline of Earth history — Scaligerian, Fomenko's New Chronology, Saturnian Cosmology, and indigenous traditions.

The PDF and DOCX exports in `export/` are **early drafts of an upcoming book**. They are generated automatically from the research articles in `content/` and should be treated as working drafts: citations are ongoing, sections will be restructured, and conclusions may be revised as new evidence is incorporated. Do not cite page numbers from these drafts.

## Principles

- **Victors write the history.** Mainstream chronology may reflect the perspective of those who controlled record-keeping, not objective fact.
- **Mass-redaction is plausible.** Records could have been altered or destroyed at any point. Absence of a source does not mean it never existed.
- **Add all dates.** We add every relevant date we can find for each event and attempt to calculate alternate dates based on different chronology systems (Saturnian, Fomenko, Scaligerian, Phantom Time, Byzantine, Judaic, indigenous).
- **Investigation over adjudication.** Document claims, trace sources, stay open to alternate chronologies. Do not dismiss a date because mainstream scholarship disagrees.
- **Challenge every paradigm.** The project exists to pose an intellectual challenge to the reigning paradigms of every discipline. If a paradigm cannot survive scrutiny, it does not deserve the authority it claims. Armed with history and ready to debate.

## Structure

- **content/** — Source of truth for timeline events (Relay `content_events` / QUERY)
- **data/timeline-schema.json** — Event and section schema
- **investigations/** — Validation research (e.g. creation dates, source tracing)
- **docs/** — AGENT_INSTRUCTIONS, OUTSTANDING_QUESTIONS, CONCLUSIONS

## Maintaining and Updating the Timeline

1. **Add events** from paradigm-threat-files or new research. Follow `docs/AGENT_INSTRUCTIONS.md`.
2. **Add multiple dates per event** — each `dates[]` entry can have a different `source` (Saturnian, Fomenko, Scaligerian, etc.). Use `note` to explain shifts (e.g. phantom time +1000 years).
3. **Mark duplicates** — use `duplicate_of` and `related_events` for Fomenko-identified duplicates.
4. **Investigate claims** — use `investigations/` for source validation. Document gaps; prefer "source may be redacted" over "claimant erred."
5. **Run scripts** after edits:
   ```bash
   npm run split-chronology   # If adding from paradigm-threat-files
   npm run normalize-events  # Assign dates, rename files
   npm run refactor-sections # Assign sections
   npm run validate-events   # Verify content/ event graph
   ```

## Scripts

```bash
npm run validate-events   # Verify content/ event graph (titles, ids, orphans)
npm run audit-missing     # Ensure content files match XX.YY.ZZ-slug.md
npm run split-chronology  # Extract events from paradigm-threat-files (read-only)
npm run normalize-events  # Dates, filenames, priorities
npm run refactor-sections # Sections, timeline_sources
npm run export            # English DOCX + LibreOffice PDF → export/
npm run export:russian-remote       # RU via LibreTranslate relay (:5588)
npm run export:russian-argos-local  # RU via local Argos (relay fallback)
```

Russian quality (glossary, protect tokens, postprocess, QA checklist): [`docs/RUSSIAN_EXPORT.md`](docs/RUSSIAN_EXPORT.md).

## AI Instructions

- **Cursor:** `.cursor/rules/paradigm-threat-timeline.mdc` — maintenance and investigation principles
- **GitHub Copilot:** `.github/copilot-instructions.md` — repo-wide guidance

## Deployment

To serve the timeline to paradigm-threat-site:

1. Push to **pub1** (Relay publish origin), then gitlab, then github
2. GitHub Pages is enabled from **`main` / root** → `https://paradigm-threat.github.io/paradigm-threat-timeline/`

paradigm-threat-site fetches from `NEXT_PUBLIC_TIMELINE_BASE_URL` (default: `https://paradigm-threat-timeline.pub1.relaygateway.net`). Relay is canonical; GitHub Pages mirrors static `export/` and media.

## Local Development

To test the timeline locally before deploying:

```bash
# From paradigm-threat-timeline
npx serve . -p 3011 --cors

# In paradigm-threat-site .env
NEXT_PUBLIC_TIMELINE_BASE_URL=http://localhost:3011
```
