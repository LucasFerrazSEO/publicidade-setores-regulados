# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, article or link
fixes, minor for new sectors, topics or a sector's new norm, major for
changed ids, topics or file formats.

## [Unreleased]

### Removed

- The link to the author's agency in the insurance sector. The official links of
  each norm are unchanged.

## [1.0.0] - 2026-12-18

### Added

- Advertising rules of 14 regulated sectors in Brazil (CONAR's general
  code, medicines, medical devices, cosmetics, food and supplements,
  infant food, alcoholic beverages, tobacco, pesticides, betting,
  investments, consumer credit, insurance and health plans), each with
  the norms in force and their official links, a status, article and note
  in Portuguese, English and Spanish for 8 topics (testimonials, before
  and after, prices and promotions, promise of results, paid ads and
  social media, online reviews, website and content, mandatory warnings),
  and practical SEO notes.
- A list of norms evaluated and left out, including repealed norms that
  guides still cite, with the reason.
- `data/regras.json` as the single source, `data/regras.csv` and
  `data/normas.csv` generated from it, and `scripts/build.py`, which
  validates the data and writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
