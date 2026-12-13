# CLAUDE.md

This file gives Claude Code (claude.ai/code) guidance for working in this repository.

## What this project is

A small data pipeline. It turns book-catalogue CSV exports into one Markdown note per book, for use as an Obsidian-style vault. The notes are then analysed with the **graphify** knowledge-graph tool, which writes its results to `graphify-out/`.

There is no application code beyond one Python script. Most of the repository is input data and generated output.

## Layout

| Path | Role |
|---|---|
| `.vscode/input/bookdata_lbms.csv` | Source CSV #1. Columns: `Book ID,Book Name,Author,Category` (68 rows). |
| `.vscode/input/Books_data - Sheet1.csv` | Source CSV #2. Columns: `bid,title,author,category,status` (61 rows; `status` is `issued`/`available`). |
| `scripts/convert_books_to_md.py` | The only real code. Converts both CSVs to Markdown notes. |
| `deliverables/bookdata/` | **Generated** from CSV #1. |
| `deliverables/Books_data/` | **Generated** from CSV #2. Many titles overlap with `bookdata/`; the two folders are kept separate on purpose. |
| `graphify-out/` | **Generated** by graphify: `graph.json`, `graph.html` (interactive view), `GRAPH_REPORT.md`, `manifest.json`, `cache/`. |
| `venv/` | Python 3.14 virtualenv. Only pip is installed; the script uses just the standard library. |
| `package.json`, `node_modules/`, `graphify-1.0.0.tgz` | See the npm warning below. |

## Commands

Run everything from the repository root, because the script uses paths relative to the current directory:

```bash
# Regenerate all Markdown notes (overwrites existing files in deliverables/)
python scripts/convert_books_to_md.py
```

There are no tests, no linter and no build step. `npm test` is the default placeholder and always fails.

## How the converter works

`make_markdown_files(csv_path, out_dir)` reads each row with `csv.DictReader`. It accepts several header spellings: `Book Name`/`title`/`Title`, `Author`/`author`, `Category`/`category` and `status`. It skips rows that have no title. Each row becomes one note:

```markdown
# <title>

- Author: <author>
- Category: <category>
- Status: <status>      # only when the CSV has a status column

## Notes
```

`safe_filename()` builds the file name:
1. It replaces the characters `<>:"/\|?*` with `-`.
2. It replaces spaces with `_` and removes commas.
3. It collapses repeated `_`.

For example, `CHURCHILL : A Life` becomes `CHURCHILL_-_A_Life.md`.

**Regenerating overwrites the whole note, including anything typed under `## Notes`.** If notes have been hand-edited, do not rerun the script blindly. Change it to skip existing files or merge into them instead.

## Gotchas

- **The npm `graphify` dependency is the wrong package.** The npm package `graphify@1.0.0` is an unrelated "Random Graph Generator" (a jQuery-era library). Nothing in this project uses it. The tool that produced `graphify-out/` is the separate graphify knowledge-graph CLI, which is not installed in `venv/` either. Do not try to drive the graph build through `node_modules`.
- **Mojibake in the source data.** `bookdata_lbms.csv` contains `Les MisÃ©rables` (UTF-8 encoded twice), so `deliverables/bookdata/Les_MisÃ©rables.md` has a broken name. `Books_data/Les_Misérables.md` is correct. Fix the CSV, not the script. Other typos in the data, such as "Phionex", "Askaban" and "MArtin Glibert", come from the source CSVs and are reproduced as-is.
- **`graphify-out/needs_update` is set and the output is stale.** Rebuild the graph after the notes change. The current report adds little: 129 tiny communities and no cross-file edges, because the notes contain no `[[wikilinks]]`. Linking notes by author or category is what would make the graph meaningful.
- **The git repository root is the user's home directory (`C:\Users\fatih`), not this folder.** This folder has no `.git` of its own, and the home repo has no commits. Do not run broad `git add`/`git status`-driven operations from here without confirming with the user. A project-local `git init` plus a `.gitignore` covering `venv/`, `node_modules/` and `graphify-out/cache/` is probably what's wanted.
- `.github/` exists but is empty.
