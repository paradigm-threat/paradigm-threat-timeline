#!/usr/bin/env python3
"""
Russian export glossary + protect/skip helpers for Argos / LibreTranslate / deep-translator.

Used by:
  - scripts/export_translate_util.py (relay / DeepL / Google)
  - scripts/translate_docx_argos_on_server.py (local or server Argos)
  - docs/RUSSIAN_EXPORT.md (human checklist)

Pipeline (wrap_translate_fn):
  1. Skip protected paragraphs (keywords, original titles, markdown class crumbs, pure URLs).
  2. Mask glossary phrases (EN multi-word → placeholder → fixed RU after MT).
  3. Mask protect-tokens (hashtags, URLs, paths, {.classes}, ALLCAPS acronyms).
  4. Call the machine translator.
  5. Unmask placeholders; apply POST_GLOSSARY_REPLACEMENTS for known calques.
"""

from __future__ import annotations

import re
from typing import Callable

# ---------------------------------------------------------------------------
# Skip whole paragraphs (do not send to MT)
# ---------------------------------------------------------------------------
_SKIP_PREFIXES = (
    "keywords:",
    "ключевые слова:",
    "original title:",
    "оригинальное название:",
    "url:",
    "in-repo:",
)

_SKIP_EXACT = re.compile(
    r"^\s*(\{\.[\w-]+\}|https?://\S+)\s*$",
    re.IGNORECASE,
)


def should_skip_paragraph(text: str) -> bool:
    """True when the block should stay English / as-written."""
    t = text.strip()
    if not t:
        return True
    if _SKIP_EXACT.match(t):
        return True
    low = t.lower()
    for p in _SKIP_PREFIXES:
        if low.startswith(p):
            return True
    if re.fullmatch(r"(?:#[\w.-]+\s*)+", t):
        return True
    return False


# ---------------------------------------------------------------------------
# Glossary: EN phrases → fixed RU (longest-first; applied via placeholders)
# ---------------------------------------------------------------------------
GLOSSARY_PHRASES: list[tuple[str, str]] = [
    ("Plausible parallel collateral", "правдоподобное параллельное прикрытие"),
    ("plausible parallel collateral", "правдоподобное параллельное прикрытие"),
    ("Revelation of the Method", "«Откровение метода»"),
    ("SIGINT Antibody", "антитело SIGINT"),
    ("Sigint Antibody", "антитело SIGINT"),
    ("Indian boarding schools", "школы-интернаты для индейцев"),
    ("Indian boarding school", "школа-интернат для индейцев"),
    ("intelligence technique", "разведывательная техника"),
    ("living political fuse", "живой политический запал"),
    ("easier clearance", "проще допуск"),
    ("Concrete threads", "Конкретные нити"),
    ("concrete threads", "конкретные нити"),
    ("rocky history", "непростая история"),
    ("convert into Monotheism", "обратить в монотеизм"),
    ("convert to Monotheism", "обратить в монотеизм"),
    ("Deep State", "Глубинное государство"),
    ("New Chronology", "Новая хронология"),
    ("MudFlood Energetic Event", "энергетическое событие грязевого потопа"),
    ("MudFlood", "грязевой потоп"),
    ("Mudflood", "грязевой потоп"),
    ("mudflood", "грязевой потоп"),
    ("The Blip", "блип"),
    ("stick-man/squatting-man", "человек-палка / приседающий человек"),
    ("stick-man", "человек-палка"),
    ("squatting-man", "приседающий человек"),
    ("War of the Worlds", "Война миров"),
    ("Secret War", "Тайная война"),
    ("controlled opposition", "контролируемая оппозиция"),
    ("Controlled Opposition", "Контролируемая оппозиция"),
    ("orphan trains", "сиротские поезда"),
    ("Orphan Trains", "Сиротские поезда"),
    ("Trail of Tears", "Тропа слёз"),
    ("Prisca sapientia", "prisca sapientia"),
    ("finalize Orbits", "стабилизируют орбиты"),
    ("finalize orbits", "стабилизируют орбиты"),
]

POST_GLOSSARY_REPLACEMENTS: list[tuple[str, str]] = [
    ("ЗНАЧИТЕЛЬНОЕ антитело", "антитело SIGINT"),
    ("Значительное антитело", "антитело SIGINT"),
    ("Бетонные нити", "Конкретные нити"),
    ("бетонные нити", "конкретные нити"),
    ("техника интеллекта", "разведывательная техника"),
    ("Техника интеллекта", "Разведывательная техника"),
    ("каменистую историю", "непростую историю"),
    ("каменистая история", "непростая история"),
    ("превратиться в монотеизм", "обратить в монотеизм"),
    ("превратиться в Монотеизм", "обратить в монотеизм"),
    ("живого политического взрыва", "живого политического запала"),
    ("Правдоподобное параллельное обеспечение", "Правдоподобное параллельное прикрытие"),
    ("правдоподобное параллельное обеспечение", "правдоподобное параллельное прикрытие"),
    ("более легкий зазор", "проще допуск"),
    ("более лёгкий зазор", "проще допуск"),
    ("Лондон горит на земле", "Лондон сгорает дотла"),
    ("был предсказан апокалипсисом", "был предсказанным апокалипсисом"),
    ("индийских школ-интернатов", "школ-интернатов для индейцев"),
    ("индийские школы-интернаты", "школы-интернаты для индейцев"),
    ("завершают работу над Orbits", "стабилизируют орбиты"),
    ("завершают работу над орбитами", "стабилизируют орбиты"),
    ("предшествующая Blip", "предшествующая блипу"),
    ("связанная с Blip", "связанная с блипом"),
    ("с Blip.", "с блипом."),
    (" к Blip", " к блипу"),
    ("Blip Framework", "рамка блипа"),
    ("синхронизация временной линии", "синхронизация хронологии"),
    ("Синхронизация временной линии", "Синхронизация хронологии"),
    ("основной временной линии", "основной хронологии"),
    ("этой временной линии", "этой хронологии"),
    ("на этой временной линии", "на этой хронологии"),
    ("временной шкалы истории Земли", "хронологии истории Земли"),
    ("объявляйте план открыто", "объявлять план открыто"),
    ("Правда АНБ", "истина SIGINT АНБ"),
    ("ночные тени зазоры", "ночные теневые разрывы"),
    ("арочный зазор", "арочный разрыв"),
]

