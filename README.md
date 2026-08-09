# kimyeonghyeon.github.io

Personal academic site of Kim YeongHyeon (Ph.D student @ BiLab, SNU), built with
Hugo + PaperMod and a custom **Terminal Academic** design system.

Live: <https://kimyeonghyeon.github.io/>

## Pages

| Path | What | Source |
|------|------|--------|
| `/` | The CV itself (home page) | `layouts/index.html` + `layouts/partials/resumate/cv.html` |
| `/chronology/` | Career/research timeline | `layouts/_default/chronology.html` + `data/chronology.yaml` |
| `/publications/` | Full publication list | **generated** — do not edit by hand, see below |
| `/projects/` | Project deep dives | `content/projects.md` |
| `/about/` | Biography + interests | `content/about.md` |
| `/search/` | Client-side search (CV text included) | `content/search.md` + `layouts/index.json` |
| `/posts/` | Blog (unlisted from nav on purpose) | `content/posts/` |

`/cv/` is an alias that redirects to `/`. The old `KimYeongHyeon/blog` repo is
archived and only redirects here.

## Design system

`DESIGN.md` is the source of truth: tokens, components (`§ NN` modules,
bracketed tags, dotted leaders), page inventory, and the R1–R10 invariants
(webfont delivery, mobile widths, link affordance, print, dark-mode pinning,
search indexing…). Read it before touching `assets/css/extended/custom.css`
or the resumate layouts. Blog pages (`/posts/**`) deliberately stay stock
PaperMod.

## Publications pipeline

`content/publications.md` is regenerated monthly (1st of the month, 09:00 KST) by
`.github/workflows/update-publications.yml` running
`scripts/update_publications.py`, which fetches from the **OpenAlex API**
using the explicit DOI list inside the script (author-name lookup is
unreliable there).

- **Add a paper**: add one DOI line to `DOIS` in `scripts/update_publications.py`.
- **Run manually**: `python3 scripts/update_publications.py` (stdlib only,
  no dependencies), or trigger the workflow from the Actions tab.

## Development

```bash
git submodule update --init themes/PaperMod
hugo server
```

Build: `hugo --gc --minify` (CI uses Hugo 0.163.3 extended).

## Deployment

Push to `main` → `.github/workflows/deploy.yml` builds and deploys to
GitHub Pages.
