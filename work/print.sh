set -e
ROOT=/Users/apple/.cache/codex-runtimes/codex-primary-runtime/dependencies
$ROOT/python/bin/python edit/handout.py
$ROOT/native/poppler/bin/pdftoppm -scale-to 1600 -singlefile -png output/pdf/魔壶拆解_双袋练习单.pdf tmp/pdfs/proof
$ROOT/native/poppler/poppler/bin/pdftotext -layout output/pdf/魔壶拆解_双袋练习单.pdf tmp/pdfs/check.txt
