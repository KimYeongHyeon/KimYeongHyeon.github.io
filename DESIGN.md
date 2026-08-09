# Terminal Academic Design System

A research-lab monograph: a printed plate on warm paper, ruled with a faint engineering
grid, set in JetBrains Mono and IBM Plex Sans with one teal accent. Sections are boxed
modules numbered `§ 01`, skills are bracketed tags, entry rows are joined to their dates by
dotted leaders. Everything that is part of the CV uses it. The blog stays on stock PaperMod.

The class prefix is still `resumate-` — it names the *architecture* (plate, masthead, entry,
doc), not the old skin, and every template and the search index key off it.

## 1. Page inventory

| Page | Template | Design |
|------|----------|--------|
| `/` (home) | `layouts/index.html` → `layouts/partials/resumate/cv.html` | Full CV plate: document strip, masthead, main column (research focus, career, awards, talks, publications, open source), sidebar (education, skills, languages) |
| `/chronology/` | `layouts/_default/chronology.html` | Wide plate with a year-grid timeline built from `data/chronology.yaml` |
| `/publications/`, `/projects/`, `/about/` | `layouts/_default/resumate-doc.html` (`layout: "resumate-doc"`) | Plate with a compact masthead plus rendered markdown (`.resumate-doc`) |
| `/search/` | `layouts/_default/search.html` | Plate with the compact masthead; PaperMod's `#searchbox` widget re-skinned onto it (`.resumate-search`) |
| `404` | `layouts/404.html` | Plate with the compact masthead and a short recovery list |
| `/posts/**` | PaperMod defaults | Deliberately **not** Terminal Academic — long-form reading keeps PaperMod's theme, dark mode, and ToC |

`content/publications.md` is rewritten wholesale every Monday by
`scripts/update_publications.py` (see `.github/workflows/update-publications.yml`), front
matter included — the `layout: "resumate-doc"` line in that script is the authoritative one
and must change with this table.

The CV lives at the site root; `/cv/` is an alias that redirects home (`content/_index.md`).

Navigation is split in two. The PaperMod header stays on every page and carries the site
menu (About, Publications, Projects, Search); the CV and Chronology are reached through the
`.resumate-viewnav` bracket row inside the masthead, so they are deliberately absent from
`[[menu.main]]` in `hugo.toml`. The mockup drew all five links inside the plate; the site
does not, because that would duplicate the header menu. The bracket row is one partial —
`layouts/partials/resumate/viewnav.html` — which derives `aria-current` from the page's own
`RelPermalink`; it used to be copy-pasted into each template and the current-page state had
already drifted out of sync.

**Where the Terminal Academic chrome stops.** `body:has(.resumate-page)` restyles the shared
header and footer (mono uppercase menu, no theme toggle, warm paper + grid), so any page
*without* the plate visibly changes product. That boundary must therefore fall somewhere a
reader would not cross by accident: every menu destination and the 404 wear the plate, and
only `/posts/**` — unlisted in the menu, and the one genuinely different surface — stays
stock PaperMod with its own dark mode. `/search/` originally sat on the stock side, which
meant clicking one of the four menu items grew the wordmark 8px, changed the menu's family
and case, and made the paper vanish; it is now skinned.

Content ownership, so no fact is listed twice:

- the **home CV** owns career, awards, talks, education, skills, languages, and the selected-publication shortlist;
- **`/publications/`** owns the complete, generated publication record;
- **`/projects/`** owns per-project deep dives (duration, role, description, achievements, technologies);
- **`/about/`** owns the biography narrative, research interests, and contact details.

Because the CV is markup in a template rather than page content, it is invisible to
PaperMod's `site.RegularPages` search index. `layouts/index.json` overrides the theme's
version and prepends the plainified CV so `/search/` still finds it.

## 2. Class conventions

Every class is prefixed `resumate-` (or `chronology-`) and defined in
`assets/css/extended/custom.css`.

- `resumate-page` — outermost `<article>`; switches the page chrome via
  `body:has(.resumate-page)` (paper background + engineering grid, full-bleed `main`,
  monospaced header/footer). The plate is light in both colour schemes, so that rule also
  pins PaperMod's palette variables to their light values; the `.list` and `.dark` selector
  variants exist purely to outrank the theme's `.dark.list` background.
- `resumate-sheet` — the plate: 1020px, `--plate` fill, 1px ink border, one hard offset shadow.
- `resumate-docstrip` — the uppercase mono band across the top of every plate
  (`Name — Document` / `Rev. YYYY-MM · Seoul, KR`; the revision is the build month).
- `resumate-masthead` — name (`resumate-name`), role line (`resumate-role`), contact
  definition list (`resumate-contacts` `dt`/`dd`), view switcher (`resumate-viewnav`).
  `resumate-masthead-doc` is the compact variant for markdown pages.
