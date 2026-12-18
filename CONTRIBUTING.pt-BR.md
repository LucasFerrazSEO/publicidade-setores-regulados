[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, normas que um
regulador publicou ou revisou e sugestões de setores para incluir são
bem-vindas por
[GitHub Issues](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/issues)
ou pull request.

## Critérios de inclusão

Um setor ou uma regra só entra na lista se tudo isto for verdade:

1. É um **setor regulado no Brasil** cuja publicidade é regida por lei
   federal, por norma de um regulador (ANVISA, CVM, Banco Central, ANS,
   SUSEP, Ministério da Fazenda e afins) ou pelo código de
   autorregulamentação do CONAR. Os conselhos profissionais ficam no
   repositório irmão
   [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).
2. A norma pode ser **lida em fonte oficial**: planalto.gov.br, Diário
   Oficial da União, site do regulador ou site do CONAR.
3. Cada situação se apoia em **um artigo da norma**. Quando a norma é
   omissa, a situação é "Não tratado".

Post de blog, artigo de escritório de advocacia, guia de agência e
material de curso não valem como fonte de regra.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- o setor e o tema;
- a norma, o artigo e o link para o texto oficial;
- o que mudou e desde quando (data de publicação ou de vigência).

## Pull requests

1. Edite só o `data/regras.json`. As tabelas dos READMEs e os CSVs são
   gerados.
2. Use um `id` novo em kebab-case para setor novo. Ids existentes não
   mudam.
3. Escreva cada nota nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que a norma diz, com o artigo. Marque qualquer interpretação
  como leitura desta lista.
- Não prometa posição, citação por IA nem qualquer outro resultado.
- Sem link de afiliado, de agência ou de consultor.
- Esta lista não é consultoria jurídica; as notas não devem soar como se
  fossem.
