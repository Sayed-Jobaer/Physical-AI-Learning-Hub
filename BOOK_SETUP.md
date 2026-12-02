# Textbook publishing setup

The numbered learning folders are the canonical source content. `scripts/prepare_book.py` stages Markdown into `book_src/` for the website build. Do not edit generated files under `book_src/`.

## Local preview

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts/prepare_book.py
mkdocs serve
```

Open the local URL printed by MkDocs, normally http://127.0.0.1:8000.

## Production build

```bash
python scripts/prepare_book.py
mkdocs build --strict                 # validate links/nav (PDF disabled)
ENABLE_PDF_EXPORT=1 mkdocs build      # build site + PDF
```

The website is written to `site/`. The `mkdocs-to-pdf` plugin only runs when `ENABLE_PDF_EXPORT=1` is set, and generates `site/assets/downloads/Physical-AI-Learning-Hub.pdf`.

Do not run the PDF build with `--strict`: WeasyPrint reports hundreds of warnings about Material theme CSS it does not support (`mask-*`, `@media screen and …`, `position: sticky`), and in strict mode `mkdocs-to-pdf` turns every one of them into a build failure even though the PDF is generated correctly.

On Windows PowerShell use `$env:ENABLE_PDF_EXPORT=1; mkdocs build`. WeasyPrint also needs Pango installed (see the WeasyPrint docs for Windows/macOS).

## Enable GitHub Pages

1. Commit and push the integration files to `main`.
2. Open repository **Settings → Pages**.
3. Under **Build and deployment**, select **GitHub Actions** as the source.
4. Open **Actions** and inspect the `Build and deploy textbook` workflow.
5. After a successful deployment, visit https://sayed-jobaer.github.io/Physical-AI-Learning-Hub/.

## Updating chapters

Edit Markdown files in the numbered source folders. Run `python scripts/prepare_book.py` and preview with `mkdocs serve`. The staging folder is recreated automatically.

## PDF review

The PDF is generated from the same Markdown content and navigation as the website. After the first build, inspect page breaks, equations, code blocks, and links before treating it as a formal publication.

## Maintenance note

The MkDocs Material maintainers have announced end of life on May 5, 2027 and identify Zensical as its successor. This package uses MkDocs Material for the requested initial release; plan a compatibility review and migration before that date if the project remains active.
