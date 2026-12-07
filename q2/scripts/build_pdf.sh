#!/usr/bin/env bash
# Gera q2/docs/relatorio_q2.pdf a partir de q2/docs/relatorio_q2.md
set -e

BASE="$(cd "$(dirname "$0")/.." && pwd)"
BUILD="$BASE/build"
CHROME="/cygdrive/c/Program Files/Google/Chrome/Application/chrome.exe"
mkdir -p "$BUILD"

# Copia as figuras para o HTML conseguir carregar os caminhos relativos
if [ -d "$BASE/docs/figuras" ]; then
  rm -rf "$BUILD/figuras"
  cp -r "$BASE/docs/figuras" "$BUILD/figuras"
fi

# Converte o caminho do projeto para o formato do WSL (pandoc roda no WSL)
WINBASE="$(cygpath -m "$BASE")"
WSLBASE="$(wsl.exe wslpath -a "$WINBASE" | tr -d '\r')"

CSS='<style>
@page { size: A4; margin: 17mm 15mm 15mm 15mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1f2328; }
h1 { font-size: 20pt; color: #0b3d63; border-bottom: 2px solid #0b3d63; padding-bottom: 5px; margin: 0 0 14px; }
h2 { font-size: 14pt; color: #0b3d63; margin: 20px 0 8px; page-break-after: avoid; }
h3 { font-size: 11.5pt; color: #24475f; margin: 14px 0 6px; page-break-after: avoid; }
p, li { text-align: justify; }
* { -webkit-print-color-adjust: exact; print-color-adjust: exact; }

code { font-family: Consolas, "Cascadia Mono", "DejaVu Sans Mono", monospace;
       font-size: 8.8pt; background: #eef1f4; border: 1px solid #e1e4e8;
       border-radius: 3px; padding: 0 3px; }

pre { font-family: Consolas, "Cascadia Mono", "DejaVu Sans Mono", monospace;
      font-size: 8.0pt; line-height: 1.4; margin: 8px 0; white-space: pre-wrap;
      word-break: break-word; page-break-inside: avoid; border-radius: 5px;
      padding: 9px 11px; }

pre.sourceCode { background: #f6f8fa; border: 1px solid #d0d7de;
                 border-left: 4px solid #2f81f7; color: #24292f; }
pre.sourceCode code { background: none; border: none; padding: 0; font-size: 8.0pt; color: inherit; }
pre.sourceCode a { color: inherit; text-decoration: none; }
pre.sourceCode .kw, pre.sourceCode .cf { color: #cf222e; }
pre.sourceCode .dt, pre.sourceCode .dv, pre.sourceCode .bn, pre.sourceCode .fl,
pre.sourceCode .ch, pre.sourceCode .cn, pre.sourceCode .sc, pre.sourceCode .im,
pre.sourceCode .va, pre.sourceCode .at, pre.sourceCode .op { color: #0550ae; }
pre.sourceCode .st, pre.sourceCode .vs, pre.sourceCode .ss { color: #0a3069; }
pre.sourceCode .co, pre.sourceCode .do, pre.sourceCode .pp, pre.sourceCode .cv,
pre.sourceCode .in { color: #6e7781; font-style: italic; }
pre.sourceCode .fu, pre.sourceCode .bu, pre.sourceCode .ex { color: #8250df; }
pre.sourceCode .al, pre.sourceCode .wa, pre.sourceCode .an { color: #953800; }
pre.sourceCode .ot { color: #0550ae; }
pre.sourceCode .er { color: #cf222e; background: #ffebe9; }

pre.text { background: #1b1b1b; color: #d6d6d6; border: 1px solid #3a3a3a;
           border-left: 4px solid #4ec9b0; }
pre.text code { background: none; border: none; padding: 0; color: inherit;
                font-family: inherit; font-size: 8.0pt; }

.figure { text-align: center; margin: 10px 0 2px; page-break-inside: avoid; }
.figure img { max-width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; }
.caption { text-align: center; font-size: 8.5pt; color: #57606a; font-style: italic; margin: 2px 0 12px; }

table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9.2pt; page-break-inside: avoid; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9d1d9; padding: 4px 6px; text-align: left; vertical-align: top; }
th { background: #eaf0f5; }
blockquote { border-left: 4px solid #b6c2cc; margin: 8px 0; padding: 2px 10px;
             color: #57606a; background: #fafbfc; }
hr { border: none; border-top: 1px solid #d0d7de; margin: 14px 0; }
</style>'

{
  echo '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Relatorio Q2 - Lucas Ferreira</title>'
  echo "$CSS"
  echo '</head><body>'
  wsl.exe -e bash -lc "pandoc -f gfm -t html -- '$WSLBASE/docs/relatorio_q2.md'" | tr -d '\r'
  echo '</body></html>'
} > "$BUILD/relatorio_q2.html"

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --disable-extensions \
  --allow-file-access-from-files --virtual-time-budget=10000 \
  --print-to-pdf="$(cygpath -w "$BASE/docs/relatorio_q2.pdf")" \
  "file:///$(cygpath -m "$BUILD/relatorio_q2.html")" >/dev/null 2>&1

ls -l "$BASE/docs/relatorio_q2.pdf"
