#!/usr/bin/env bash
# Local Argos EN→RU for export/timeline-*.docx when LibreTranslate relays (:5588) are down.
# Prerequisite: npm run export
# Requires: .venv with argostranslate + en→ru package, python-docx
#
# Usage:
#   bash scripts/export-russian-argos-local.sh
#   npm run export:russian-argos-local
#
# After DOCX: runs postprocess_ru_docx.py, then LibreOffice → *-ru.pdf when available.
# See docs/RUSSIAN_EXPORT.md
set -euo pipefail
export PYTHONUNBUFFERED=1

REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
VENV="$REPO/.venv"
PY="$VENV/bin/python"
PIP="$VENV/bin/pip"
EXPORT="$REPO/export"

if [[ ! -x "$PY" ]]; then
  echo "No .venv — run: npm run export   (or: python3 -m venv .venv)" >&2
  exit 1
fi

"$PIP" install -q --upgrade python-docx argostranslate

for f in timeline-book.docx timeline-appendix.docx; do
  if [[ ! -f "$EXPORT/$f" ]]; then
    echo "Missing $EXPORT/$f — run: npm run export" >&2
    exit 1
  fi
done

# Ensure en→ru model
"$PY" - <<'PY'
import argostranslate.package
import argostranslate.translate
installed = argostranslate.translate.get_installed_languages()
have = any(
    getattr(l, "code", None) == "en"
    and any(getattr(t, "code", None) == "ru" for t in l.translations_to)
    for l in installed
)
if not have:
    print("Installing Argos English → Russian package…", flush=True)
    argostranslate.package.update_package_index()
    pkg = next(
        p
        for p in argostranslate.package.get_available_packages()
        if p.from_code == "en" and p.to_code == "ru"
    )
    argostranslate.package.install_from_path(pkg.download())
print("Argos en→ru ready.", flush=True)
PY

WORKERS="${PARADIGM_ARGOS_WORKERS:-2}"
echo "=== Argos local: timeline-book ==="
"$PY" "$REPO/scripts/translate_docx_argos_on_server.py" \
  "$EXPORT/timeline-book.docx" "$EXPORT/timeline-book-ru.docx" --workers "$WORKERS"
echo "=== Argos local: timeline-appendix ==="
"$PY" "$REPO/scripts/translate_docx_argos_on_server.py" \
  "$EXPORT/timeline-appendix.docx" "$EXPORT/timeline-appendix-ru.docx" --workers "$WORKERS"

echo "=== Postprocess RU DOCX ==="
"$PY" "$REPO/scripts/postprocess_ru_docx.py" --no-backup

if command -v libreoffice &>/dev/null; then
  echo "=== LibreOffice RU PDFs ==="
  libreoffice --headless --convert-to pdf --outdir "$EXPORT" \
    "$EXPORT/timeline-book-ru.docx" "$EXPORT/timeline-appendix-ru.docx"
else
  echo "WARNING: LibreOffice not found — skipping RU PDF conversion."
fi

echo "=== Done ==="
ls -lh "$EXPORT"/timeline-*-ru.* 2>/dev/null || true
echo "See docs/RUSSIAN_EXPORT.md for QA checklist."
