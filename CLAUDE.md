# Claude Code Instructions

Project guidance for Claude Code (CLI, IDE, and the GitHub Action). The same conventions apply to GitHub Copilot --- see [`.github/copilot-instructions.md`](.github/copilot-instructions.md), which is the source of truth for style.

## Project context

`dsc` holds the CSCI 201 lecture notes on the chapters on relations, graphs, trees, and state machines and finite automata, as a [Quarto](https://quarto.org/) website: *Discrete Structures for Computing*.
These chapters moved here with their git history from [`Morrison-Lab/mcs`](https://github.com/Morrison-Lab/mcs) on 2026-12-08;
mcs keeps the core math (logic, proofs, sets, induction, recursion, recurrences) and the general definitions that these pages cite.
The site was created from the [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) template.
Assessments, solutions and labs belong in the private `Morrison-Lab/mcsg` repository, never here.
The syllabus, calendar and Canvas sync belong in [`Morrison-Lab/csci201`](https://github.com/Morrison-Lab/csci201).

Authoritative style guides:

- [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/) (source: <https://github.com/UCD-SERG/lab-manual>)
- [*Principles of Scientific Writing*](https://morrison-lab.github.io/psw/) (source: <https://github.com/Morrison-Lab/psw>), for prose

## Repository layout

- `index.qmd`, `chapters/`, `appendix-*.qmd` --- Quarto source pages
- `references.qmd` --- standalone reference page; excluded from the default website
  render (`!references.qmd` in `_quarto-website.yml`), so it isn't part of the
  normal site build
- `_quarto.yml`, `_quarto-website.yml` --- Quarto project + website config
- `_extensions/` --- vendored Quarto extensions (including `code-language-labels`, which labels each code block with its language in every output format;
  vendored from [`d-morrison/code-language-labels`](https://github.com/d-morrison/code-language-labels))
- `latex-macros/` --- git submodule for shortcode/macro definitions (see `.gitmodules`)
- The pages link to content on other lab sites with `@mcs:`, `@mds:`, and `@lads:` references, which `cross-site-xrefs.lua` resolves from that site's published `anchor-index.json`, so no other lab site is a submodule;
  `cross-page-refs: fallbacks:` in `_quarto.yml` is empty
  (mds was a submodule until [dsc#64](https://github.com/Morrison-Lab/dsc/issues/64))
- `chapters/<page>.qmd` --- one page per topic, a spine of headings, slide breaks and includes.
  The pages form four chapters (called modules until [dsc#151](https://github.com/Morrison-Lab/dsc/issues/151)), each with its own sidebar section and navbar menu:
  Relations; Graphs; Trees; and State Machines and Finite Automata.
  [They follow the order the CSCI 201 calendar teaches them in (dsc#73)](https://github.com/Morrison-Lab/dsc/issues/73);
  the Planar Graphs page comes right after the Trees chapter as a page of its own, because its proofs use the edge count of a tree;
  each chapter's first page keeps the address of the mcs chapter page it was split from (`relations`, `graphs`, `trees`, `automata`),
  and `anchor-landing.html` sends an old link to an id that moved to a later page on to that page.
  A chapter's units live in `chapters/_subfiles/<folder>/`, one div per file named `_<stem>_<type>.qmd`;
  the folder names, page addresses, and heading ids stay as they were.
  Call these groups chapters in reader-facing text, never modules.
  A page's racket chunks replay only that page's earlier chunks, so each page defines what its Racket code uses
- `_extensions/Morrison-Lab/qwx/` --- the lab's shared filters, from [`Morrison-Lab/qwx`](https://github.com/Morrison-Lab/qwx) (do not edit them here;
  fix them in qwx, and the weekly file sync (`.github/workflows/sync-site-scaffolding.yml`) brings the change here;
  the same file serves mcs, ifp, and dsc, so change it in qwx, not in all three).
  `watch-callouts.lua` folds and anchors each Watch (`.videos`) and Read (`.reading`) callout.
  The site lists it by path, before custom-callout.
  It was a copy of lds's filter in `filters/` until [qwx#12](https://github.com/Morrison-Lab/qwx/issues/12).
  `cross-page-refs.lua` turns `@def-foo` or `[text](#def-foo)` for an id on another page into a link to that page;
  an id no page here defines goes to the published page of the first submodule site under `cross-page-refs: fallbacks:` in `_quarto.yml` that defines it.
  Since 0.11.2 the extension also runs `math-xrefs.lua` (numbered, linked citations inside formulas), `collapse-all.lua` (a button that folds or opens every box), and `zoom-equations.lua` (a larger view of a selected display equation).
  Version 0.12.0 adds `handout-numbers.lua` (PDF theorem numbers match the web page), and 0.14.0 adds `slide-room.lua` (room below a scrolling slide).
  [The old `.equation-anchor` rules block the larger view](https://github.com/Morrison-Lab/qwx/issues/33), so `styles.css` must not bring them back.
- `div-edit-links.lua`, `div-edit-links.html` --- vendored from qwt by `.github/workflows/sync-site-scaffolding.yml` (do not edit them here).
  HTML only: the filter, listed at `pre-ast`, gives each div living in its own subfile (`_*.qmd`) a pencil link that opens that subfile in GitHub's editor
  ([qwt#254](https://github.com/Morrison-Lab/qwt/issues/254)).
  It maps each id to the subfile whose first div fence holds it, so it relies on one div per subfile,
  and the script builds each URL from the page's "Edit this page" link.
  An id two subfiles define, or a subfile in a submodule, gets no link, and `div-edit-links: false` turns a page's links off
- `topic-neighborhoods.lua` --- filter, vendored from qwt by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here),
  that puts two diagrams on each page that the CSCI 201 topic map names:
  one at the top, of the earlier topics that the page's topics build on,
  and one at the end, of the later topics that build on them;
  it fetches the diagrams from csci201's `topic-neighborhoods.json` (the `topic-neighborhoods: url:` in `_quarto.yml`), which csci201's `tools/course_connections.py` writes from its `data/course-connections.yml`.
  To change a page's diagram, change that YAML in csci201
- `_extensions/Morrison-Lab/course-notes/` --- HTML only: adds a "WWU courses" note to the end of each page that the CSCI 201 topic map names,
  listing the courses whose topics link to the page's topics, each linked to its catalog entry
  (from [`Morrison-Lab/course-notes`](https://github.com/Morrison-Lab/course-notes), which mcs vendors too;
  update it with `quarto add Morrison-Lab/course-notes`, not by hand).
  It reads csci201's `data/course-connections.yml` at render time (cached for an hour in `.quarto/course-notes/`)
  and matches a page by the topics' `url` against `course-notes: site-url:` in `_quarto.yml`;
  to change a page's note, change that YAML in csci201
- `tools/racket-engine.R`, `tools/racket-pieces.R`, `tools/racket-eval.rkt`, `chapters/_subfiles/_racket-setup.qmd` --- [the knitr engine that runs `{racket}` chunks](https://github.com/Morrison-Lab/mcs/issues/131);
  a chapter with racket chunks includes `_racket-setup.qmd` once, after the macros include.
  [Vendored from `Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt/issues/257) by `.github/workflows/sync-site-scaffolding.yml`;
  do not edit them here, edit them in qwt
- `tools/install-extensions.py`, `tools/install_extensions/` --- `pre-render` step that fetches `coatless-quarto/custom-callout` at a pinned commit, which is [under the AGPL 3.0 (csci201#32)](https://github.com/Morrison-Lab/csci201/issues/32), so it is not vendored.
  Vendored from [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) by `.github/workflows/sync-site-scaffolding.yml` (do not edit them here; edit them in qwt).
  The filters list the extension by path, because Quarto resolves an extension by name before the `pre-render` step runs
- `_extensions/Morrison-Lab/qwx/label-first.lua`, listed by path --- PDF only: moves each remark's and solution's `\label` next to its title, so a split callout box cannot drop it
- `svg-to-pdf.lua` --- PDF only: converts each SVG figure to PDF with `rsvg-convert` before Quarto does,
  because Quarto 1.11's own conversion names a subfile's `../images/<name>.svg` figure `<page>_files/mediabag/../images/<name>.pdf`, which LaTeX cannot open ([dsc#38](https://github.com/Morrison-Lab/dsc/issues/38))
- `tabset-code-in-tabs.html` --- puts each folded code cell inside the language tab it belongs to
- `fit-slide-math.html` --- revealjs include (`include-after-body`), vendored from qwt by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here),
  that shrinks a displayed formula wider than its slide,
  because [a slide cuts off whatever runs past its right edge](https://github.com/Morrison-Lab/qwt/issues/273)
- `R/`, `man/`, `DESCRIPTION`, `NAMESPACE` --- the project is also a small R package
- `references.bib` --- BibTeX bibliography
- `offwhite.scss`, `theme-picker.html` --- the website's Light / Off-white / Parchment / Dark theme dropdown (`theme-picker.html` builds it, `offwhite.scss` styles the two tinted palettes);
  the choice is saved under `lds-theme` (reading the older `mln-theme` as a fallback).
  The slides and the other sites on this origin share it.
  The weekly file sync copies both from qwt, with `anchor-landing.html`, `anchor-index.py`, `revealjs-html-links.lua`, and `qwt-reveal-toggle.html`:
  edit them in [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt), not here
- `page-navigation.html` --- HTML include (`format.html.include-after-body`) that adds floating previous/next arrows in the page margins and fixes navbar highlighting now that Home is in the sidebar; vendored from `Morrison-Lab/lbt` (a private repo, so not linked)
- `anchor-landing.html` --- HTML include (`format.html.include-after-body`) that keeps the reader's place while equations and images change the page height
  (the same file as in `Morrison-Lab/lds`).
  It also sends a link to an id that moved to another page on to that page, by looking the id up in `anchor-index.json`
- `anchor-index.py` --- `post-render` step that writes `_site/anchor-index.json`, which page holds each id, for `anchor-landing.html`;
  a site that vendors `anchor-landing.html` needs this step too, or its moved ids are not followed.
  The index also records each cross-referenceable id's number and title, each page's title and the site's title, for `cross-site-xrefs.lua`
- `_extensions/Morrison-Lab/qwx/cross-site-xrefs.lua` --- filter that turns `@mcs:def-function`, a label on another lab notes site, into a link to the page of that site that holds it, labeled "Definition 1 in Functions (Math for Computer Science)";
  it fetches that site's `anchor-index.json` at render time and caches it in `.quarto/cross-site-xrefs/`
- `styles.css` --- website styling; `styles-reveal.scss`, `qwt-reveal-toggle.html` (the same four-theme dropdown for slides), and the `revealjs-*.lua` filters drive the reveal.js slide output
- `assets/`, `images/` --- static image and asset files (site pages, docs, CI/PR screenshots)
- `.github/workflows/` --- CI workflow definitions
- `.github/scripts/` --- helper scripts used by workflows.
  `add-page-banners.py`, which adds the PR-preview banners, is vendored from [`Morrison-Lab/qwt`](https://github.com/Morrison-Lab/qwt) by `.github/workflows/sync-site-scaffolding.yml` (do not edit it here)
- `.github/instructions/` --- path-scoped Copilot rules that attach by file glob (see `.github/copilot-instructions.md`)
- `CONTRIBUTING.md` --- contributor guide
- `_site/`, `_freeze/`, `.quarto/` --- build artifacts (do not edit by hand)

## Style conventions

Mirrors [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Key points:

- **Lists of 3+ items**: use bullet lists rather than comma-separated prose. Always leave a blank line before a markdown bullet list (especially in `.qmd` files).
- **Code chunks**: HTML output folds code by default: `_quarto-website.yml` sets `code-fold: true` (with `code-tools: true`, so readers can show all code at once), as rme does.
  Keep the default when the *output* (plot, table) is the point and the code is incidental.
  Set `#| code-fold: show` on tutorial code, short examples, code that is the main focus, and chunks where the console output is the main content.
- **R style**: respect `.lintr.R`. Run `lintr::lint_dir()` before declaring R changes done.
- **Navigation**: `_quarto-website.yml` defines a docked sidebar because `page-navigation: true` builds its previous/next links from the sidebar.
  Add each new page to both the navbar and the sidebar, in the same order.
  Keep Home as the first sidebar entry and keep `page-navigation.html` included,
  which fixes the navbar highlighting that entry would otherwise break (see the comments in `_quarto-website.yml` and `page-navigation.html`).
- **Quarto chunks**: prefer chunk options as YAML-style `#|` directives, not as inline `r, opt = val` arguments.

## Working in this repo

- **Don't edit generated files**: `_site/` and `_freeze/` are build outputs.
  `README.md` is written by hand (there is no `README.Rmd`).
- **Local preview**: `quarto preview` (live reload). Full build: `quarto render`. When verifying a single edited page, render just that page (`quarto render <file>.qmd --to html`) rather than the whole site --- the `/render` command is for the full build.
- **Submodules**: `latex-macros/` is the only git submodule (see `.gitmodules`).
  Run `git submodule update --init --recursive` after cloning.
- **Racket**: rendering a chapter with `{racket}` chunks needs `racket` on `PATH`
  (Debian/Ubuntu: `apt-get install racket`;
  the preview, publish and Copilot setup workflows install it).
  Write Racket code that a page shows as a `{racket}` chunk, not a plain `racket` fence,
  and show what it returns through the chunk's output rather than typing the value in the prose.
- **Spell check**: words go in `inst/WORDLIST` (see `.github/workflows/check-spelling.yaml`). Update the wordlist instead of disabling the check.
- **PDF characters**: the PDF build stops at a character that its fonts lack, instead of leaving a blank.
  Quarto then names a `.log` file next to the page, whose "Missing character" line gives the character.
  Use math for a Greek letter or other symbol, or map the character in the `newunicodechar` block in `_quarto.yml`.
- **Link check**: tuned in `lychee.toml`; prefer fixing broken links over adding exceptions.
- **Other CI checks**: `check-quarto-website.yml` runs gha's standard suite, which also verifies bibliography DOIs and flags non-standard characters.
  Fix the flagged source rather than relaxing the check.
- **Dependencies**: Dependabot auto-updates the `latex-macros` submodule and GitHub Actions (see `.github/dependabot.yml`); don't bump those by hand unless a PR needs it.

## ai-config plugin

`.claude/settings.json` declares the `Morrison-Lab` marketplace (source:
[`Morrison-Lab/ai-config`](https://github.com/Morrison-Lab/ai-config)) and enables
its `ai-config@Morrison-Lab` plugin, along with the `posit-dev-skills` and `sembr`
marketplaces the qwt template also carries, matching
[`Morrison-Lab/qbt`](https://github.com/Morrison-Lab/qbt). Declaring is not
installing: a local session still needs `claude plugin install ai-config@Morrison-Lab`
once.
This declaration came from the qwt template.

## Pull request expectations

- Keep PRs scoped --- bug fixes shouldn't smuggle in refactors.
- Write commit messages and PR descriptions explaining the *why*, not just the *what*.
- A PR that edits a published page says whether it corrects an error readers may have seen, which `check-errata-label.yml` checks.
  A correction takes the `errata` label and one line in the PR description for each page,
  `Errata: [Page title](https://morrison-lab.github.io/dsc/chapters/<page>.html): what changed.`,
  from which csci201 builds its [Corrections page](https://morrison-lab.github.io/csci201/chapters/errata.html).
  Start each line with `Errata:`, with no bullet or bold.
  The check accepts a bulleted or bold line,
  but csci201's weekly update leaves it out without a message when the description also has a plain one
  ([gha#2860](https://github.com/Morrison-Lab/gha/issues/2860)).
  The home page's address is `https://morrison-lab.github.io/dsc/index.html`.
  Any other edit takes `Errata: none: <reason>`.
- Don't bypass CI failures (spell check, link check, lint, bibliography DOIs, non-standard chars) --- fix the underlying issue.
- Don't commit `_site/` or `_freeze/` changes unless that is genuinely the intent of the PR.

## Things to avoid

- Adding new top-level dependencies (R packages, Quarto extensions) without a clear reason;
  each dependency is one more thing to keep updated.
- Reformatting unrelated files.
- Inventing URLs or citations --- only use sources actually present in `references.bib` or explicitly provided.

<!-- ai-config:begin (managed by Morrison-Lab/ai-config scripts/wire-repo-config.py) -->
## Cross-project agent rules (ai-config)

This repository follows the maintainer's cross-project agent rules in
[Morrison-Lab/ai-config](https://github.com/Morrison-Lab/ai-config).
If your harness has not already loaded them (Claude Code loads them through
the ai-config plugin), read
[AGENTS.md](https://github.com/Morrison-Lab/ai-config/blob/main/AGENTS.md)
before starting work, and follow it alongside this file.
This file's own instructions add to those rules, and win only where they are
more specific.

Also follow [*Principles of Scientific Computing*](https://morrison-lab.github.io/psc/)
(source: <https://github.com/Morrison-Lab/psc>) for code and, for prose,
[*Principles of Scientific Writing*](https://morrison-lab.github.io/psw/)
(source: <https://github.com/Morrison-Lab/psw>).
<!-- ai-config:end -->
