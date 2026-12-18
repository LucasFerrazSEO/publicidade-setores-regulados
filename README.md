**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# publicidade-setores-regulados

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml)

A curated list of the **advertising rules of regulated sectors in Brazil**
applied to SEO, websites, Google Business Profile, online reviews, content
and ads. For each sector (CONAR's general code, medicines, medical
devices, cosmetics, food and supplements, infant food, alcoholic
beverages, tobacco, pesticides, betting, investments, consumer credit,
insurance and health plans) it gives the norm in force with a link to the
official text, what the norm says about testimonials, before and after
images, prices, promises of results, paid ads, online reviews, content
and mandatory warnings, the article behind each answer, practical notes
for SEO and the date of the check.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> **This is not legal advice.** It is a summary of the norms, written to
> help marketing work stay inside them. Read the norm itself before
> publishing anything close to a limit and, when in doubt, ask the
> regulator or a lawyer.

## At a glance

| | |
|---|---|
| What it is | Curated list of the advertising rules of regulated sectors in Brazil, read for SEO, websites, Google Business Profile, reviews, content and ads |
| Who it is for | SEO professionals, agencies, content writers and companies that advertise a regulated product or service in Brazil |
| Problem it solves | Knowing, before a page, ad or post goes live, what the sector's norm allows on testimonials, before and after, prices, promises, paid ads, reviews, content and mandatory warnings |
| What it includes | 14 sectors, 8 topics each, with status, article and a note in Portuguese, English and Spanish, the norms in force with official links, practical SEO notes, and the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Google Search, Google Ads, Google Business Profile, Google Maps reviews, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitations | Norms change, several were under review when this list was made, and courts interpret them. Not legal advice. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `anvisa-medicamentos` or `apostas` |

## Contents

