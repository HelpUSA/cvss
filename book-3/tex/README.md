# Book 3 — fontes LaTeX administrativas

Espelho editorial das dez notas de `../docs/`, não manuscrito do livro. A fonte administrativa de verdade é Markdown; atualizar as seções TeX quando as notas mudarem. Não reutilizar conteúdo administrativo assistido por IA no manuscrito.

## Overleaf
1. Copiar o conteúdo desta pasta (main.tex e sections/) para um novo projeto ou ZIP.
2. Selecionar main.tex como documento principal e pdfLaTeX como compilador.
3. Recompilar; baixar o PDF pelo Overleaf. Sem shell-escape, bibliografia externa ou plugins necessários.

## Local
A partir desta pasta: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` (ou duas execuções de pdflatex para sumário e referências). O PDF administrativo será main.pdf. Não confundir com o futuro livro. Não foi executada compilação remota nesta mudança.

## Organização
Cada arquivo em sections/ corresponde a uma nota Markdown. Links internos viram referências de seção; tabelas viram listas de campos para evitar transbordamento. O manuscrito futuro deve permanecer separado e só ser criado sob a política de autoria aprovada.
