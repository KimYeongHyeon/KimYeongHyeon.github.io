# Resumate Design System

A printed-CV aesthetic — a white sheet on a grey desk, blue rule across the top — used for
everything that is part of the CV. The blog stays on stock PaperMod.

## 1. Page inventory

| Page | Template | Design |
|------|----------|--------|
| `/` (home) | `layouts/index.html` → `layouts/partials/resumate/cv.html` | Full CV sheet: masthead, sidebar (education, skills, languages), main column (research focus, career, awards, talks, publications, open source) |
| `/chronology/` | `layouts/_default/chronology.html` | Wide Resumate sheet with a year-grid timeline built from `data/chronology.yaml` |
| `/publications/`, `/projects/`, `/about/` | `layouts/_default/resumate-doc.html` (`layout: "resumate-doc"`) | Resumate sheet with a compact masthead plus rendered markdown (`.resumate-doc`) |
| `/posts/**`, `/search/` | PaperMod defaults | Deliberately **not** Resumate — long-form reading and search keep PaperMod's theme, dark mode, and ToC |

`content/publications.md` is rewritten wholesale every Monday by
`scripts/update_publications.py` (see `.github/workflows/update-publications.yml`), front
matter included — the `layout: "resumate-doc"` line in that script is the authoritative one
and must change with this table.

The CV lives at the site root; `/cv/` is an alias that redirects home (`content/_index.md`).

Navigation is split in two. The PaperMod header stays on every page and carries the site
menu (About, Blog, Publications, Projects, Search); the CV and Chronology are reached
through the `.resumate-viewnav` pill row inside the masthead, so they are deliberately
absent from `[[menu.main]]` in `hugo.toml`.

Because the CV is markup in a template rather than page content, it is invisible to
PaperMod's `site.RegularPages` search index. `layouts/index.json` overrides the theme's
version and prepends the plainified CV so `/search/` still finds it.

## 2. Class conventions

Every Resumate class is prefixed `resumate-` and defined in `assets/css/extended/custom.css`.

- `resumate-page` — outermost `<article>`; declares the design tokens and switches the page
  chrome via `body:has(.resumate-page)` (grey desk background, full-bleed `main`). The sheet
  is light in both colour schemes, so that rule also pins PaperMod's palette variables to
  their light values; the `.list` and `.dark` selector variants exist purely to outrank the
  theme's `.dark.list` background.
- `resumate-sheet` — the white paper surface (860px, blue top rule, one drop shadow).
- `resumate-masthead` — name (`resumate-name`), role line (`resumate-role`), contact row
  (`resumate-contacts`, `resumate-k`), view switcher (`resumate-viewnav`).
- `resumate-body` / `resumate-side` / `resumate-main` — the two-column CV grid; collapses
  to one column under 720px.
- Section and entry primitives: `resumate-sec`, `resumate-block`, `resumate-entry`
  (`-head`, `-title`, `-date`, `-sub`), `resumate-bullets`, `resumate-lede`, and
  `resumate-pubs` (`resumate-ptitle`, `-pauthors`, `-pvenue`).
- Sidebar primitives: `resumate-sblock`, `resumate-edu` (`resumate-d`, `-s`, `-y`),
  `resumate-skillgroup` (`resumate-gl`, `resumate-chips`, `resumate-chip`), and
  `resumate-langs` (`resumate-lang`, `resumate-ln`, `resumate-lv`).
- `resumate-doc` — the only class that styles *rendered markdown*. Its `h2`, `h3`, `p`, and
  `li` rules mirror `.resumate-sec h2`, `.resumate-entry-title`, and `.resumate-bullets li`
  so a markdown page reads like a hand-built CV section; `table`, `code`/`pre`, `img`, and
  `blockquote` get matching ruled-sheet treatments so generated markdown cannot fall back to
  theme defaults. `h3.pub-year` (emitted as `### 2026 {.pub-year}` by
  `scripts/update_publications.py`) restyles a year heading as a group label so it reads as
  a divider rather than another entry title. Scoped strictly to `.resumate-doc`;
  it never touches `.post-content`.
- `chronology-*` — timeline-only additions layered on top of the Resumate sheet.

Hand-authored CV markup lives in templates (`layouts/partials/resumate/cv.html`, and
`layouts/_default/chronology.html` + `data/chronology.yaml`); markdown pages get their
structure from `.resumate-doc` instead. Do not mix the two on one page.

## 3. Tokens

Colors, fonts, and type sizes are CSS custom properties declared once on `.resumate-page`
in `assets/css/extended/custom.css`. Use the token, never a raw value.

| Token | Value | Usage |
|-------|-------|-------|
| `--ink-900` / `--ink-700` / `--ink-500` | `#000` / `#454545` / `#666` | Headings / body / metadata |
| `--paper` | `#ffffff` | Sheet surface |
| `--accent-blue` | `#005ba2` | Top rule, role line, links, list markers, sub-headings |
| `--elev-sheet` | `0 8px 32px rgba(0,0,0,.12)` | The only shadow in the system |
| `--radius-sm` | `4px` | Chips and nav pills |
| `--font-serif` (Lora) | — | Name only |
| `--font-grotesk` (Space Grotesk) | — | Section headings, dates, chips, metadata |
| `--font-sans` (Inter) | — | Everything else |
| `--font-mono` | system mono stack | Code inside `.resumate-doc` only |
| `--cv-name` … `--cv-meta` | `38 / 15 / 12 / 11 / 14.5 / 12.5 / 13.5 / 11.5 px` | Fixed type scale — sizes never scale with the viewport |

Hierarchy comes from rules, weight, and letter-spacing, not from decorative color or extra
shadows. Spacing is authored in px against the existing rhythm: 56px sheet gutters, 26px
between blocks, 18px between entries, 8px inside an entry.

The three web fonts load from `layouts/partials/extend_head.html` (Google Fonts `<link>`,
Resumate pages only). Do not move them back to CSS `@import`: PaperMod concatenates
extended CSS after the theme core, and CSS silently discards `@import` rules that follow
other rules — visitors would get fallback fonts.

Because the palette is pinned light, PaperMod's theme toggle is hidden on Resumate pages
(`body:has(.resumate-page) #theme-toggle`); it stays functional on the blog side.

## 4. Print & responsive

`@media print` flattens the sheet to A4 (white background, no shadow, no link color or
underline, no view-switcher pills), drops the site header and footer, and sets
`break-inside: avoid` on entries, publications, blocks, and `.resumate-doc` lists, tables,
code, and figures — the CV is meant to be printed straight from the browser. Under 720px
the CV grid collapses to one column and gutters drop to 24px; under 820px the chronology
grid becomes a stacked card list (the stacked reset must name
`.chronology-card.chronology-point` / `.chronology-end` explicitly — a bare
`.chronology-card` reset loses the specificity fight and cards collapse into slivers).