- [At a glance](#at-a-glance)
- [Rules by sector](#rules-by-sector)
- [How to read the table](#how-to-read-the-table)
- [Norms in force](#norms-in-force)
- [Rules that apply to every sector](#rules-that-apply-to-every-sector)
- [Where to start](#where-to-start)
- [Sectors](#sectors)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Rules by sector

<!-- BEGIN:matrix -->
| Sector | Testimonials | Before and after | Prices and promotions | Promise of results | Paid ads and social media | Online reviews | Website and content | Mandatory warnings |
|---|---|---|---|---|---|---|---|---|
| [CONAR: general code](#conar-general-code) | With conditions | Not addressed | With conditions | With conditions | With conditions | Not addressed | With conditions | Required |
| [ANVISA: medicines](#anvisa-medicines) | With conditions | With conditions | With conditions | With conditions | With conditions | Not addressed | With conditions | Required |
| [ANVISA: medical devices](#anvisa-medical-devices) | Not addressed | Not addressed | Not addressed | With conditions | With conditions | Not addressed | With conditions | Not addressed |
| [ANVISA: cosmetics](#anvisa-cosmetics) | Not addressed | Not addressed | Not addressed | Forbidden | Not addressed | Not addressed | With conditions | Not addressed |
| [ANVISA: food and supplements](#anvisa-food-and-supplements) | With conditions | With conditions | Not addressed | Forbidden | With conditions | Not addressed | With conditions | Required |
| [NBCAL: infant food and bottles](#nbcal-infant-food-and-bottles) | With conditions | Not addressed | With conditions | Not addressed | With conditions | Not addressed | With conditions | Required |
| [Alcoholic beverages](#alcoholic-beverages) | With conditions | Not addressed | With conditions | With conditions | With conditions | Not addressed | With conditions | Required |
| [Tobacco and e-cigarettes](#tobacco-and-e-cigarettes) | Forbidden | Forbidden | With conditions | Forbidden | Forbidden | Forbidden | With conditions | Required |
| [Pesticides](#pesticides) | Not addressed | Not addressed | Not addressed | Forbidden | With conditions | Not addressed | With conditions | Required |
| [Fixed-odds betting](#fixed-odds-betting) | Forbidden | Not addressed | Forbidden | Forbidden | Forbidden | Forbidden | With conditions | Not addressed |
| [CVM: investments](#cvm-investments) | Not addressed | Not addressed | Not addressed | Forbidden | With conditions | Not addressed | With conditions | Required |
| [Consumer credit](#consumer-credit) | Not addressed | Not addressed | Required | Forbidden | With conditions | Not addressed | Not addressed | Required |
| [SUSEP: insurance](#susep-insurance) | Not addressed | Not addressed | Not addressed | Not addressed | With conditions | Not addressed | With conditions | Not addressed |
| [ANS: health plans](#ans-health-plans) | Not addressed | Not addressed | Not addressed | Not addressed | With conditions | Not addressed | With conditions | Required |
<!-- END:matrix -->

## How to read the table

- **Allowed.** The norm allows it, within its general limits.
- **With conditions.** The norm allows it only under conditions, described
  in the sector's section.
- **Forbidden.** The norm forbids it, by name or through a rule that
  covers it. The section says which.
- **Not addressed.** The norm does not deal with the topic. That is not a
  permission: the general rules of the sector, the Consumer Protection
  Code and the platform's own policies still apply.
- **Required.** The norm requires it in the advertising piece (or, where
  the section says so, on the label).

The topics are: testimonials, before and after images, prices and
promotions (including free offers, gifts and discounts), promises or
guarantees of results, paid ads and social media, online reviews (Google
and similar platforms), website and content (blogs, articles, educational
posts) and **mandatory warnings**: the phrases, notices and data that the
norm requires in the piece, such as the medicine warning, the alcohol
warning clause, the infant food notice or the total effective cost of a
credit offer.

**CONAR is self-regulation.** CONAR (Conselho Nacional de
Autorregulamentação Publicitária) is a private entity. Its code binds its
members and is applied by its Ethics Council; it is not law and has no
state sanction. It is in the list because it covers every advertisement,
in any medium, and because some sectors (beers and wines) are covered
mainly by it. The column Type in the table below shows which norms are
law and which are self-regulation.

Notes marked as **this list's reading** are an interpretation of the text,
not what the norm says in so many words.

## Norms in force

<!-- BEGIN:norms -->
| Sector | Regulator | Type | Norms in force | Checked |
|---|---|---|---|---|
| CONAR: general code | CONAR | Self-regulation | [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| ANVISA: medicines | ANVISA | Law and regulation | [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html); [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html); [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm) | 2026-12-18 |
| ANVISA: medical devices | ANVISA | Law and regulation | [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm); [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file) | 2026-12-18 |
| ANVISA: cosmetics | ANVISA | Law and regulation | [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances); [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file); [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm) | 2026-12-18 |
| ANVISA: food and supplements | ANVISA | Law and regulation | [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm); [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf); [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf) | 2026-12-18 |
| NBCAL: infant food and bottles | Ministério da Saúde e ANVISA | Law and regulation | [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm) | 2026-12-18 |
| Alcoholic beverages | Lei 9.294/1996 e CONAR | Law and self-regulation | [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| Tobacco and e-cigarettes | Lei 9.294/1996 e ANVISA | Law and regulation | [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf) | 2026-12-18 |
| Pesticides | Lei 9.294/1996 e MAPA | Law and regulation | [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm) | 2026-12-18 |
| Fixed-odds betting | Presidência e Ministério da Fazenda | Law and regulation | [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm); [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm) | 2026-12-18 |
| CVM: investments | CVM | Law and regulation | [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html); [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html); [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf); [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf) | 2026-12-18 |
| Consumer credit | Lei 8.078/1990 e CMN | Law and regulation | [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm); [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949) | 2026-12-18 |
| SUSEP: insurance | SUSEP e CNSP | Law and regulation | [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953) | 2026-12-18 |
| ANS: health plans | ANS | Law and regulation | [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5); [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html) | 2026-12-18 |
<!-- END:norms -->

## Rules that apply to every sector

The sector norm is one layer. These apply on top of it, to every sector in
the list:

- **Google reviews.** Google's
  [prohibited and restricted content policy for Maps](https://support.google.com/contributionpolicy/answer/7400114)
  does not allow offering incentives (payment, discounts, free goods or
  services) in exchange for a review, discouraging negative reviews or
  asking only satisfied customers for one. Asking every customer for an
  honest review is within Google's policy; what the sector norm says is in
  each section below.
- **Consumer protection.** The Brazilian Consumer Protection Code
  ([Law 8,078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm))
  forbids misleading and abusive advertising for any business (art. 37).
  Misleading includes omission of an essential fact (art. 37 §3º).
- **Personal data.** Photos, testimonials and health data of customers are
  personal data under the
  [LGPD (Law 13,709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm),
  and health data is sensitive personal data. Written consent is still
  needed where the norm allows the image or the testimonial.
- **Ad platforms.** Google Ads and the social networks have their own
  policies for restricted content (health, alcohol, gambling, financial
  services and others), which may require certification or block the ad
  even where Brazilian law allows it. Check the platform's policy for the
  sector before the campaign goes live.

## Where to start

1. Find the sector in [the table](#rules-by-sector) and open the norms
   linked in its section.
2. Check what the product's registration, notification or license allows
   (Anvisa, CVM, SUSEP, ANS) and write nothing beyond it in titles, H1s,
   meta descriptions and ads.
3. Put the mandatory warnings and data in the piece itself: product page,
   ad, post and Business Profile offer. A warning on another page does not
   count for the piece that lacks it.
4. Review title tags, H1s, meta descriptions and the Google Business
   Profile name and posts: health claims, prices, promotions and promises
   tend to appear there first.
5. Check testimonial blocks and review widgets against the sector's rules
   and CONAR's Annex Q.
6. Write down the date you checked the norm. Several sectors had a
   revision, a court case or a provisional measure under way when this
   list was made.

## Sectors

<!-- BEGIN:sectors -->
### CONAR: general code

**What it covers:** Every advertisement in any medium, under the private self-regulation code applied by CONAR's Ethics Council. It is not law and has no state sanction.

**Norms checked**

- [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo): the Brazilian Advertising Self-Regulation Code, read on CONAR's code page on 2026-12-18 (true presentation, advertising identification, comparative advertising and Annex Q on testimonials). The edition number was not confirmed.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | With conditions | Only personal, genuine testimonials tied to the experience of the person, always verifiable. A model without personalization is an advertising license and cannot pass as a testimonial. A consumer appears with real name and surname when identified, an employee or professional model cannot pose as a consumer, and the advertiser needs written authorization before publishing and must prove the testimonial when asked (Annex Q items 5 and 6). | CBAP art. 27 §9º; Anexo Q |
| Before and after | Not addressed | The code does not name before and after images. This list's reading: an image of a result is a claim about an objective fact, so it must be provable (§1º) and cannot mislead by implication, omission, exaggeration or ambiguity (§2º). | CBAP art. 27 §§1º e 2º (leitura) |
| Prices and promotions | With conditions | The ad must be clear about the total price, a claimed price cut must be provable with a document of the previous price, and credit offers show down payment, installments and fees. Free only when there is no cost at all to the consumer, with shipping, tax or other expenses made clear. Direct from the factory, wholesale price and no down payment only when provable. | CBAP art. 27 §§3º, 4º e 5º |
| Promise of results | With conditions | Descriptions, claims and comparisons about objective facts must be provable, and the advertiser and the agency provide proof when asked. No survey or statistic without an identifiable, responsible source, and only pertinent, defensible scientific information, clear to lay readers. | CBAP art. 27 §§1º, 7º e 8º |
| Paid ads and social media | With conditions | Advertising must be clearly distinguishable as such, whatever its form or medium, which covers boosted posts and creator content. CONAR publishes a guide on influencer marketing, whose text was not read for this version. | CBAP art. 28 |
| Online reviews | Not addressed | The code does not deal with online reviews. This list's reading: a customer review republished by the advertiser works as a consumer testimonial and follows Annex Q (real identity, personal experience, proof and authorization). | Anexo Q (leitura) |
| Website and content | With conditions | A journalistic piece (report, article, note, caption) published for payment must be identified so it can be told apart from editorial content. Sponsored posts and paid articles on third-party sites fall here. | CBAP arts. 28 e 30 |
| Mandatory warnings | Required | The required item in every piece is the advertising identification. Sector warnings (alcohol, medicines, betting and others) are in the annexes, and only Annexes P and Q were read for this list. | CBAP arts. 28 e 30 |

**In practice for SEO**

- Paid guest posts, sponsored articles and creator posts must be identified as advertising (arts. 28 and 30). Mark the label where it is visible to the reader.
- Testimonial blocks on the site: keep the written authorization and a way to prove each testimonial, and never use a model or employee as a customer (Annex Q).
- Offers in ads and in Google Business Profile posts: free only with no cost at all, and a crossed-out price needs a record of the previous price (art. 27 §§3º and 4º).
- Statistics in content and on landing pages need an identifiable source, which also makes the page easier to cite (art. 27 §7º).

Checked on: 2026-12-18.

### ANVISA: medicines

**What it covers:** Advertising of prescription and over-the-counter medicines in any medium, by industry, pharmacies and anyone who promotes them.

**Norms checked**

- [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html): Anvisa rule on advertising and promotion of medicines, of 17 December 2008, amended by RDC 23/2009. In force. Anvisa opened a revision process on 5 August 2026, and the rule stays in force during it. The STJ First Panel (REsp 2.035.645, news of 26 August 2024) held provisions that go beyond federal law to be illegal, and ADI 7.788 at the STF discusses its validity.
- [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html): of 20 May 2009, amends articles of RDC 96/2008 and is part of the consolidated text.
- [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): federal law on advertising of medicines and therapies, of 15 July 1996, in force. Article 7 read in full on Planalto on 2026-12-18.
- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): sanitary surveillance law, of 23 September 1976, in force. Advertising only after authorization as set in regulation, prescription products restricted to publications for physicians, dentists and pharmacists, and no misleading indications. Read on Planalto on 2026-12-18.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | With conditions | For over-the-counter medicines, the name, image or voice of a lay person recognizable as a celebrity who claims to use or recommends the medicine is forbidden (art. 26 III). A health professional shown as support needs name and council registration (art. 21). The law forbids testimonials from professionals who are not legally qualified to give them (art. 7º §2º). | RDC 96 arts. 21 e 26 III; Lei 9.294 art. 7º §2º |
| Before and after | With conditions | No literal ban on before and after. For over-the-counter medicines, linking use to physical, intellectual, emotional or sexual performance or to beauty is forbidden unless the property is approved, and so is showing body changes caused by disease in an abusive, misleading or frightening way. The rule on images of people using the medicine (art. 8º III) is one of the points the STJ news describes as illegal (this list's reading of the numbering). | RDC 96 arts. 8º III e XI, 14 e 26 V e VI |
| Prices and promotions | With conditions | No gifts, benefits or advantages to the general public (art. 5º). A discount in percent or a promotional price must also show the full price (art. 11 §4º). Loyalty programs cannot score, exchange or raffle medicines (art. 10), and free samples of over-the-counter medicines are forbidden (art. 33 §3º). Price lists follow art. 18. | RDC 96 arts. 5º, 10, 11 §4º, 18 e 33 §3º |
| Promise of results | With conditions | Claims must be scientifically proven (art. 7º), and the law forbids claims that cannot be scientifically proven (art. 7º §2º). Safe, effective and quality only with a justification taken from a referenced study, and absolute terms only if faithfully quoted from one. Over-the-counter ads cannot say clinically demonstrated or scientifically proven, nor suggest that a doctor's visit is unnecessary. | RDC 96 arts. 7º, 9º III e IV e 26 I e II; Lei 9.294 art. 7º §2º |
| Paid ads and social media | With conditions | Prescription medicines: advertising only in publications for health professionals, and on the internet only in a restricted, registered area. Over-the-counter medicines may be advertised in the media with warnings. Imperatives such as take, use or try are forbidden (art. 8º VII), and so is undeclared advertising in editorial space (art. 4º). The RDC has no specific rule on influencers. | Lei 9.294 art. 7º caput e §1º; Lei 6.360 art. 58 §1º; RDC 96 arts. 4º, 8º VII, 27 e 29 |
| Online reviews | Not addressed | RDC 96 does not mention online reviews. This list's reading: a review republished by the advertiser to promote a medicine is advertising and follows arts. 3º, 7º, 8º and 26. | n/d |
| Website and content | With conditions | Indirect advertising, including mentioning a treatment for a specific condition to promote a product, is forbidden (art. 4º), and so is suggesting self-diagnosis (art. 8º II). A package leaflet of a prescription medicine published openly must reproduce the approved text without advertising arguments. This list's reading: educational content with no brand and no push to consume falls outside the concept of advertising. | RDC 96 arts. 2º, 4º, 8º II e 29 parágrafo único |
| Mandatory warnings | Required | The law requires, in all medicine advertising, a warning that if symptoms persist a doctor should be consulted (art. 7º §5º). Over-the-counter pieces also carry trade name, active substance, registration number and the RDC warning, and on the internet the warning stays permanent and visible (art. 24 III). The sedation warning (art. 17) is among the points the STJ news describes as illegal. | Lei 9.294 art. 7º §5º; RDC 96 arts. 22, 23 e 24 III |

**In practice for SEO**

- A pharmacy or clinic site should not show the trade name, price or benefits of a prescription medicine in open pages, ads or the Business Profile (Lei 9.294 art. 7º; RDC 96 arts. 27 and 29).
- Over-the-counter product pages and ads carry the warning of art. 7º §5º of the law and the items of RDC 96 art. 22, in a visible block (art. 24 III).
- Discounts show the full price next to the promotional one, and loyalty points never apply to medicines (RDC 96 arts. 10 and 11 §4º).

Checked on: 2026-12-18.

### ANVISA: medical devices

**What it covers:** Advertising of medical devices (equipment, materials and software as a medical device). There is no specific Anvisa advertising rule for them, so the general law applies.

**Norms checked**

- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): sanitary surveillance law, in force. Advertising only after authorization as set in regulation, prescription products restricted to publications for physicians, dentists and pharmacists (art. 58 §1º), and no indication that leads to error or attributes characteristics the product does not have (art. 59). Read on Planalto on 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): regulation of Lei 6.360, of 14 August 2013, in force. Advertising of products and brands in any medium is subject to sanitary surveillance and to Anvisa's specific rules. Read on Planalto on 2026-12-18.
- [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file): Anvisa guidance, not a norm. All communication about a device must strictly match the information submitted to Anvisa in the registration or notification.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No device rule deals with testimonials. Lei 6.360 art. 59 (nothing misleading) and the match with the registration still apply to what the testimonial says. | n/d |
| Before and after | Not addressed | No specific rule. This list's reading: a result image cannot mislead or go beyond the indications registered or notified to Anvisa. | Lei 6.360 art. 59 (leitura) |
| Prices and promotions | Not addressed | No rule on prices or promotions for medical devices in the texts read. | n/d |
| Promise of results | With conditions | Claims of efficacy or performance must match the information submitted to Anvisa. The law forbids attributing purposes or characteristics the product does not have, and Anvisa guidance says advertising that contradicts the registration is subject to surveillance action. | Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º |
| Paid ads and social media | With conditions | Advertising requires authorization as set in regulation (caput). A product sold under prescription is restricted to publications for physicians, dentists and pharmacists (§1º). Which devices count as sold under prescription was not defined in the texts read. | Lei 6.360 art. 58 caput e §1º |
| Online reviews | Not addressed | No specific rule. This list's reading: a review republished by the advertiser becomes advertising and follows art. 59. | n/d |
| Website and content | With conditions | Content that describes purpose, performance or indications must match the registration or notification. | Lei 6.360 art. 59; Manual Anvisa 2025 cap. III |
| Mandatory warnings | Not addressed | No mandatory warning in device advertising was found in the texts read. Labeling requirements exist in a separate Anvisa rule, whose text was not opened. | n/d |

**In practice for SEO**

- Before writing a device page, check purpose, indications and risk class in the Anvisa registration or notification, and do not go beyond them in title, H1, meta description or ads (Lei 6.360 art. 59).
- Best, risk-free or a promised result without support in the registration can be read as misleading advertising (Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º).

Checked on: 2026-12-18.

### ANVISA: cosmetics

**What it covers:** Personal hygiene products, cosmetics and perfumes. The Anvisa rule regulates labeling and claims, and advertising follows the general law.

**Norms checked**

- [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances): Anvisa rule on definition, classification, labeling and regularization of hygiene products, cosmetics and perfumes, of 19 September 2024, in force, replacing RDC 752/2022. The official full text did not open; article numbers come from an unofficial copy, and the link between the two RDCs is confirmed by Anvisa in Voto 78/2026.
- [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file): Anvisa decision of 2026 on a labeling appeal. It states that the ban on therapeutic claims from RDC 752/2022 is kept in RDC 907/2024 and treats a claim of relief from skin irritation as therapeutic.
- [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): defines hygiene products, perfumes and cosmetics (cosmetics are for external use, to protect or beautify the body), and sets the advertising rules of arts. 58 and 59. Art. 58 §2º says advertising of cosmetics and hygiene products will follow specific regulation. Read on Planalto on 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): advertising and labeling subject to sanitary surveillance and Anvisa's specific rules. Read on Planalto on 2026-12-18.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No cosmetics rule read deals with testimonials. This list's reading: what a testimonial says is attributed to the advertiser, so a therapeutic claim made by the customer falls under the same ban. | n/d |
| Before and after | Not addressed | No literal rule. This list's reading: a result image that suggests treatment or action beyond intact skin can be read as a therapeutic claim or as misleading (Voto 78/2026). | Lei 6.360 art. 59 (leitura) |
| Prices and promotions | Not addressed | No rule on prices or promotions was found for cosmetics. | n/d |
| Promise of results | Forbidden | Labeling cannot mislead about the product's properties or carry therapeutic claims. Anvisa treated relief of skin irritation as a therapeutic claim (Voto 78/2026). This list's reading: cure, treat and relieve fall into the same ban. | RDC 907/2024 art. 12 I e II (numeração não oficial); Lei 6.360 art. 59 |
| Paid ads and social media | Not addressed | No restriction of medium or schedule in the texts read, and no rule on influencers was confirmed. Advertising is subject to surveillance, and extending the labeling ban on therapeutic claims to ads is this list's reading of art. 59. | Lei 6.360 art. 58; Decreto 8.077 art. 15 §3º |
| Online reviews | Not addressed | No specific rule. This list's reading: a review republished by the advertiser is advertising and follows art. 59. | n/d |
| Website and content | With conditions | Educational content cannot attribute a therapeutic action or a property different from the regularized one. Anvisa states that cosmetics act on intact skin and have no therapeutic purpose. | Lei 6.360 arts. 3º V e 59; Voto 78/2026 |
| Mandatory warnings | Not addressed | Labeling has its own mandatory items (such as the ingredient list), but no warning required in every advertising piece was found for cosmetics. | n/d |

**In practice for SEO**

- Product pages, ads and the Business Profile should use the same claims as the label, with appearance verbs (moisturizes, beautifies) and never cure, treat or relieve (Lei 6.360 arts. 3º V and 59; Voto 78/2026).
- Keyword targeting for disease or symptom terms (acne treatment, dermatitis relief) pushes a cosmetic page toward a therapeutic claim. This list's reading is to target appearance and care terms.

Checked on: 2026-12-18.

### ANVISA: food and supplements

**What it covers:** Food in general and food supplements. Labeling rules also apply to advertising texts about food.

**Norms checked**

- [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm): basic food rules, of 21 October 1969, in force with later changes. Labeling rules apply to advertising texts (art. 23), and inspection extends to advertising (art. 31).
- [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf): health requirements for food supplements, of 26 July 2018, in force. A 2025 public consultation proposed changes, with the final result not confirmed.
- [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf): nutrition labeling of packaged food, of 8 October 2020, in force, read in Anvisa's official English translation.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | With conditions | No rule on testimonials as such. Indications that mislead about quality or nature are forbidden in advertising too, and a supplement cannot claim or suggest a medicinal or therapeutic purpose. This list's reading: a testimonial saying it treated or cured falls under that ban. | DL 986 arts. 21 e 23; RDC 243 art. 17 I |
| Before and after | With conditions | No article names before and after, but graphic representations that imply a therapeutic purpose or superiority over conventional food are forbidden for supplements. This list's reading: weight-loss before and after images are risky. | RDC 243 art. 17 I e IV; DL 986 art. 21 |
| Prices and promotions | Not addressed | The articles read have no rule on prices or promotions for food in general. Infant formulas and bottles are in the NBCAL sector. | n/d |
| Promise of results | Forbidden | Superlatives only as allowed by the identity standard, and quality indications not provided for are forbidden. Supplement claims are limited to the ones authorized by Anvisa, with no change of wording (art. 16 §1º), and the list of authorized claims was not read for this version. | DL 986 arts. 20 a 22; RDC 243 arts. 16 e 17 I |
| Paid ads and social media | With conditions | Labeling rules apply to advertising texts and materials, and inspection covers advertising. No restriction of medium or schedule was found for food in general. | DL 986 arts. 23 e 31; RDC 243 arts. 16 e 17 |
| Online reviews | Not addressed | No rule on customer reviews. This list's reading: republishing a review that says it cures, slims or treats equals the claim forbidden by RDC 243 art. 17. | n/d |
| Website and content | With conditions | Educational content about a supplement cannot suggest a therapeutic purpose. | RDC 243 art. 17; DL 986 art. 23 |
| Mandatory warnings | Required | The name Suplemento Alimentar near the brand, nutrition labeling and front-of-pack labeling are mandatory. They are label rules, and their use on the website is this list's reading. | RDC 243 arts. 12 a 15; RDC 429 arts. 18 e 30 |

**In practice for SEO**

- Supplement pages use only the claims authorized by Anvisa, word for word (RDC 243 art. 16 §1º). Check the official list before publishing, since it was not read for this version.
- Treat, cure, prevent disease and images that suggest a medicine fall under RDC 243 art. 17 I, and DL 986 art. 23 takes that to advertising, including ads and the Business Profile.

Checked on: 2026-12-18.

### NBCAL: infant food and bottles

**What it covers:** Food for infants and young children (formulas, milks, transition and cereal-based foods) and bottles, teats and pacifiers.

**Norms checked**

- [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm): law on the marketing of food for infants and young children and related products, of 3 January 2006, in force. Arts. 1º to 9º, 18 and 19 read on Planalto on 2026-12-18. Its regulation (Decreto 9.579/2018) was not read.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | With conditions | Commercial promotion, which includes testimonials, is forbidden in any medium for infant formulas, formulas for high-risk newborns and bottles, teats and pacifiers (art. 4º). Other covered foods may be promoted with the mandatory notice of art. 5º. Educational material cannot carry texts, including from health professionals, that recommend or may induce the use of bottles, teats, pacifiers or breast milk substitutes. | Lei 11.265 arts. 4º, 5º e 19 §1º |
| Before and after | Not addressed | The articles read do not deal with before and after images. The general ban of art. 4º covers any promotion of the products it lists. | n/d |
| Prices and promotions | With conditions | Commercial promotion means any activity meant to induce purchase, so this list reads discounts, promotional packs and special displays of the products of art. 4º as forbidden. Donations or reduced prices to maternity wards and child care institutions are forbidden (art. 9º). | Lei 11.265 arts. 3º V e XXVII, 4º e 9º |
| Promise of results | Not addressed | The articles read (1º to 9º, 18 and 19) do not deal with promises of results. The labeling articles were not checked for this version. | n/d |
| Paid ads and social media | With conditions | Forbidden in any medium for infant formulas, formulas for high-risk newborns and bottles, teats and pacifiers (art. 4º). Follow-on formulas for young children, milks and transition or cereal-based foods may be advertised with the visual or audio notice of art. 5º. | Lei 11.265 arts. 4º e 5º |
| Online reviews | Not addressed | No rule on reviews. This list's reading: a review republished by the seller to promote a product of art. 4º is commercial promotion. | n/d |
| Website and content | With conditions | Educational material on infant feeding, including electronic information systems, must explain the benefits of breastfeeding and the other items of art. 19, cannot induce the use of bottles or substitutes, and cannot be produced or sponsored by manufacturers, importers, suppliers or distributors of the covered products (art. 19 §2º). Distributors include retailers (art. 3º XII). | Lei 11.265 arts. 3º XII e XXIV e 19 |
| Mandatory warnings | Required | Promotion of the foods allowed to be promoted carries a Ministry of Health notice on breastfeeding, with the exact wording in art. 5º (one for follow-on formulas and milks, another for transition foods). Events sponsored by these companies carry the notice of art. 8º §2º. | Lei 11.265 arts. 5º e 8º §2º |

**In practice for SEO**

- No paid ads, Business Profile offers or promotional pages for infant formulas, bottles, teats and pacifiers (art. 4º). A store can list them, and this list's reading is that price, catalog and product page wording need a legal check.
- A store blog about infant feeding is educational material produced by a distributor, which art. 19 §2º forbids. Content strategy for these retailers should avoid that subject (this list's reading).
- Ads for the foods that may be promoted carry the art. 5º notice word for word, visual or audio depending on the medium.

Checked on: 2026-12-18.

### Alcoholic beverages

**What it covers:** Alcoholic beverages. The law covers drinks above 13 degrees Gay-Lussac, and beers and wines are covered by CONAR's Annex P.

**Norms checked**

- [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): federal law, in force. For the law, alcoholic beverages are drinks with alcohol content above thirteen degrees Gay Lussac (art. 1º sole paragraph). Read on Planalto on 2026-12-18.
- [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo): CONAR self-regulation for beers and wines, read on the code page on 2026-12-18. Annex A (spirits) and Annex T (ices) were not read, and neither was the resolution with the exact warning wording.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | With conditions | The law forbids linking the product to greater success or sexuality. Under Annex P, children and teenagers do not appear, anyone shown must be and look over 25, and a famous person follows Annex Q item 2. | Lei 9.294 art. 4º §1º; Anexo P itens 2 e 3 |
| Before and after | Not addressed | No specific article. | n/d |
| Prices and promotions | With conditions | The law does not regulate prices. Annex P forbids imperative appeals to consume and offers of an exaggerated number of units. | Anexo P item 1 |
| Promise of results | With conditions | No link to Olympic or competitive sport, healthy performance of any activity, driving, or greater success or sexuality. Annex P also forbids scenes that show or suggest drinking and links to social success or seduction. | Lei 9.294 art. 4º §1º; Anexo P item 3 |
| Paid ads and social media | With conditions | Drinks above 13 degrees Gay-Lussac: radio and TV advertising only between 9 pm and 6 am, and the law sets no schedule for the internet. Beers and wines: ads only in programs, publications or websites aimed mainly at adults, and internet videos follow the TV rule for the warning. | Lei 9.294 art. 4º caput; Anexo P itens 2 e 4 |
| Online reviews | Not addressed | No specific article. | n/d |
| Website and content | With conditions | Brand websites of beers and wines must have a selective access device to keep minors from browsing them. The law has no article on editorial content. | Anexo P item 2 |
| Mandatory warnings | Required | Annex P: every ad, in any medium, carries the warning clause defined by a CONAR resolution, whose exact wording was not read. The law requires the warning Evite o Consumo Excessivo de Álcool on labels (art. 4º §2º) and a notice inside points of sale that driving under the influence is a crime (art. 4º-A). | Anexo P item 4; Lei 9.294 arts. 4º §2º e 4º-A |

**In practice for SEO**

- Beer and wine brand sites need an age gate (Annex P item 2). This list's reading: keep the pages that answer searches indexable behind a gate that does not block crawling, and check how the search engine sees them.
- Bars, restaurants and retailers are also covered by Annex P (item 7), so their posts and ads about beer or wine follow the same rules.
- Site copy and ads should not link the drink to sport, driving, performance, success or seduction (Lei 9.294 art. 4º §1º; Annex P item 3).

Checked on: 2026-12-18.

### Tobacco and e-cigarettes

**What it covers:** Cigarettes, cigars, pipes and any smoking product, and electronic smoking devices, whose advertising is fully forbidden.

**Norms checked**

- [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): federal law, in force, art. 3º as worded by Lei 12.546/2011. Read on Planalto on 2026-12-18.
- [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf): Anvisa rule of 23 April 2024 that forbids making, importing, selling, distributing, storing, transporting and advertising electronic smoking devices, in force since 2 May 2024, replacing RDC 46/2009. Read in a copy of the Anvisa text hosted by a state health department, since the Anvisa PDF did not open.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Forbidden | Commercial advertising of smoking products is forbidden throughout Brazil, except for displaying the products at the point of sale. Electronic smoking devices: all advertising is forbidden. | Lei 9.294 art. 3º caput e §1º VI; RDC 855 arts. 2º VI e 3º |
| Before and after | Forbidden | Advertising is forbidden, with no exception for images. | Lei 9.294 art. 3º; RDC 855 art. 3º |
| Prices and promotions | With conditions | Cigarettes: the only exception is display at the point of sale, with the warnings and a price table that includes the minimum retail price. Samples, gifts and sales by mail are forbidden. Electronic smoking devices: nothing is allowed. | Lei 9.294 arts. 3º caput e 3º-A I e II; RDC 855 art. 3º |
| Promise of results | Forbidden | No suggestion of well-being or health, calming or stimulating effects, or links to sport. For electronic devices, claims without scientific proof are themselves forbidden advertising. | Lei 9.294 art. 3º §1º; RDC 855 art. 2º VI d |
| Paid ads and social media | Forbidden | Advertising through electronic media, including the internet, is forbidden, as are sponsorship of cultural or sports activities and paid product placement. For electronic devices, paid articles in media outlets are also forbidden advertising. | Lei 9.294 art. 3º-A III, V e VII; RDC 855 arts. 2º VI e 3º |
| Online reviews | Forbidden | For electronic devices, any other form of communication that promotes the product and may encourage consumption is advertising. This list's reading: a review published to promote it falls under that definition. | RDC 855 art. 2º VI e (leitura) |
| Website and content | With conditions | The definition of advertising does not reach purely technical and scientific debate about electronic devices. Outside it, content that promotes the product is advertising. | RDC 855 art. 2º §2º |
| Mandatory warnings | Required | Advertising material and packages carry Ministry of Health warnings with images, in the wording the Ministry sets. Packages also carry an extra warning on 30% of the lower front face (since 1 January 2016) and the Anvisa identification. | Lei 9.294 arts. 3º §§2º a 6º e 3º-B |

**In practice for SEO**

- A site with price, catalog or product photos of smoking products is internet advertising, which art. 3º-A III forbids. The only exception is display inside the point of sale.
- For e-cigarettes and vapes, catalog, display and brand in any medium, including digital, are forbidden advertising (RDC 855 art. 2º VI). This list's reading: a Business Profile or paid ad for a shop selling them works as promotion of the product.

Checked on: 2026-12-18.

### Pesticides

**What it covers:** Agricultural pesticides with toxic effect for humans, whose advertising is restricted to farmers and livestock producers.

**Norms checked**

- [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): federal law, in force. Advertising of pesticides with toxic effect must be restricted to programs and publications aimed at farmers and livestock producers. Read on Planalto on 2026-12-18. Lei 14.785/2023 does not mention Lei 9.294 in the articles read.
- [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm): pesticide law of 27 December 2023, in force, which repealed Lei 7.802/1989 (art. 65 I). The articles read have no chapter on commercial advertising, only rules on labels and package inserts.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No article. | n/d |
| Before and after | Not addressed | No article. | n/d |
| Prices and promotions | Not addressed | No article. | n/d |
| Promise of results | Forbidden | Optional information on labels and inserts cannot mislead about nature, composition, safety or efficacy, nor state that the product is safe or non-toxic. This is a label rule, and applying it to advertising is this list's reading. | Lei 14.785 art. 43 §2º |
| Paid ads and social media | With conditions | Advertising must be restricted to programs and publications aimed at farmers and livestock producers, with a full explanation of application and precautions, as set by the Ministry of Agriculture and without prejudice to health rules. | Lei 9.294 art. 8º |
| Online reviews | Not addressed | No article. | n/d |
| Website and content | With conditions | Promotional content follows the medium restriction of art. 8º. The law does not deal with educational content. | Lei 9.294 art. 8º |
| Mandatory warnings | Required | Advertising must carry a complete explanation of application and precautions (art. 8º), and labels and inserts have mandatory content. A specific warning phrase for advertising was not confirmed. | Lei 9.294 art. 8º; Lei 14.785 art. 43 |

**In practice for SEO**

- An open product page or ad aimed at the general public for a toxic pesticide goes against art. 8º. Target audience and medium need to be farmers and livestock producers.
- Never write safe or non-toxic about the product (Lei 14.785 art. 43 §2º).

Checked on: 2026-12-18.

### Fixed-odds betting

**What it covers:** Fixed-odds betting (bets). Since 25 September 2026 a provisional measure forbids its exploitation, offer and advertising in Brazil.

**Norms checked**

- [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm): provisional measure of 25 September 2026, in force with the force of law since publication (art. 30). It forbids the exploitation, offer, intermediation and advertising of fixed-odds betting. It still depends on conversion into law by Congress, with a deadline of 4 March 2027, and is challenged in direct actions of unconstitutionality at the STF, according to news reports not checked on the STF site. This list's reading: if it loses effect, the previous regime may come back.
- [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm): betting law of 29 December 2023, almost entirely repealed by MP 1.394/2026 (art. 29 II), including the advertising rules of arts. 16 and 17. Listed because guides still cite it.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Forbidden | All communication, advertising, marketing and sponsorship of fixed-odds betting is forbidden in any medium, covering all content that offers, promotes, publicizes or facilitates access, whatever the format or payment. This list's reading: testimonials fall under the general ban. | MP 1.394 art. 16 caput e §1º |
| Before and after | Not addressed | The provisional measure does not deal with before and after images. The general ban of art. 16 covers any promotion. | n/d |
| Prices and promotions | Forbidden | Bonuses, promotions and offers are betting marketing and fall under the ban. The earlier rules of Lei 14.790 were repealed. | MP 1.394 art. 16 |
| Promise of results | Forbidden | Any advertising is forbidden, so any claim about winnings is too. The earlier specific ban on unfounded claims about odds or winnings (Lei 14.790 art. 17) was repealed together with the law. | MP 1.394 art. 16 |
| Paid ads and social media | Forbidden | Forbidden whatever the form of payment. The infringement is abusive advertising under the Consumer Protection Code (MP art. 18), and providers are liable if they do not stop circulation, with fines of up to 10% of the group's revenue in Brazil (arts. 19 to 22). | MP 1.394 arts. 16 §1º, 18 e 19 a 22 |
| Online reviews | Forbidden | Content that promotes or facilitates access is forbidden. This list's reading: that reaches published recommendations and reviews of betting platforms. | MP 1.394 art. 16 §1º (leitura) |
| Website and content | With conditions | Editorial content that offers, promotes or facilitates access is forbidden. Content published before 25 September 2026 is exempt only when the betting advertising is accessory to it (art. 17). Neutral information is not addressed (this list's reading). | MP 1.394 arts. 16 §1º e 17 |
| Mandatory warnings | Not addressed | The warnings, age limit and rating notice of Lei 14.790 were repealed with it. The new regime has no warning requirement because advertising itself is forbidden. | n/d |

**In practice for SEO**

- Affiliate sites, comparison pages and bonus pages aimed at the Brazilian public fall under the ban of art. 16 §1º, whatever the payment model.
- Ads, creator posts and sponsorships are forbidden (art. 16), and the platform that carries them is also liable (arts. 19 to 22).
- The regime depends on a provisional measure under review in Congress and at the STF. Check its status before any decision about old content.

Checked on: 2026-12-18.

### CVM: investments

**What it covers:** Public offerings of securities, investment funds, securities analysts and investment advisers.

**Norms checked**

- [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html): public offerings of securities, of 13 July 2022, in force with later amendments. Arts. 10 to 12 deal with advertising of the offering.
- [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html): securities analysts, of 25 February 2021, in force with later amendments.
- [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf): securities consulting (individual advice and recommendation), of 25 February 2021, in force with later amendments.
- [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf): investment funds, of 23 December 2022, in force with later amendments. Arts. 47 and 54 to 60 of the general part deal with disclosure material. The annexes by fund type were not read one by one.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | The four resolutions read do not deal with testimonials. Recommending an investment falls under the analyst and adviser rules (see Website and content). | n/d |
| Before and after | Not addressed | No rule on before and after images. Past performance is covered under Mandatory warnings. | n/d |
| Prices and promotions | Not addressed | No rule on promotions, gifts, raffles or discounts in the texts read. Fees are required only when a piece cites performance (Res. 175 art. 56). | n/d |
| Promise of results | Forbidden | Communication cannot promise future returns or assure or suggest guaranteed results or absence of risk. Wording cannot hide risks or mislead. | Res. 20 art. 14 §1º; Res. 19 art. 12 §1º; Res. 175 art. 47 §2º; Res. 160 art. 12 §2º IV |
| Paid ads and social media | With conditions | Before the offering period, participants must refrain from advertising it, with exceptions (art. 11). After it starts, advertising material is allowed with sender identification and serene, moderate language (art. 12). Analyst rules apply to the internet, apps and electronic messages (Res. 20 art. 14 §2º). | Res. 160 arts. 11 e 12; Res. 20 art. 14 §2º; Res. 175 art. 54 |
| Online reviews | Not addressed | None of the four resolutions deals with online customer reviews. | n/d |
| Website and content | With conditions | Text, video or presentation that analyzes a specific security or issuer and may influence investment decisions is an analysis report, reserved to accredited analysts. Individual investment advice is reserved to authorized advisers. This list's reading: general educational content that names no specific security falls outside these definitions. | Res. 20 arts. 1º e 2º; Res. 19 arts. 1º e 2º; Res. 160 art. 12 II |
| Mandatory warnings | Required | Fund material: identified as disclosure material, with risk warning and reference to the regulation (art. 54). Citing performance requires the data of art. 56 and comparison with a market index (art. 57), and past performance requires the warning that it does not guarantee future results and that funds are not guaranteed by the administrator, manager, insurance or FGC (art. 59). | Res. 175 arts. 54, 55, 56, 57 e 59; Res. 160 art. 12 §1º |

**In practice for SEO**

- A page or post that cites fund performance carries the art. 59 warning and the data of art. 56 in the same material. Guaranteed return and risk-free are forbidden (Res. 175 art. 47 §2º).
- Articles and videos that analyze a specific stock or issuer are analysis reports (Res. 20 art. 1º). Keep the blog on general education unless an accredited analyst signs it.

Checked on: 2026-12-18.

### Consumer credit

**What it covers:** Offers of credit, financing and installment sales to consumers, by financial institutions, retailers and intermediaries.

**Norms checked**

- [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm): Consumer Protection Code, of 11 September 1990, in force. Arts. 54-A to 54-G were added by Lei 14.181/2021 (over-indebtedness). Arts. 37, 52, 54-B and 54-C read on Planalto on 2026-12-18.
- [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949): principles of the relationship between financial institutions and customers, of 30 September 2021, in force, amended by Res. CMN 5.117/2024. Only art. 7º was read.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No specific rule. The general ban on misleading advertising (CDC art. 37) applies. | n/d |
| Before and after | Not addressed | No specific rule. | n/d |
| Prices and promotions | Required | Before contracting: price in reais, late interest and effective annual rate, legal charges, number and frequency of installments and total to pay (art. 52). At the time of the offer: total effective cost, monthly effective rate and late charges, installment amount and offer validity of at least 2 days, supplier name and address, and the right to early repayment (art. 54-B). The offer itself must show at least the total effective cost, the lender and the total with and without financing (§3º). | CDC arts. 52 e 54-B I a V e §3º |
| Promise of results | Forbidden | In any credit offer, advertising or not, it is forbidden to indicate, expressly or implicitly, that the operation can be closed without checking credit bureaus or without assessing the consumer's financial situation, and to hide or obscure the costs and risks. | CDC art. 54-C II e III |
| Paid ads and social media | With conditions | The bans of art. 54-C apply to advertising offers, and pressuring or harassing the consumer to contract is forbidden, especially an elderly, illiterate, ill or vulnerable consumer or when a prize is involved. Institutions must keep offers and advertising consistent with their relationship policy (CMN 4.949 art. 7º). | CDC art. 54-C caput e IV; Res. CMN 4.949 art. 7º |
| Online reviews | Not addressed | No specific rule. | n/d |
| Website and content | Not addressed | No rule on editorial content about credit. When the text is advertising, the ban on misleading advertising applies (CDC art. 37 §1º). | n/d |
| Mandatory warnings | Required | The minimum information of the offer, listed under Prices and promotions, works as the mandatory disclosure of every credit ad. | CDC arts. 52 e 54-B §3º |

**In practice for SEO**

- A page or ad that highlights a rate or installment shows, in the same offer, the total effective cost, the lender and the total with and without financing (art. 54-B §3º).
- Keywords and ad copy such as no credit check or no credit analysis are forbidden by art. 54-C II, in any offer.
- This list's reading: urgency calls aimed at elderly or vulnerable audiences run into art. 54-C IV.

Checked on: 2026-12-18.

### SUSEP: insurance

**What it covers:** Insurers, capitalization, open pension plans and intermediaries, under the conduct rules for the relationship with customers.

**Norms checked**

- [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953): conduct principles in the relationship with customers, of 4 March 2020, effective from 1 July 2020. The original text was read. Later amendments were not confirmed, and it is a conduct rule, not a specific advertising rule for brokers.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No specific rule. | n/d |
| Before and after | Not addressed | No specific rule. | n/d |
| Prices and promotions | Not addressed | The resolution does not deal with prices, promotions or raffles. Other rules on capitalization and raffles were not checked. | n/d |
| Promise of results | Not addressed | No literal ban. The duty of a clear offer that minimizes misunderstanding applies, and a misleading promise of coverage falls under the general ban on misleading advertising (CDC art. 37), as this list reads it. | Res. 382 art. 3º §1º V (leitura) |
| Paid ads and social media | With conditions | Offer, promotion and disclosure must be clear and adequate, with practices that minimize misunderstanding. Supervised entities keep consistent routines for advertising, and a mystery shopper can test promotion and disclosure, in person or remotely. | Res. 382 arts. 3º §1º V, 7º III e 9º |
| Online reviews | Not addressed | No specific rule. | n/d |
| Website and content | With conditions | Contract information must be clear, timely and appropriate, and disclosure clear and adequate. | Res. 382 art. 3º §1º V e VI |
| Mandatory warnings | Not addressed | The resolution imposes no warning or registration number in every piece. Whether the broker's SUSEP registration must appear in ads was not confirmed. | n/d |

**In practice for SEO**

- Pages and ads of insurers and brokers must match what is actually sold, since a mystery shopper can test them remotely (Res. 382 arts. 3º §1º V and 9º).
- Responsibility for advertising stays with the entity even when outsourced (art. 3º §3º), which covers agencies, affiliates and comparison pages acting on its behalf.

Checked on: 2026-12-18. Learn more (Brazilian Portuguese): <https://lucasferrazseo.com/segmentos/marketing-digital-para-corretores-de-seguros/>

### ANS: health plans

**What it covers:** Institutional advertising material of health plan operators.

**Norms checked**

- [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5): institutional advertising material of operators, of 5 November 2002 according to the ANS text (Portaria ANS 18/2023 lists 15 November 2002). No mark of repeal, listed as in force by Portaria ANS 18/2023. Status after October 2023 not confirmed.
- [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html): penalties for infringements of health plan legislation, of 30 March 2006. Text with no mark of repeal; current status not confirmed.

| Topic | Status | What the norm says | Reference |
|---|---|---|---|
| Testimonials | Not addressed | No ANS rule read deals with testimonials. | n/d |
| Before and after | Not addressed | No rule. | n/d |
| Prices and promotions | Not addressed | RN 16 does not deal with prices or promotions. | n/d |
| Promise of results | Not addressed | No ANS rule read on promises of results. This list's reading: coverage cannot be promised beyond the contract, under the general ban on misleading advertising (CDC art. 37). | n/d |
| Paid ads and social media | With conditions | The registration requirement covers institutional material such as direct mail, leaflets, printed ads, posters and panels. Digital media is not listed. This list's reading: the list is given as examples, so it may reach digital ads. | RN 16 art. 1º e parágrafo único |
| Online reviews | Not addressed | No rule. | n/d |
| Website and content | With conditions | An operator with a website must include a link to the ANS website. | RN 16 art. 2º |
| Mandatory warnings | Required | Institutional advertising material carries the operator's ANS registration number in the model of the annex. Breaking the identification rules, including those on institutional advertising, is an infringement with warning and a fine of R$ 10,000.00 (RN 124 art. 29). | RN 16 arts. 1º e 2º; RN 124 art. 29 |

**In practice for SEO**

- Put the ANS registration number in the site footer, on plan pages and in ads, and link to the ANS website (RN 16 arts. 1º and 2º).
- RN 16 is addressed to operators. Whether it extends to brokers and agencies that sell plans was not confirmed, so this list's reading is to apply it when the piece shows the operator's brand.

Checked on: 2026-12-18.
<!-- END:sectors -->

## Evaluated and left out

Norms that were researched but did not make the list, norms that guides
still cite but that were repealed, and parts of a norm that could not be
confirmed in an official source, with the reason.

<!-- BEGIN:excluded -->
| Norm | Why it is not in the list |
|---|---|
| ANVISA, RDC 752/2022 | Former cosmetics labeling rule, still cited by guides. Repealed by RDC 907/2024, as Anvisa confirms in Voto 78/2026. |
| ANVISA, RDC 24/2010 | Advertising of food high in sugar, saturated fat, trans fat and sodium. Its effective status is in conflict (court decisions in opposite directions and ADI 7.788 pending at the STF) and could not be confirmed in an official source. |
| ANVISA, RDC 46/2009 | Former rule on electronic smoking devices, repealed by RDC 855/2024 (art. 8º). |
| ANVISA, RDC 751/2022 e IN 28/2018 | RDC 751/2022 (device labeling) and the list of authorized supplement claims in IN 28/2018 were not opened in an official source. |
| Decreto 9.579/2018 (regulamento da NBCAL) | Regulation of Lei 11.265/2006. The official page did not open, so its articles were not read. |
| Lei 7.802/1989 | Former pesticide law, still cited by guides. Repealed by Lei 14.785/2023 (art. 65 I). Which articles of its regulation (Decreto 4.074/2002) remain was not confirmed. |
| Lei 14.790/2023, arts. 16 e 17 | Advertising rules for betting (warnings, age limit, ban on claims about winnings). Repealed by MP 1.394/2026 (art. 29 II). If the provisional measure loses effect, they may come back (this list's reading). |
| Portaria SPA/MF 1.231/2024 e Portaria Interministerial 73/2026 | Rules on betting advertising and responsible gambling. The official text did not open, and whether they still have effect after MP 1.394/2026 was not confirmed. |
| CONAR, Anexo X e Guia de Influenciadores | Annex X (betting), the influencer marketing guide and Annexes A, H, I, J and R were not read for this version. Only arts. 27 to 32 and Annexes P and Q were read. |
| CVM, Instruções 400 e 476, Instrução 598 e Deliberação 633 | Former rules still cited by guides. Instructions 400 and 476 were repealed by Res. CVM 160, and Instruction 598 and Deliberation 633 by Res. CVM 20. |
| CDC, art. 54-C inciso I (crédito gratuito) | Guides say art. 54-C forbids advertising free credit or no interest, but inciso I was vetoed (Planalto, read on 2026-12-18). The claim remains subject to the general ban on misleading advertising (art. 37) and to the duty to inform the total effective cost (art. 54-B). |
| CNSP, Resoluções 115/2004, 149/2006 e 179/2007 | Former insurance conduct rules, repealed by Res. CNSP 382/2020 (art. 16). |
| ANS, RN 195/2009 | Cited by guides as an advertising rule, but it deals with classification and contracting of plans and has no occurrence of advertising in the text read. |
| ANS, RN 557/2022 | Cited by guides, but it was not found in an official source, so number, scope and status could not be confirmed. |
| Conselhos profissionais | Rules of professional councils (OAB, CFM, CFO and others) are in the sister repository publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## FAQ

**What is the difference between this list and the professional councils list?**
This list covers products and activities regulated by agencies, laws and
CONAR (medicines, cosmetics, food, alcohol, tobacco, betting, investments,
credit, insurance and health plans). The sister list,
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas),
covers the ethics codes of professional councils (OAB, CFM, CFO and
others). A clinic that sells a cosmetic may need both.

**Is "Not addressed" the same as allowed?**
No. It means the norm does not deal with the topic. The Consumer
Protection Code, CONAR's code and the platform's policies still apply,
and a regulator or court may have its own reading.

**Can a company in these sectors ask customers for Google reviews?**
None of the norms checked forbid it by name, except where all promotion
is forbidden (tobacco, electronic smoking devices and betting). Google
allows asking every customer for an honest review and forbids incentives.
What the company republishes on its site becomes advertising and follows
the sector's rules on claims and testimonials.

**Do these rules apply to the agency or the affiliate that runs the ads?**
The norms bind the advertiser, and several reach whoever promotes the
product: the betting provisional measure holds providers liable, the
insurance rule keeps responsibility with the insurer when the work is
outsourced, and CONAR's code names advertiser and agency.

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- This is not legal advice and does not replace reading the norm or
  asking the regulator or a lawyer.
- Each norm was read in an official source on the check date, except
  where the section says otherwise (RDC 907/2024 article numbers come
  from an unofficial copy, and RDC 855/2024 was read in a copy hosted by a
  state health department).
- Several norms were under review or in court when this list was made:
  Anvisa opened a revision of RDC 96/2008 on 5 August 2026 and an STJ
  panel held parts of it illegal; a 2025 public consultation proposed
  changes to RDC 243/2018 for supplements; MP 1.394/2026 on betting
  depends on conversion into law by 4 March 2027 and is challenged at the
  STF.
- Only articles 27 to 32 and Annexes P and Q of CONAR's code were read.
  Annexes A, H, I, J, R and X and the influencer guide were not.
- Notes are summaries. The article cited in each row is the reference.
- Where a norm is silent, the list says so. Links between a silent topic
  and a nearby rule are marked as this list's reading.
- The list does not cover every regulated sector. Professional councils
  are in the sister list, and sectors such as firearms, telecom, energy
  and education are not in this version.

## Method

1. The norm in force for each sector was searched for and read in an
   official source: Planalto, the regulator's website or norms system, or
   a PDF published by it. CONAR's code was read on CONAR's own site. Blogs
   and agency sites were used only to find norm numbers, never as the
   source of a rule.
2. The laws that the first reading only reached through summaries (Law
   9,294/1996, the Consumer Protection Code, Law 11,265/2006, Law
   6,360/1976 and Decree 8,077/2013) were read in full on Planalto on
   2026-12-18, and the notes were corrected where the full text differed.
3. For each topic, the text of the norm was classified as allowed, with
   conditions, forbidden, not addressed or required, with the article.
4. Anything that could not be opened in an official source was left out
   or written in cautious language, and is listed in
   [Evaluated and left out](#evaluated-and-left-out).
5. The practical SEO notes are the author's reading of the norm for
   websites, ads, Google Business Profile and content.

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/regras.json`](data/regras.json) | Single source of the list: topics, sectors, norms, rules, SEO notes and what was left out, in Portuguese, English and Spanish |
| [`data/regras.csv`](data/regras.csv) | One row per sector and topic, generated from the JSON, for spreadsheets |
| [`data/normas.csv`](data/normas.csv) | One row per norm, with the official link |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON and generates the CSVs and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSVs or the READMEs are out of date.

## Related repositories

Other open source repositories by the same author:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): the sister list for professional councils (OAB, CFM, CFO, CFP and others), with the same table format.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Brazilian business directories for local SEO and NAP citations.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian service businesses: clinics, law, accounting, real estate and more.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): Google Business Profile categories in English, Portuguese and Spanish.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 verifiable checklists for building and running websites, each item linked to primary documentation.

## Contributing

Corrections, new norms, changes published by a regulator and suggestions
of sectors to add are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for
the criteria and the format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). The norms belong to the bodies that
publish them.