- `resumate-body` / `resumate-main` / `resumate-hairline` / `resumate-side` — the CV grid,
  `1fr 1px 300px`, collapsing to one column under 720px. **Main comes before the sidebar in
  the DOM**: the `§` counter runs in document order, and visual order must match reading
  order.
- Module primitives: `resumate-sec` / `resumate-sblock` (the box), its `h2`/`h3` (the head
  band that generates `§ NN`), and `resumate-modbody` (the padded interior).
- Entry primitives: `resumate-entry` (`-head`, `-title`, `-date`, `-sub`),
  `resumate-bullets`, `resumate-lede`, and `resumate-pubs` (`resumate-ptitle`, `-pauthors`,
  `-pvenue`).
- Sidebar primitives: `resumate-edu` (`resumate-d`, `-s`, `-y`), `resumate-skillgroup`
  (`resumate-gl`, `resumate-chips`, `resumate-chip`), `resumate-langs` (`resumate-lang`,
  `resumate-ln`, `resumate-lv`).
- `resumate-doc` — the only class that styles *rendered markdown*. `h2` becomes a boxed
  module head, the paragraph under it becomes a lede, `h3` matches an entry title, and
  `table`, `code`/`pre`, `img`, and `blockquote` get matching ruled treatments so generated
  markdown cannot fall back to theme defaults. Scoped strictly to `.resumate-doc`; it never
  touches `.post-content`.
- `chronology-*` — timeline-only additions layered on top of the plate.

Hand-authored CV markup lives in templates (`layouts/partials/resumate/cv.html`, and
`layouts/_default/chronology.html` + `data/chronology.yaml`); markdown pages get their
structure from `.resumate-doc` instead. Do not mix the two on one page.

Decoration is *drawn, never typed*. The `[…]` around nav items and skill tags, the `§ NN`
numbers, the `##` before a year, the `▸` bullets, the `[n]` reference indices and the dotted
leaders are all CSS pseudo-elements. Markup carries facts; the stylesheet carries the
notation. Never hardcode a section number.

## 3. Tokens

Declared once, on the `body:has(.resumate-page)` rule in
`assets/css/extended/custom.css` — the header and footer are part of the design, so the
tokens have to sit above `.resumate-page`, not inside it. Use the token, never a raw value.

| Token | Value | Usage |
|-------|-------|-------|
| `--paper-bg` | `#fbfaf7` | Page background, under the engineering grid (`rgb(28 30 33 / .045)`, 24px pitch) |
| `--plate` | `#fdfcfa` | Plate surface |
| `--ink` / `--ink-soft` / `--ink-muted` | `#1c1e21` / `#33363a` / `#5f6368` | Headings / body / metadata |
| `--accent` | `#0f766e` | `§` numbers, role line, links, bullets, tags, reference indices, current pill |
| `--accent-soft` | `rgb(15 118 110 / .2)` | Resting link underline, card hover shadow |
| `--rule` | `#e2e0da` | Every hairline: module borders, dashed entry separators, grid lines |
| `--band` | `#f3f1ea` | Module head fill, document strip, table head |
| `--leader` | `#c9c6bd` | Dotted leaders and the `##` year mark |
| `--plate-shadow` | `3px 3px 0 rgb(28 30 33 / .07)` | The only shadow in the system — hard, not blurred |
| `--radius-sm` | `2px` | Nav pills, cards |
| `--plate-w` | `1020px` | Plate measure; the site header/footer align to it |
| `--font-mono` (JetBrains Mono 400/500/700) | — | Name, labels, dates, metadata, tags, chrome |
| `--font-sans` (IBM Plex Sans 400/500/600) | — | Prose, entry titles, publication titles |
| `--cv-name` … `--cv-lede` | `40 / 13 / 10.5 / 11 / 10.5 / 15.5 / 11.5 / 13.5 / 11.5 / 14 px` | Fixed type scale — sizes never scale with the viewport |
| `--sp-1` … `--sp-9` | `4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 56 px` | All spacing |

Hierarchy comes from rules, weight, letter-spacing, and the mono/sans split — not from
decorative colour or extra shadows. Teal is a marker, not a fill: it never covers an area
larger than the current-page pill.

The two web fonts load from `layouts/partials/extend_head.html` (Google Fonts `<link>`,
Resumate pages only). Do not move them back to CSS `@import`: PaperMod concatenates
extended CSS after the theme core, and CSS silently discards `@import` rules that follow
other rules — visitors would get fallback fonts.

## 4. Print & responsive

`@media print` flattens the plate to A4: white background, **no engineering grid**, no
shadow, no band fills, no link colour or underline, no view-switcher pills, and a single
`--accent: #1c1e21` override that turns every accent decoration to ink. The site header and
footer are dropped — the CV is meant to be printed straight from the browser.

