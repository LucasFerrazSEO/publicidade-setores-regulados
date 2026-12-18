**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, norms a
regulator published or revised, and suggestions of sectors to add are
welcome through [GitHub Issues](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/issues)
or a pull request.

## Inclusion criteria

A sector or a rule enters the list only if all of this is true:

1. It is a **Brazilian regulated sector** whose advertising is governed by
   a federal law, a regulator's norm (ANVISA, CVM, Banco Central, ANS,
   SUSEP, Ministério da Fazenda and similar) or the CONAR self-regulatory
   code. Professional councils are covered by the sister repository
   [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).
2. The norm can be **read in an official source**: planalto.gov.br, the
   Diário Oficial da União, the regulator's website or the CONAR website.
3. Each status is backed by **an article of the norm**. When the norm is
   silent, the status is "Not addressed".

Blog posts, law firm articles, agency guides and course material are not
accepted as the source of a rule.

## How to suggest a change

Open an issue or a pull request with:

- the sector and the topic;
- the norm, the article and the link to the official text;
- what changed and since when (date of publication or of entry into
  force).

## Pull requests

1. Edit only `data/regras.json`. The README tables and the CSVs are
   generated.
2. Use a new kebab-case `id` for a new sector. Existing ids do not
   change.
3. Write every note in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the norm says, with the article. Mark any interpretation as
  this list's reading.
- Do not promise rankings, AI citation or any other result.
- No affiliate, agency or consultant links.
- This list is not legal advice; notes should not read as if it were.
