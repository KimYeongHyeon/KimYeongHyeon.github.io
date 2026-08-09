# Publication Auto-Update

`update_publications.py` regenerates `content/publications.md` from the
**OpenAlex API**. It replaced the Google Scholar / `scholarly` version in
2026-08: Scholar blocks GitHub Actions IPs (three consecutive weekly
failures), and OpenAlex author-name search merges/splits this author across
3+ IDs — so the paper list is an explicit `DOIS` list in the script, the
single source of truth.

## Add a new paper

Add one DOI line to `DOIS` in `update_publications.py`. That's it — venue,
authors, year, and citation counts come from OpenAlex on the next run.

## Run locally

```bash
python3 scripts/update_publications.py   # stdlib only, no dependencies
```

Fails loudly (non-zero exit) on fetch errors or missing venues, and asserts
the generated file keeps `layout: "resumate-doc"` and one entry per DOI —
so a broken run never commits.

## Automation

`.github/workflows/update-publications.yml` runs it on the 1st of every
month at 00:00 UTC (09:00 KST) and commits only when the output changed. Manual trigger:
Actions tab → "Update Publications from OpenAlex" → Run workflow.

## Conventions the script maintains

- `layout: "resumate-doc"` front matter (the site's unified page design)
- `### YYYY {.pub-year}` year headings (styled by `custom.css`)
- Author names bolded via `BOLD_NAME`; co-author spelling normalized via
  `NORMALIZE_NAMES` (e.g. "Phill Kyu Rhee" → "Phillkyu Rhee")