# ---------------------------------------------------------------------------
# Protect tokens (restore verbatim after MT)
# ---------------------------------------------------------------------------
_ACRONYM_KEEP = (
    "SIGINT",
    "HUMINT",
    "COMINT",
    "ELINT",
    "NSA",
    "CIA",
    "FBI",
    "KGB",
    "CERN",
    "LHC",
    "NASA",
    "USSR",
    "MFEE",
    "RoM",
    "TTS",
    "OCR",
    "PDF",
    "DOCX",
    "DNA",
    "GPS",
    "API",
    "HTTP",
    "HTTPS",
    "URL",
    "IEEE",
    "SAFIRE",
    "STARGATE",
    "OSS",
    "DIA",
    "WWI",
    "WWII",
    "WW2",
    "WW3",
    "BCE",
    "CE",
)

_HASHTAG = re.compile(r"#[\w.-]+")
_URL = re.compile(r"https?://[^\s\]>)\"']+")
_MD_CLASS = re.compile(r"\{\.[\w-]+\}")
_REPO_PATH = re.compile(r"(?<![A-Za-z0-9])(/[a-z0-9][\w./-]{2,})")
_ACRONYM_RE = re.compile(
    r"\b(" + "|".join(sorted(_ACRONYM_KEEP, key=len, reverse=True)) + r")\b"
)
_PLACEHOLDER_FIX = re.compile(r"⟦\s*P\s*(\d+)\s*⟧")


def _apply_spans(
    work: str,
    spans: list[tuple[int, int, str]],
    take,
) -> str:
    if not spans:
        return work
    spans = sorted(spans, key=lambda x: x[0])
    cleaned: list[tuple[int, int, str]] = []
    last_end = -1
    for s, e, tok in spans:
        if s < last_end:
            continue
        if "⟦P" in tok:
            continue
        before = work[:s]
        if before.rfind("⟦") > before.rfind("⟧"):
            continue
        cleaned.append((s, e, tok))
        last_end = e
    out: list[str] = []
    cursor = 0
    for s, e, tok in cleaned:
        out.append(work[cursor:s])
        out.append(take(tok))
        cursor = e
    out.append(work[cursor:])
    return "".join(out)


def protect_text(text: str) -> tuple[str, dict[str, str]]:
    """Mask protect-tokens first, then glossary phrases. Returns (masked, placeholder→restore)."""
    mapping: dict[str, str] = {}
    work = text
    n = [0]

    def take(token: str) -> str:
        key = f"⟦P{n[0]}⟧"
        n[0] += 1
        mapping[key] = token
        return key

    # 1) Protect fragile tokens first so glossary cannot rewrite inside #hashtags / URLs
    spans: list[tuple[int, int, str]] = []
    for rx in (_URL, _HASHTAG, _MD_CLASS, _REPO_PATH):
        for m in rx.finditer(work):
            spans.append((m.start(), m.end(), m.group(0)))
    work = _apply_spans(work, spans, take)

    # 2) Glossary phrases on the remaining prose (placeholders already opaque)
    for en, ru in GLOSSARY_PHRASES:
        if en in work:
            work = work.replace(en, take(ru))

    # 3) Protect remaining ALLCAPS acronyms (after glossary so "SIGINT Antibody" can match)
    ac_spans: list[tuple[int, int, str]] = []
    for m in _ACRONYM_RE.finditer(work):
        ac_spans.append((m.start(), m.end(), m.group(0)))
    work = _apply_spans(work, ac_spans, take)

    return work, mapping


def unprotect_text(text: str, mapping: dict[str, str]) -> str:
    if not mapping:
        return text
    out = _PLACEHOLDER_FIX.sub(r"⟦P\1⟧", text)
    # Restore longer keys first in case of digit ambiguity (P1 vs P10)
    for key in sorted(mapping.keys(), key=lambda k: -len(k)):
        out = out.replace(key, mapping[key])
    return out


def apply_post_glossary(text: str) -> str:
    out = text
    for old, new in POST_GLOSSARY_REPLACEMENTS:
        if old in out:
            out = out.replace(old, new)
    return out


def wrap_translate_fn(translate_fn: Callable[[str], str]) -> Callable[[str], str]:
    """Wrap any segment translator with skip / protect / glossary / post fixes."""

    def inner(s: str) -> str:
        if not s or not s.strip():
            return s
        if should_skip_paragraph(s):
            return s
        masked, mapping = protect_text(s)
        prose = _PLACEHOLDER_FIX.sub(" ", masked)
        prose = re.sub(r"⟦P\d+⟧", " ", prose)
        if not re.search(r"[A-Za-z]", prose):
            return apply_post_glossary(unprotect_text(masked, mapping))
        try:
            translated = translate_fn(masked)
        except Exception:
            return apply_post_glossary(unprotect_text(masked, mapping))
        return apply_post_glossary(unprotect_text(translated, mapping))

    return inner
