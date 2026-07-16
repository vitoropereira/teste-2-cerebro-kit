#!/usr/bin/env bash
# Gera o zip de entrega. Roda os testes e a auditoria antes — se falhar, não empacota.
set -euo pipefail

cd "$(dirname "$0")/../.."
VERSION=$(cat .kit/VERSION)
ZIP="kit-segundo-cerebro-${VERSION}.zip"

echo "→ Testes"
python3 -m unittest discover -s .kit/tests

echo "→ Auditoria"
python3 .kit/bin/auditar.py

if [ -d cerebro ]; then
  echo "✗ ABORTADO: existe um cerebro/ aqui. O template não pode ser entregue com cérebro."
  echo "  Rode: rm -rf cerebro .claude"
  exit 1
fi

echo "→ Empacotando"
rm -f "$ZIP"
zip -r "$ZIP" . \
  -x '.git/*' -x '.superpowers/*' -x '.claude/*' -x '.kit/tests/fantasmas/*' -x '*/__pycache__/*' -x '*.pyc' -x '.DS_Store' -x '*.zip' \
  > /dev/null

if unzip -l "$ZIP" | grep -qE '\.superpowers/|\.git/|\.claude/|__pycache__|cerebro/|tests/fantasmas/'; then
  echo "✗ ABORTADO: o zip contém artefatos que não deviam ser entregues."
  unzip -l "$ZIP" | grep -E '\.superpowers/|\.git/|\.claude/|__pycache__|cerebro/|tests/fantasmas/' | head
  exit 1
fi

echo "✓ $ZIP ($(du -h "$ZIP" | cut -f1))"
