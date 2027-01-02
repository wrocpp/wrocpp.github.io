# Copilot instructions for wrocpp.github.io

This repository is the wro.cpp publication: an Astro site with posts about C++, plus the captions and
card images that advertise each post on LinkedIn and Facebook. Most pull requests add one post.

## What a post pull request contains

A typical post pull request touches about 24 files. Only a few of them are written by hand:

- `src/content/posts/<date>-<slug>.mdx` is the post. Almost all review value is here.
- `social/<platform>/<slug>/caption.md` and `content.md` are the caption and the card text.
- `social/<platform>/<slug>/config.yaml` holds the card settings.

The rest is generated or copied unchanged from a template. Do not review these files, do not comment
on them, and do not list them one by one in the pull request overview:

- `social/**/assets/**` (`scudoai.css`, `layout.css`, `brand-kit.json`, `logo-symbol.svg`)
- `social/**/index.html`
- `social/**/media/**`
- `social/**/README.md`
- `social/**/image.png` and `public/og/**`
- `package-lock.json`

## What to check in a post

In order of value:

1. Technical accuracy of C++ claims: compiler and library versions, flag names, standard paper numbers,
   function names, and whether the code in the post does what the text says.
2. Numbers and names that must agree between the post, `caption.md` and `content.md`.
3. Frontmatter: `pubDate`, `aiDisclosure`, and links that point to something that exists.

Report a finding only when it is a concrete error or a claim that is likely wrong. Do not suggest
rewording, tone or structure changes. Prose style is already checked in CI by
`scripts/prose-lint.py` against `docs/STYLE.md`, so do not repeat that work.

Keep each comment short: the problem, the evidence, the fix. If there is nothing to report, say so
without a summary of the files.

## Site code

For changes under `src/` (other than `src/content/`) and `scripts/`:

- The site is Astro with TypeScript. `npm run build` runs the content checks first (`prebuild`) and
  then builds the site. `npm run check` runs `astro check`.
- Python scripts in `scripts/` use the standard library. Their tests run with `npm run test:prose`.
- Use ASCII only in scripts, commit messages and pull request descriptions.
- `src/lib/posts.ts` hides a post until its `pubDate` (UTC). Do not flag a future `pubDate` as a bug.

## Rules that must hold

- `aiDisclosure` in the frontmatter defaults to `ai-generated`. Flag a post that sets it to `human`
  or `ai-assisted` when the pull request description says the text was generated.
- Do not suggest edits whose purpose is to make AI-assisted text pass as written by a person.