Pagination is deliberate. The CV grid collapses to **one column** for print (A4 is narrower
than the two-column measure) and the flex columns become blocks, because flex containers
fragment badly across pages. `break-inside: avoid` is set on the small units only — entries,
publication items, education blocks, skill groups, and `.resumate-doc` lists/tables/code/
figures — never on a whole module: a tall module such as Career would then jump to the next
page and strand a half-empty one behind it. Module heads carry `break-after: avoid` so a
head never ends a page alone. The home CV prints as 5 full A4 pages.

The CV body has **three** width steps, not one. A fixed 300px sidebar is right at 1180px and
wrong at 800px, where it out-measures the column it is supposed to support: with a single
720px collapse point, the main column fell to 302px at iPad-portrait width while EDUCATION
and SKILLS sat in 300px of slack, and entry titles such as "Chungnam University Medical
Engineering Laboratory" shredded into five lines. So:

| Width | `.resumate-body` |
|-------|------------------|
| > 1040px | `minmax(0, 1fr) 1px 300px` — the mockup layout |
| 861–1040px | `minmax(0, 1fr) 1px minmax(200px, 250px)` — the sidebar gives width back first |
| ≤ 860px | one column; `.resumate-hairline` hidden |

Under 720px a second step handles the rest of the narrow layout: the contact list stacks
(both `dt` and `dd` must be forced to `grid-column: 1`, or `dd`'s explicit column 2 conjures
an implicit second track), entry heads stack and drop their leader, and gutters fall to 20px.
Under 820px the chronology grid becomes a stacked card list.

**Stacked reading order is narrative-first, and that is a deliberate trade-off.** Collapsed
to one column the CV reads Research Focus → Career → Awards → Talks → Publications → Open
Source → Education → Skills → Languages: the sidebar's three modules land at the end, roughly
85% down the page. The alternative — hoisting them with `order` — is rejected twice over. It
would put Education ahead of the narrative a CV reader on a phone came for, and the `§ NN`
counter follows **document order** and ignores `order`, so the hoisted sidebar would print
§07/§08/§09 above §01. Numbering that matches the desktop layout wins; if that trade is ever
re-decided, the fix is markup order, not a CSS `order` property.

## 5. Invariants (R1–R10)

These are shipped bug fixes. A redesign may restyle them; it may not remove them.

| # | Contract | Where |
|---|----------|-------|
| R1 | Web fonts are delivered by a `<link>` in `extend_head.html`, never a mid-sheet `@import`, and only on Resumate pages | `layouts/partials/extend_head.html` |
| R2 | At ≤820px every chronology card is full-width; the reset names `.chronology-card.chronology-point` / `.chronology-end` explicitly, because those compound selectors outrank a bare `.chronology-card` and would otherwise leave slivers. Tap/`:focus` expansion survives | `custom.css` §12 |
| R3 | Links in the CV body and in doc pages are accent-coloured **and** persistently underlined (colour alone fails WCAG 1.4.1); both are stripped in print | `.resumate-main a`, `.resumate-doc a` |
| R4 | Year labels use the `h3.pub-year` hook emitted by `scripts/update_publications.py` (`### 2026 {.pub-year}`) and stay visually distinct from entry titles. Reference numbering is scoped by that same hook plus "the paragraph opens with its bold title", which is the generator's output shape — prose pages and the trailing "Last updated" note are never numbered. Do not change the generator's front-matter contract, its asserts, or `NORMALIZE_NAMES` | `custom.css` §9 |
| R5 | `/cv/` is an alias to `/`; `/posts/` stays reachable but unlisted; the menu is exactly About, Publications, Projects, Search | `content/_index.md`, `hugo.toml` |
| R6 | `layouts/index.json` prepends the plainified CV so home-page text (e.g. "AAPM") is searchable; the Fuse tuning in `hugo.toml` stays | `layouts/index.json` |
| R7 | Resumate pages pin the light palette in dark mode; the body rule must keep outranking PaperMod's `.dark.list`, and the pinned values are the Terminal Academic palette | `custom.css` §2 |
| R8 | A4 print of the home CV is clean: header/footer/toggle hidden, grid and decoration stripped, `break-inside` intact. The print reset repeats the `.list`/`.dark` selector variants — a bare `body:has()` loses to the screen rule and prints the grid | `custom.css` §10 |
| R9 | `theme_color` matches the paper background (`#fbfaf7`); the inert theme toggle stays hidden on Resumate pages | `hugo.toml`, `custom.css` §2 |
| R10 | `og:description` falls back through `.Description → .Summary → site description` | `layouts/partials/templates/opengraph.html` |
