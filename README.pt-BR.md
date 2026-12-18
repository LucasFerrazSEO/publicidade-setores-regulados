[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# publicidade-setores-regulados

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml)

Lista curada das **regras de publicidade dos setores regulados no
Brasil** aplicadas a SEO, site, Perfil da Empresa no Google, avaliações
online, conteúdo e anúncios. Para cada setor (código geral do CONAR,
medicamentos, produtos para saúde, cosméticos, alimentos e suplementos,
alimentos infantis, bebidas alcoólicas, tabaco, agrotóxicos, apostas,
investimentos, crédito ao consumidor, seguros e planos de saúde), traz a
norma em vigor com link para o texto oficial, o que ela diz sobre
depoimentos, antes e depois, preço, promessa de resultado, anúncio pago,
avaliações online, conteúdo e advertências obrigatórias, o artigo que
sustenta cada resposta, notas práticas para SEO e a data da conferência.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Isto não é consultoria jurídica.** É um resumo das normas, feito para
> o trabalho de marketing ficar dentro delas. Leia a própria norma antes
> de publicar algo perto de um limite e, na dúvida, consulte o órgão
> regulador ou um advogado.

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada das regras de publicidade dos setores regulados no Brasil, lidas para SEO, site, Perfil da Empresa no Google, avaliações, conteúdo e anúncios |
| Para quem | Profissionais de SEO, agências, redatores e empresas que divulgam produto ou serviço regulado no Brasil |
| Problema que resolve | Saber, antes de uma página, anúncio ou post ir ao ar, o que a norma do setor permite em depoimento, antes e depois, preço, promessa, anúncio pago, avaliações, conteúdo e advertências obrigatórias |
| O que inclui | 14 setores, 8 temas em cada, com situação, artigo e nota em português, inglês e espanhol, as normas em vigor com link oficial, notas práticas de SEO e o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Busca do Google, Google Ads, Perfil da Empresa no Google, avaliações do Google Maps, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitações | Normas mudam, várias estavam em revisão quando esta lista foi feita, e os tribunais as interpretam. Não é consultoria jurídica. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte, que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `anvisa-medicamentos` ou `apostas` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Regras por setor](#regras-por-setor)
- [Como ler a tabela](#como-ler-a-tabela)
- [Normas em vigor](#normas-em-vigor)
- [Regras que valem para todo setor](#regras-que-valem-para-todo-setor)
- [Por onde começar](#por-onde-começar)
- [Setores](#setores)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos dos arquivos](#formatos-dos-arquivos)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Regras por setor

<!-- BEGIN:matrix -->
| Setor | Depoimentos | Antes e depois | Preço e promoção | Promessa de resultado | Anúncio pago e redes | Avaliações online | Site e conteúdo | Advertências obrigatórias |
|---|---|---|---|---|---|---|---|---|
| [CONAR: código geral](#conar-código-geral) | Com condições | Não tratado | Com condições | Com condições | Com condições | Não tratado | Com condições | Obrigatório |
| [ANVISA: medicamentos](#anvisa-medicamentos) | Com condições | Com condições | Com condições | Com condições | Com condições | Não tratado | Com condições | Obrigatório |
| [ANVISA: produtos para saúde](#anvisa-produtos-para-saúde) | Não tratado | Não tratado | Não tratado | Com condições | Com condições | Não tratado | Com condições | Não tratado |
| [ANVISA: cosméticos](#anvisa-cosméticos) | Não tratado | Não tratado | Não tratado | Vedado | Não tratado | Não tratado | Com condições | Não tratado |
| [ANVISA: alimentos e suplementos](#anvisa-alimentos-e-suplementos) | Com condições | Com condições | Não tratado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [NBCAL: alimentos infantis e mamadeiras](#nbcal-alimentos-infantis-e-mamadeiras) | Com condições | Não tratado | Com condições | Não tratado | Com condições | Não tratado | Com condições | Obrigatório |
| [Bebidas alcoólicas](#bebidas-alcoólicas) | Com condições | Não tratado | Com condições | Com condições | Com condições | Não tratado | Com condições | Obrigatório |
| [Tabaco e cigarro eletrônico](#tabaco-e-cigarro-eletrônico) | Vedado | Vedado | Com condições | Vedado | Vedado | Vedado | Com condições | Obrigatório |
| [Agrotóxicos](#agrotóxicos) | Não tratado | Não tratado | Não tratado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [Apostas de quota fixa](#apostas-de-quota-fixa) | Vedado | Não tratado | Vedado | Vedado | Vedado | Vedado | Com condições | Não tratado |
| [CVM: investimentos](#cvm-investimentos) | Não tratado | Não tratado | Não tratado | Vedado | Com condições | Não tratado | Com condições | Obrigatório |
| [Crédito ao consumidor](#crédito-ao-consumidor) | Não tratado | Não tratado | Obrigatório | Vedado | Com condições | Não tratado | Não tratado | Obrigatório |
| [SUSEP: seguros](#susep-seguros) | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Não tratado | Com condições | Não tratado |
| [ANS: planos de saúde](#ans-planos-de-saúde) | Não tratado | Não tratado | Não tratado | Não tratado | Com condições | Não tratado | Com condições | Obrigatório |
<!-- END:matrix -->

## Como ler a tabela

- **Permitido.** A norma permite, dentro dos limites gerais dela.
- **Com condições.** A norma permite só em certas condições, descritas na
  seção do setor.
- **Vedado.** A norma proíbe, pelo nome ou por uma regra que alcança o
  tema. A seção diz qual.
- **Não tratado.** A norma não fala do tema. Isso não é permissão: as
  regras gerais do setor, o Código de Defesa do Consumidor e as políticas
  da plataforma continuam valendo.
- **Obrigatório.** A norma exige na peça publicitária (ou, quando a seção
  diz isso, no rótulo).

Os temas são: depoimentos, imagens de antes e depois, preço e promoção
(inclusive gratuidade, brinde e desconto), promessa ou garantia de
resultado, anúncio pago e redes sociais, avaliações online (Google e
plataformas parecidas), site e conteúdo (blog, artigo, post educativo) e
**advertências obrigatórias**: as frases, avisos e dados que a norma
exige na peça, como a advertência de medicamento, a cláusula de
advertência de bebida, o destaque de alimento infantil ou o custo efetivo
total da oferta de crédito.

**O CONAR é autorregulação.** O CONAR (Conselho Nacional de
Autorregulamentação Publicitária) é entidade privada. O código dele
vincula os associados e é aplicado pelo Conselho de Ética; não é lei e
não tem sanção estatal. Ele está na lista porque alcança todo anúncio, em
qualquer meio, e porque alguns setores (cervejas e vinhos) dependem
principalmente dele. A coluna Tipo na tabela abaixo mostra quais normas
são lei e quais são autorregulação.

Notas marcadas como **leitura desta lista** são interpretação do texto,
não o que a norma diz com todas as letras.

## Normas em vigor

<!-- BEGIN:norms -->
| Setor | Quem regula | Tipo | Normas em vigor | Conferido em |
|---|---|---|---|---|
| CONAR: código geral | CONAR | Autorregulação | [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| ANVISA: medicamentos | ANVISA | Lei e regulamento | [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html); [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html); [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm) | 2026-12-18 |
| ANVISA: produtos para saúde | ANVISA | Lei e regulamento | [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm); [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file) | 2026-12-18 |
| ANVISA: cosméticos | ANVISA | Lei e regulamento | [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances); [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file); [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm) | 2026-12-18 |
| ANVISA: alimentos e suplementos | ANVISA | Lei e regulamento | [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm); [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf); [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf) | 2026-12-18 |
| NBCAL: alimentos infantis e mamadeiras | Ministério da Saúde e ANVISA | Lei e regulamento | [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm) | 2026-12-18 |
| Bebidas alcoólicas | Lei 9.294/1996 e CONAR | Lei e autorregulação | [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| Tabaco e cigarro eletrônico | Lei 9.294/1996 e ANVISA | Lei e regulamento | [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf) | 2026-12-18 |
| Agrotóxicos | Lei 9.294/1996 e MAPA | Lei e regulamento | [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm) | 2026-12-18 |
| Apostas de quota fixa | Presidência e Ministério da Fazenda | Lei e regulamento | [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm); [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm) | 2026-12-18 |
| CVM: investimentos | CVM | Lei e regulamento | [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html); [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html); [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf); [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf) | 2026-12-18 |
| Crédito ao consumidor | Lei 8.078/1990 e CMN | Lei e regulamento | [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm); [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949) | 2026-12-18 |
| SUSEP: seguros | SUSEP e CNSP | Lei e regulamento | [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953) | 2026-12-18 |
| ANS: planos de saúde | ANS | Lei e regulamento | [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5); [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html) | 2026-12-18 |
<!-- END:norms -->

## Regras que valem para todo setor

A norma do setor é uma camada. Estas valem por cima dela, para todo setor
da lista:

- **Avaliações no Google.** A
  [política de conteúdo proibido e restrito do Google Maps](https://support.google.com/contributionpolicy/answer/7400114)
  não permite oferecer incentivo (pagamento, desconto, brinde ou serviço)
  em troca de avaliação, desestimular avaliação negativa nem pedir
  avaliação só a clientes satisfeitos. Pedir a todos os clientes uma
  avaliação sincera está dentro da política do Google; o que a norma do
  setor diz está em cada seção abaixo.
- **Defesa do consumidor.** O Código de Defesa do Consumidor
  ([Lei 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm))
  proíbe a publicidade enganosa e a abusiva em qualquer negócio (art. 37).
  Enganosa inclui a omissão de dado essencial (art. 37 §3º).
- **Dados pessoais.** Foto, depoimento e dado de saúde de cliente são
  dados pessoais pela
  [LGPD (Lei 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm),
  e dado de saúde é dado pessoal sensível. Mesmo quando a norma permite a
  imagem ou o depoimento, o consentimento por escrito continua necessário.
- **Plataformas de anúncio.** O Google Ads e as redes sociais têm
  políticas próprias para conteúdo restrito (saúde, bebida, jogos,
  serviços financeiros e outros), que podem exigir certificação ou
  bloquear o anúncio mesmo onde a lei brasileira permite. Confira a
  política da plataforma para o setor antes de a campanha ir ao ar.

## Por onde começar

1. Ache o setor [na tabela](#regras-por-setor) e abra as normas linkadas
   na seção dele.
2. Confira o que o registro, a notificação ou a autorização do produto
   permite (Anvisa, CVM, SUSEP, ANS) e não escreva nada além disso em
   title, H1, meta description e anúncio.
3. Coloque as advertências e os dados obrigatórios na própria peça:
   página de produto, anúncio, post e oferta do Perfil da Empresa.
   Advertência em outra página não vale para a peça que não a tem.
4. Revise title, H1, meta description e o nome e as postagens do Perfil
   da Empresa: alegação de saúde, preço, promoção e promessa costumam
   aparecer ali primeiro.
5. Confira blocos de depoimento e widgets de avaliação contra as regras
   do setor e o Anexo Q do CONAR.
6. Anote a data em que conferiu a norma. Vários setores tinham revisão,
   processo judicial ou medida provisória em andamento quando esta lista
   foi feita.

## Setores

<!-- BEGIN:sectors -->
### CONAR: código geral

**O que cobre:** Todo anúncio, em qualquer meio, pelo código de autorregulação privada aplicado pelo Conselho de Ética do CONAR. Não é lei e não tem sanção estatal.

**Normas conferidas**

- [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo): o Código Brasileiro de Autorregulamentação Publicitária, lido na página do código no site do CONAR em 2026-12-18 (apresentação verdadeira, identificação publicitária, propaganda comparativa e Anexo Q sobre testemunhais). O número da edição não foi confirmado.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Só depoimentos personalizados e genuínos, ligados à experiência de quem depõe e sempre comprováveis. Modelo sem personalização é licença publicitária e não pode passar por testemunhal. O consumidor aparece com nome e sobrenome verdadeiros quando identificado, empregado ou modelo profissional não se passa por consumidor, e o anunciante precisa de autorização escrita antes de veicular e deve comprovar o testemunhal quando solicitado (Anexo Q, itens 5 e 6). | CBAP art. 27 §9º; Anexo Q |
| Antes e depois | Não tratado | O código não fala de antes e depois pelo nome. Leitura desta lista: imagem de resultado é alegação sobre fato objetivo, então precisa ser comprovável (§1º) e não pode enganar por implicação, omissão, exagero ou ambiguidade (§2º). | CBAP art. 27 §§1º e 2º (leitura) |
| Preço e promoção | Com condições | O anúncio deve ser claro quanto ao preço total, a redução de preço alegada deve ser comprovável com documento do preço anterior, e a oferta a crédito mostra entrada, prestações e taxas. Grátis só quando não houver nenhum custo para o consumidor, com frete, imposto ou despesa esclarecidos. Direto do fabricante, preço de atacado e sem entrada só se comprováveis. | CBAP art. 27 §§3º, 4º e 5º |
| Promessa de resultado | Com condições | Descrições, alegações e comparações sobre fatos ou dados objetivos devem ser comprováveis, e anunciante e agência fornecem a comprovação quando solicitada. Nada de pesquisa ou estatística sem fonte identificável e responsável, e só informação científica pertinente e defensável, clara para leigos. | CBAP art. 27 §§1º, 7º e 8º |
| Anúncio pago e redes | Com condições | O anúncio deve ser claramente distinguido como tal, seja qual for a forma ou o meio, o que alcança post impulsionado e conteúdo de criador. O CONAR publica um guia de publicidade por influenciadores, cujo texto não foi lido nesta versão. | CBAP art. 28 |
| Avaliações online | Não tratado | O código não trata de avaliação online. Leitura desta lista: avaliação de cliente republicada pelo anunciante funciona como testemunhal de consumidor e segue o Anexo Q (identidade real, experiência pessoal, comprovação e autorização). | Anexo Q (leitura) |
| Site e conteúdo | Com condições | Peça jornalística (reportagem, artigo, nota, texto-legenda) veiculada mediante pagamento deve ser identificada para se distinguir das matérias editoriais. Post patrocinado e artigo pago em site de terceiro entram aqui. | CBAP arts. 28 e 30 |
| Advertências obrigatórias | Obrigatório | O item obrigatório em toda peça é a identificação publicitária. As advertências de cada setor (bebida, medicamento, apostas e outros) estão nos anexos, e só os Anexos P e Q foram lidos para esta lista. | CBAP arts. 28 e 30 |

**Na prática, para SEO**

- Guest post pago, artigo patrocinado e post de criador devem ser identificados como publicidade (arts. 28 e 30). Coloque a identificação onde o leitor vê.
- Bloco de depoimentos no site: guarde a autorização escrita e uma forma de comprovar cada depoimento, e nunca use modelo ou funcionário como cliente (Anexo Q).
- Ofertas em anúncio e em postagem do Perfil da Empresa no Google: grátis só sem nenhum custo, e preço riscado precisa de registro do preço anterior (art. 27 §§3º e 4º).
- Estatística em conteúdo e em página de destino precisa de fonte identificável, o que também deixa a página mais fácil de citar (art. 27 §7º).

Conferido em: 2026-12-18.

### ANVISA: medicamentos

**O que cobre:** Propaganda de medicamentos sob prescrição e isentos de prescrição em qualquer meio, feita pela indústria, por farmácias e por quem os divulga.

**Normas conferidas**

- [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html): norma da Anvisa sobre propaganda e promoção comercial de medicamentos, de 17/12/2008, alterada pela RDC 23/2009. Em vigor. A Anvisa abriu processo de revisão em 05/08/2026, e a norma segue valendo durante ele. A 1ª Turma do STJ (REsp 2.035.645, notícia de 26/08/2024) considerou ilegais dispositivos que vão além da lei federal, e a ADI 7.788 no STF discute sua validade.
- [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html): de 20/05/2009, altera artigos da RDC 96/2008 e faz parte do texto consolidado.
- [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): lei federal sobre propaganda de medicamentos e terapias, de 15/07/1996, em vigor. Art. 7º lido na íntegra no Planalto em 2026-12-18.
- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): lei de vigilância sanitária, de 23/09/1976, em vigor. Propaganda só após autorização conforme regulamento, produto sob prescrição restrito a publicações para médicos, dentistas e farmacêuticos, e nada que induza a erro. Lida no Planalto em 2026-12-18.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Em medicamento isento de prescrição, é vedado nome, imagem ou voz de pessoa leiga reconhecível como celebridade que afirme usar ou recomende o medicamento (art. 26 III). Profissional de saúde mostrado como respaldo precisa de nome e número de inscrição no conselho (art. 21). A lei veda depoimento de profissional que não seja legalmente qualificado para fazê-lo (art. 7º §2º). | RDC 96 arts. 21 e 26 III; Lei 9.294 art. 7º §2º |
| Antes e depois | Com condições | Não há vedação literal a antes e depois. Em isento de prescrição, é vedado relacionar o uso a desempenho físico, intelectual, emocional ou sexual ou à beleza, salvo propriedade aprovada, e representar de forma abusiva, enganosa ou assustadora alterações do corpo causadas por doença. A regra sobre imagem de pessoas usando o medicamento (art. 8º III) é um dos pontos que a notícia do STJ aponta como ilegal (leitura desta lista sobre a numeração). | RDC 96 arts. 8º III e XI, 14 e 26 V e VI |
| Preço e promoção | Com condições | Nada de brinde, benefício ou vantagem ao público em geral (art. 5º). Desconto em percentual ou preço promocional exige mostrar também o preço integral (art. 11 §4º). Programa de fidelidade não pode pontuar, trocar ou sortear medicamento (art. 10), e amostra grátis de isento de prescrição é vedada (art. 33 §3º). Lista de preços segue o art. 18. | RDC 96 arts. 5º, 10, 11 §4º, 18 e 33 §3º |
| Promessa de resultado | Com condições | As informações devem ser comprovadas cientificamente (art. 7º), e a lei veda afirmação que não seja passível de comprovação científica (art. 7º §2º). Seguro, eficaz e qualidade só com justificativa extraída de estudo referenciado, e termos absolutos só se reproduzidos fielmente dele. Propaganda de isento de prescrição não pode dizer demonstrado em ensaios clínicos ou comprovado cientificamente, nem sugerir que a consulta ao médico é dispensável. | RDC 96 arts. 7º, 9º III e IV e 26 I e II; Lei 9.294 art. 7º §2º |
| Anúncio pago e redes | Com condições | Medicamento sob prescrição: propaganda só em publicações para profissionais de saúde e, na internet, só em área restrita e cadastrada. Isento de prescrição pode ser anunciado na mídia com advertências. São vedados imperativos como tome, use e experimente (art. 8º VII) e a publicidade não declarada em espaço editorial (art. 4º). A RDC não tem regra específica sobre influenciador. | Lei 9.294 art. 7º caput e §1º; Lei 6.360 art. 58 §1º; RDC 96 arts. 4º, 8º VII, 27 e 29 |
| Avaliações online | Não tratado | A RDC 96 não menciona avaliação online. Leitura desta lista: avaliação republicada pelo anunciante para promover medicamento é propaganda e segue os arts. 3º, 7º, 8º e 26. | n/d |
| Site e conteúdo | Com condições | Propaganda indireta, inclusive citar tratamento para condição específica para promover produto, é vedada (art. 4º), assim como sugerir diagnóstico ao público (art. 8º II). Bula de medicamento sob prescrição publicada em área aberta deve reproduzir a aprovada, sem argumento publicitário. Leitura desta lista: conteúdo educativo sem marca e sem indução de consumo fica fora do conceito de propaganda. | RDC 96 arts. 2º, 4º, 8º II e 29 parágrafo único |
| Advertências obrigatórias | Obrigatório | A lei exige, em toda propaganda de medicamento, advertência de que, a persistirem os sintomas, o médico deverá ser consultado (art. 7º §5º). Peça de isento de prescrição também traz nome comercial, substância ativa, número de registro e a advertência da RDC, e na internet a advertência fica permanente e visível (art. 24 III). A advertência de sedação (art. 17) está entre os pontos que a notícia do STJ aponta como ilegais. | Lei 9.294 art. 7º §5º; RDC 96 arts. 22, 23 e 24 III |

**Na prática, para SEO**

- Site de farmácia ou clínica não deve mostrar nome comercial, preço ou benefício de medicamento sob prescrição em página aberta, anúncio ou Perfil da Empresa (Lei 9.294 art. 7º; RDC 96 arts. 27 e 29).
- Página de produto e anúncio de isento de prescrição levam a advertência do art. 7º §5º da lei e os itens do art. 22 da RDC 96, em bloco visível (art. 24 III).
- Desconto mostra o preço integral ao lado do promocional, e pontos de fidelidade nunca valem para medicamento (RDC 96 arts. 10 e 11 §4º).

Conferido em: 2026-12-18.

### ANVISA: produtos para saúde

**O que cobre:** Propaganda de produtos para saúde (equipamentos, materiais e software como dispositivo médico). Não há norma específica de propaganda da Anvisa para eles, então vale a lei geral.

**Normas conferidas**

- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): lei de vigilância sanitária, em vigor. Propaganda só após autorização conforme regulamento, produto sob prescrição restrito a publicações para médicos, dentistas e farmacêuticos (art. 58 §1º), e nenhuma indicação que induza a erro ou atribua característica que o produto não tem (art. 59). Lida no Planalto em 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): regulamento da Lei 6.360, de 14/08/2013, em vigor. Propaganda e publicidade dos produtos e das marcas, por qualquer meio, ficam sujeitas à vigilância sanitária e à regulamentação específica da Anvisa. Lido no Planalto em 2026-12-18.
- [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file): orientação da Anvisa, não é norma. Toda comunicação do dispositivo deve guardar estrita concordância com as informações apresentadas à Anvisa no registro ou na notificação.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Nenhuma regra de produto para saúde trata de depoimento. O art. 59 da Lei 6.360 (nada que induza a erro) e a concordância com o registro continuam valendo para o que o depoimento diz. | n/d |
| Antes e depois | Não tratado | Sem regra específica. Leitura desta lista: imagem de resultado não pode induzir a erro nem ir além das indicações registradas ou notificadas à Anvisa. | Lei 6.360 art. 59 (leitura) |
| Preço e promoção | Não tratado | Nenhuma regra de preço ou promoção de produto para saúde nos textos lidos. | n/d |
| Promessa de resultado | Com condições | Alegação de eficácia ou desempenho deve corresponder às informações apresentadas à Anvisa. A lei veda atribuir ao produto finalidade ou característica que ele não tem, e a orientação da Anvisa diz que propaganda que contrarie o registro fica sujeita à ação de vigilância. | Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º |
| Anúncio pago e redes | Com condições | A propaganda depende de autorização conforme regulamento (caput). Produto com venda sujeita a prescrição fica restrito a publicações para médicos, dentistas e farmacêuticos (§1º). Quais dispositivos se enquadram como de venda sob prescrição não está definido nos textos lidos. | Lei 6.360 art. 58 caput e §1º |
| Avaliações online | Não tratado | Sem regra específica. Leitura desta lista: avaliação republicada pelo anunciante vira propaganda e segue o art. 59. | n/d |
| Site e conteúdo | Com condições | Conteúdo que descreve finalidade, desempenho ou indicações precisa corresponder ao registro ou à notificação. | Lei 6.360 art. 59; Manual Anvisa 2025 cap. III |
| Advertências obrigatórias | Não tratado | Nenhuma advertência obrigatória em propaganda de dispositivo foi encontrada nos textos lidos. Exigências de rotulagem estão em norma própria da Anvisa, cujo texto não foi aberto. | n/d |

**Na prática, para SEO**

- Antes de escrever a página de um dispositivo, confira finalidade, indicações e classe de risco no registro ou na notificação da Anvisa, e não vá além deles em title, H1, meta description ou anúncio (Lei 6.360 art. 59).
- Melhor, sem risco ou resultado prometido sem respaldo no registro podem ser lidos como propaganda enganosa (Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º).

Conferido em: 2026-12-18.

### ANVISA: cosméticos

**O que cobre:** Produtos de higiene pessoal, cosméticos e perfumes. A norma da Anvisa regula rotulagem e alegações, e a propaganda segue a lei geral.

**Normas conferidas**

- [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances): norma da Anvisa sobre definição, classificação, rotulagem e regularização de produtos de higiene pessoal, cosméticos e perfumes, de 19/09/2024, em vigor, no lugar da RDC 752/2022. O texto oficial integral não abriu; a numeração dos artigos vem de cópia não oficial, e o vínculo entre as duas RDCs foi confirmado pela Anvisa no Voto 78/2026.
- [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file): decisão da Anvisa de 2026 em recurso de rotulagem. Afirma que a vedação a alegação terapêutica da RDC 752/2022 foi mantida na RDC 907/2024 e trata como terapêutica a alegação de alívio de irritação da pele.
- [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): define produto de higiene, perfume e cosmético (cosmético é de uso externo, para proteção ou embelezamento do corpo) e traz as regras de propaganda dos arts. 58 e 59. O art. 58 §2º diz que a propaganda de cosméticos e produtos de higiene seguirá normas específicas em regulamento. Lida no Planalto em 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): propaganda e rotulagem sujeitas à vigilância sanitária e à regulamentação específica da Anvisa. Lido no Planalto em 2026-12-18.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Nenhuma norma de cosméticos lida trata de depoimento. Leitura desta lista: o que o depoimento diz é atribuído ao anunciante, então alegação terapêutica feita pelo cliente cai na mesma vedação. | n/d |
| Antes e depois | Não tratado | Sem regra literal. Leitura desta lista: imagem de resultado que sugira tratamento ou ação além da pele íntegra pode ser lida como alegação terapêutica ou indução a erro (Voto 78/2026). | Lei 6.360 art. 59 (leitura) |
| Preço e promoção | Não tratado | Nenhuma regra de preço ou promoção encontrada para cosméticos. | n/d |
| Promessa de resultado | Vedado | A rotulagem não pode induzir a erro quanto às propriedades do produto nem trazer alegação terapêutica. A Anvisa tratou alívio de irritação da pele como alegação terapêutica (Voto 78/2026). Leitura desta lista: cura, trata e alivia caem na mesma vedação. | RDC 907/2024 art. 12 I e II (numeração não oficial); Lei 6.360 art. 59 |
| Anúncio pago e redes | Não tratado | Sem restrição de meio ou horário nos textos lidos, e nenhuma regra sobre influenciador foi confirmada. A propaganda fica sujeita à vigilância, e estender ao anúncio a vedação de alegação terapêutica da rotulagem é leitura desta lista sobre o art. 59. | Lei 6.360 art. 58; Decreto 8.077 art. 15 §3º |
| Avaliações online | Não tratado | Sem regra específica. Leitura desta lista: avaliação republicada pelo anunciante é propaganda e segue o art. 59. | n/d |
| Site e conteúdo | Com condições | Conteúdo educativo não pode atribuir ao produto ação terapêutica nem propriedade diferente da regularizada. A Anvisa afirma que cosmético atua em pele íntegra e sem finalidade terapêutica. | Lei 6.360 arts. 3º V e 59; Voto 78/2026 |
| Advertências obrigatórias | Não tratado | A rotulagem tem itens obrigatórios próprios (como a lista de ingredientes), mas nenhuma advertência exigida em toda peça de propaganda foi encontrada para cosméticos. | n/d |

**Na prática, para SEO**

- Página de produto, anúncio e Perfil da Empresa devem usar as mesmas alegações do rótulo, com verbos de aparência (hidrata, embeleza) e nunca cura, trata ou alivia (Lei 6.360 arts. 3º V e 59; Voto 78/2026).
- Mirar keyword de doença ou sintoma (tratamento de acne, alívio de dermatite) empurra a página de cosmético para alegação terapêutica. A leitura desta lista é mirar termos de aparência e cuidado.

Conferido em: 2026-12-18.

### ANVISA: alimentos e suplementos

**O que cobre:** Alimentos em geral e suplementos alimentares. As regras de rotulagem valem também para os textos de propaganda de alimentos.

**Normas conferidas**

- [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm): normas básicas sobre alimentos, de 21/10/1969, em vigor com alterações posteriores. As regras de rotulagem valem para textos de propaganda (art. 23), e a fiscalização se estende à publicidade (art. 31).
- [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf): requisitos sanitários dos suplementos alimentares, de 26/07/2018, em vigor. Uma consulta pública de 2025 propôs alterações, sem resultado final confirmado.
- [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf): rotulagem nutricional de alimentos embalados, de 08/10/2020, em vigor, lida na tradução oficial em inglês publicada pela Anvisa.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Não há regra sobre depoimento como categoria. Indicação que induza a erro sobre qualidade ou natureza é vedada também na propaganda, e suplemento não pode afirmar nem sugerir finalidade medicamentosa ou terapêutica. Leitura desta lista: depoimento que diga que tratou ou curou cai nessa vedação. | DL 986 arts. 21 e 23; RDC 243 art. 17 I |
| Antes e depois | Com condições | Nenhum artigo cita antes e depois, mas representação gráfica que implique finalidade terapêutica ou superioridade sobre alimento convencional é vedada para suplemento. Leitura desta lista: antes e depois de emagrecimento é arriscado. | RDC 243 art. 17 I e IV; DL 986 art. 21 |
| Preço e promoção | Não tratado | Os artigos lidos não têm regra de preço ou promoção para alimento em geral. Fórmulas infantis e mamadeiras estão no setor da NBCAL. | n/d |
| Promessa de resultado | Vedado | Superlativo só conforme o padrão de identidade, e indicação de qualidade não prevista é vedada. Alegação de suplemento fica restrita às autorizadas pela Anvisa, sem variação no texto (art. 16 §1º), e a lista das alegações autorizadas não foi lida nesta versão. | DL 986 arts. 20 a 22; RDC 243 arts. 16 e 17 I |
| Anúncio pago e redes | Com condições | As regras de rotulagem valem para textos e matérias de propaganda, e a fiscalização alcança a publicidade. Nenhuma restrição de meio ou horário foi encontrada para alimento em geral. | DL 986 arts. 23 e 31; RDC 243 arts. 16 e 17 |
| Avaliações online | Não tratado | Sem regra sobre avaliação de cliente. Leitura desta lista: republicar avaliação que diga que cura, emagrece ou trata equivale à alegação vedada pelo art. 17 da RDC 243. | n/d |
| Site e conteúdo | Com condições | Conteúdo educativo sobre suplemento não pode sugerir finalidade terapêutica. | RDC 243 art. 17; DL 986 art. 23 |
| Advertências obrigatórias | Obrigatório | A designação Suplemento Alimentar próxima à marca, a rotulagem nutricional e a rotulagem frontal são obrigatórias. São regras de rótulo, e o uso no site é leitura desta lista. | RDC 243 arts. 12 a 15; RDC 429 arts. 18 e 30 |

**Na prática, para SEO**

- Página de suplemento usa só as alegações autorizadas pela Anvisa, palavra por palavra (RDC 243 art. 16 §1º). Confira a lista oficial antes de publicar, porque ela não foi lida nesta versão.
- Trata, cura, previne doença e imagem que sugira remédio caem no art. 17 I da RDC 243, e o art. 23 do DL 986 leva isso à propaganda, inclusive anúncio e Perfil da Empresa.

Conferido em: 2026-12-18.

### NBCAL: alimentos infantis e mamadeiras

**O que cobre:** Alimentos para lactentes e crianças de primeira infância (fórmulas, leites, alimentos de transição e à base de cereais) e mamadeiras, bicos e chupetas.

**Normas conferidas**

- [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm): lei sobre a comercialização de alimentos para lactentes e crianças de primeira infância e produtos correlatos, de 03/01/2006, em vigor. Arts. 1º a 9º, 18 e 19 lidos no Planalto em 2026-12-18. O regulamento (Decreto 9.579/2018) não foi lido.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | Promoção comercial, o que inclui depoimento, é vedada em qualquer meio para fórmula infantil para lactentes, fórmula para recém-nascido de alto risco e mamadeiras, bicos e chupetas (art. 4º). Os demais alimentos abrangidos podem ser promovidos com o destaque obrigatório do art. 5º. Material educativo não pode ter textos, inclusive de profissionais de saúde, que recomendem ou possam induzir o uso de mamadeira, bico, chupeta ou substituto do leite materno. | Lei 11.265 arts. 4º, 5º e 19 §1º |
| Antes e depois | Não tratado | Os artigos lidos não tratam de antes e depois. A vedação geral do art. 4º alcança qualquer promoção dos produtos que ele lista. | n/d |
| Preço e promoção | Com condições | Promoção comercial é toda atividade que vise induzir a compra, então esta lista lê desconto, embalagem promocional e exposição especial dos produtos do art. 4º como vedados. Doação ou venda a preço reduzido a maternidades e instituições de assistência a crianças é proibida (art. 9º). | Lei 11.265 arts. 3º V e XXVII, 4º e 9º |
| Promessa de resultado | Não tratado | Os artigos lidos (1º a 9º, 18 e 19) não tratam de promessa de resultado. Os artigos de rotulagem não foram conferidos nesta versão. | n/d |
| Anúncio pago e redes | Com condições | Vedado em qualquer meio para fórmula infantil para lactentes, fórmula para recém-nascido de alto risco e mamadeiras, bicos e chupetas (art. 4º). Fórmula de seguimento para crianças de primeira infância, leites e alimentos de transição ou à base de cereais podem ser anunciados com o destaque visual ou auditivo do art. 5º. | Lei 11.265 arts. 4º e 5º |
| Avaliações online | Não tratado | Sem regra sobre avaliação. Leitura desta lista: avaliação republicada pelo vendedor para promover produto do art. 4º é promoção comercial. | n/d |
| Site e conteúdo | Com condições | Material educativo sobre alimentação infantil, inclusive em sistema eletrônico de informações, deve explicar os benefícios da amamentação e os demais itens do art. 19, não pode induzir o uso de mamadeira ou substituto e não pode ser produzido nem patrocinado por fabricante, importador, fornecedor ou distribuidor dos produtos abrangidos (art. 19 §2º). Distribuidor inclui o varejo (art. 3º XII). | Lei 11.265 arts. 3º XII e XXIV e 19 |
| Advertências obrigatórias | Obrigatório | A promoção dos alimentos que podem ser promovidos leva o destaque do Ministério da Saúde sobre aleitamento, com o texto exato no art. 5º (um para fórmulas de seguimento e leites, outro para alimentos de transição). Evento patrocinado por essas empresas leva o destaque do art. 8º §2º. | Lei 11.265 arts. 5º e 8º §2º |

**Na prática, para SEO**

- Nada de anúncio pago, oferta no Perfil da Empresa ou página promocional para fórmula infantil, mamadeira, bico e chupeta (art. 4º). A loja pode listá-los, e a leitura desta lista é que preço, catálogo e texto de página de produto pedem checagem jurídica.
- Blog de loja sobre alimentação infantil é material educativo produzido por distribuidor, o que o art. 19 §2º proíbe. A estratégia de conteúdo desses varejistas deve evitar o tema (leitura desta lista).
- Anúncio dos alimentos que podem ser promovidos leva o destaque do art. 5º palavra por palavra, visual ou auditivo conforme o meio.

Conferido em: 2026-12-18.

### Bebidas alcoólicas

**O que cobre:** Bebidas alcoólicas. A lei alcança as bebidas acima de 13 graus Gay-Lussac, e cervejas e vinhos ficam no Anexo P do CONAR.

**Normas conferidas**

- [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): lei federal, em vigor. Para a lei, bebidas alcoólicas são as potáveis com teor alcoólico superior a treze graus Gay Lussac (art. 1º parágrafo único). Lida no Planalto em 2026-12-18.
- [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo): autorregulação do CONAR para cervejas e vinhos, lida na página do código em 2026-12-18. O Anexo A (destilados) e o Anexo T (ices) não foram lidos, nem a resolução com o texto exato da advertência.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Com condições | A lei veda associar o produto a maior êxito ou sexualidade. Pelo Anexo P, crianças e adolescentes não figuram, quem aparece deve ser e parecer maior de 25 anos, e pessoa famosa segue o item 2 do Anexo Q. | Lei 9.294 art. 4º §1º; Anexo P itens 2 e 3 |
| Antes e depois | Não tratado | Sem artigo específico. | n/d |
| Preço e promoção | Com condições | A lei não regula preço. O Anexo P veda apelo imperativo de consumo e oferta exagerada de unidades. | Anexo P item 1 |
| Promessa de resultado | Com condições | Nada de associar a esporte olímpico ou de competição, ao desempenho saudável de qualquer atividade, à condução de veículos ou a maior êxito ou sexualidade. O Anexo P também veda cena que apresente ou sugira a ingestão e associação a êxito social ou sedução. | Lei 9.294 art. 4º §1º; Anexo P item 3 |
| Anúncio pago e redes | Com condições | Bebidas acima de 13 graus Gay-Lussac: propaganda em rádio e TV só entre 21h e 6h, e a lei não fixa horário para a internet. Cervejas e vinhos: anúncio só em programação, publicação ou website dirigidos predominantemente a maiores, e vídeo na internet segue a regra da TV para a advertência. | Lei 9.294 art. 4º caput; Anexo P itens 2 e 4 |
| Avaliações online | Não tratado | Sem artigo específico. | n/d |
| Site e conteúdo | Com condições | Website de marca de cerveja e vinho deve ter dispositivo de acesso seletivo para evitar a navegação por menores. A lei não tem artigo sobre conteúdo editorial. | Anexo P item 2 |
| Advertências obrigatórias | Obrigatório | Anexo P: todo anúncio, em qualquer meio, traz a cláusula de advertência definida em resolução do CONAR, cujo texto exato não foi lido. A lei exige a advertência Evite o Consumo Excessivo de Álcool nos rótulos (art. 4º §2º) e aviso, dentro dos locais de venda, de que dirigir sob influência de álcool é crime (art. 4º-A). | Anexo P item 4; Lei 9.294 arts. 4º §2º e 4º-A |

**Na prática, para SEO**

- Site de marca de cerveja e vinho precisa de verificação de idade (Anexo P item 2). Leitura desta lista: manter indexáveis as páginas que respondem a buscas, com uma verificação que não bloqueie o rastreamento, e conferir como o buscador as vê.
- Bar, restaurante e varejista também estão no Anexo P (item 7), então post e anúncio deles sobre cerveja ou vinho seguem as mesmas regras.
- Texto de site e anúncio não deve ligar a bebida a esporte, direção, desempenho, êxito ou sedução (Lei 9.294 art. 4º §1º; Anexo P item 3).

Conferido em: 2026-12-18.

### Tabaco e cigarro eletrônico

**O que cobre:** Cigarros, charutos, cachimbos e qualquer produto fumígeno, e dispositivos eletrônicos para fumar, cuja propaganda é toda proibida.

**Normas conferidas**

- [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): lei federal, em vigor, art. 3º na redação da Lei 12.546/2011. Lida no Planalto em 2026-12-18.
- [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf): norma da Anvisa de 23/04/2024 que proíbe fabricação, importação, comercialização, distribuição, armazenamento, transporte e propaganda de dispositivos eletrônicos para fumar, em vigor desde 02/05/2024, no lugar da RDC 46/2009. Lida em cópia do texto da Anvisa hospedada por secretaria estadual de saúde, porque o PDF da Anvisa não abriu.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Vedado | A propaganda comercial de produtos fumígenos é vedada em todo o território nacional, salvo a exposição no local de venda. Dispositivo eletrônico para fumar: toda propaganda é proibida. | Lei 9.294 art. 3º caput e §1º VI; RDC 855 arts. 2º VI e 3º |
| Antes e depois | Vedado | A propaganda é vedada, sem exceção para imagem. | Lei 9.294 art. 3º; RDC 855 art. 3º |
| Preço e promoção | Com condições | Cigarro: a única exceção é a exposição no local de venda, com as advertências e a tabela de preços, que inclui o preço mínimo de venda no varejo. Amostra, brinde e venda por via postal são proibidos. Dispositivo eletrônico para fumar: nada é permitido. | Lei 9.294 arts. 3º caput e 3º-A I e II; RDC 855 art. 3º |
| Promessa de resultado | Vedado | Nada de sugerir bem-estar ou saúde, efeito calmante ou estimulante, nem associar a esporte. Para dispositivo eletrônico, alegação sem comprovação científica já é propaganda proibida. | Lei 9.294 art. 3º §1º; RDC 855 art. 2º VI d |
| Anúncio pago e redes | Vedado | É proibida a propaganda por meio eletrônico, inclusive internet, assim como patrocínio de atividade cultural ou esportiva e merchandising. Para dispositivo eletrônico, matéria paga em veículo também é propaganda proibida. | Lei 9.294 art. 3º-A III, V e VII; RDC 855 arts. 2º VI e 3º |
| Avaliações online | Vedado | Para dispositivo eletrônico, qualquer outra forma de comunicação que promova o produto e possa estimular o consumo é propaganda. Leitura desta lista: avaliação publicada para promovê-lo entra nessa definição. | RDC 855 art. 2º VI e (leitura) |
| Site e conteúdo | Com condições | A definição de propaganda não alcança o debate de caráter exclusivamente técnico-científico sobre dispositivo eletrônico. Fora disso, conteúdo que promova o produto é propaganda. | RDC 855 art. 2º §2º |
| Advertências obrigatórias | Obrigatório | Material de propaganda e embalagem levam advertências do Ministério da Saúde com imagens, nas frases que o Ministério estabelece. A embalagem também leva advertência adicional em 30% da parte inferior da face frontal (desde 01/01/2016) e a identificação junto à Anvisa. | Lei 9.294 arts. 3º §§2º a 6º e 3º-B |

**Na prática, para SEO**

- Site com preço, catálogo ou foto de produto fumígeno é propaganda pela internet, que o art. 3º-A III proíbe. A única exceção é a exposição dentro do local de venda.
- Para cigarro eletrônico e vape, catálogo, mostruário e marca em qualquer meio, inclusive digital, são propaganda proibida (RDC 855 art. 2º VI). Leitura desta lista: Perfil da Empresa ou anúncio pago de loja que os vende funciona como divulgação do produto.

Conferido em: 2026-12-18.

### Agrotóxicos

**O que cobre:** Defensivos agrícolas com efeito tóxico para o ser humano, cuja propaganda é restrita a agricultores e pecuaristas.

**Normas conferidas**

- [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): lei federal, em vigor. A propaganda de defensivo agrícola com efeito tóxico deve restringir-se a programas e publicações dirigidas aos agricultores e pecuaristas. Lida no Planalto em 2026-12-18. A Lei 14.785/2023 não menciona a Lei 9.294 nos artigos lidos.
- [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm): lei dos agrotóxicos de 27/12/2023, em vigor, que revogou a Lei 7.802/1989 (art. 65 I). Os artigos lidos não têm capítulo de propaganda comercial, só regras de rótulo e bula.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Sem artigo. | n/d |
| Antes e depois | Não tratado | Sem artigo. | n/d |
| Preço e promoção | Não tratado | Sem artigo. | n/d |
| Promessa de resultado | Vedado | Informação opcional em rótulo e bula não pode induzir a erro sobre natureza, composição, segurança ou eficácia, nem afirmar que o produto é seguro ou não tóxico. É regra de rótulo, e aplicá-la à propaganda é leitura desta lista. | Lei 14.785 art. 43 §2º |
| Anúncio pago e redes | Com condições | A propaganda deve restringir-se a programas e publicações dirigidas aos agricultores e pecuaristas, com completa explicação sobre aplicação e precauções, conforme o Ministério da Agricultura e sem prejuízo das normas de saúde. | Lei 9.294 art. 8º |
| Avaliações online | Não tratado | Sem artigo. | n/d |
| Site e conteúdo | Com condições | Conteúdo promocional segue a restrição de meio do art. 8º. A lei não trata de conteúdo educativo. | Lei 9.294 art. 8º |
| Advertências obrigatórias | Obrigatório | A propaganda deve trazer completa explicação sobre aplicação e precauções (art. 8º), e rótulo e bula têm conteúdo obrigatório. Frase de advertência específica para propaganda não foi confirmada. | Lei 9.294 art. 8º; Lei 14.785 art. 43 |

**Na prática, para SEO**

- Página de produto aberta ou anúncio dirigido ao público geral para defensivo tóxico contraria o art. 8º. Público e meio precisam ser agricultores e pecuaristas.
- Nunca escreva seguro ou não tóxico sobre o produto (Lei 14.785 art. 43 §2º).

Conferido em: 2026-12-18.

### Apostas de quota fixa

**O que cobre:** Apostas de quota fixa (bets). Desde 25/09/2026 uma medida provisória proíbe a exploração, a oferta e a publicidade no Brasil.

**Normas conferidas**

- [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm): medida provisória de 25/09/2026, em vigor com força de lei desde a publicação (art. 30). Proíbe a exploração, a oferta, a intermediação e a publicidade de apostas de quota fixa. Ainda depende de conversão em lei pelo Congresso, com prazo até 04/03/2027, e é questionada em ações diretas de inconstitucionalidade no STF, segundo noticiário não conferido no site do STF. Leitura desta lista: se perder a eficácia, o regime anterior pode voltar.
- [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm): lei das apostas de 29/12/2023, quase toda revogada pela MP 1.394/2026 (art. 29 II), inclusive as regras de publicidade dos arts. 16 e 17. Listada porque guias ainda a citam.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Vedado | É vedada toda ação de comunicação, publicidade, propaganda, marketing e patrocínio de apostas de quota fixa, em qualquer meio, abrangendo todo conteúdo que oferte, promova, divulgue ou facilite o acesso, independentemente do formato ou da remuneração. Leitura desta lista: depoimento cai na vedação geral. | MP 1.394 art. 16 caput e §1º |
| Antes e depois | Não tratado | A medida provisória não trata de antes e depois. A vedação geral do art. 16 alcança qualquer divulgação. | n/d |
| Preço e promoção | Vedado | Bônus, promoção e oferta são marketing de apostas e entram na vedação. As regras anteriores da Lei 14.790 foram revogadas. | MP 1.394 art. 16 |
| Promessa de resultado | Vedado | Toda publicidade é vedada, então qualquer afirmação sobre ganhos também. A vedação específica anterior a afirmações infundadas sobre probabilidades ou ganhos (Lei 14.790 art. 17) foi revogada com a lei. | MP 1.394 art. 16 |
| Anúncio pago e redes | Vedado | Vedado seja qual for a forma de remuneração. A infração é publicidade abusiva pelo Código de Defesa do Consumidor (art. 18 da MP), e provedores respondem se não impedirem a circulação, com multa de até 10% do faturamento do grupo no país (arts. 19 a 22). | MP 1.394 arts. 16 §1º, 18 e 19 a 22 |
| Avaliações online | Vedado | Conteúdo que promova ou facilite o acesso é vedado. Leitura desta lista: isso alcança recomendação e avaliação publicadas de plataformas de apostas. | MP 1.394 art. 16 §1º (leitura) |
| Site e conteúdo | Com condições | Conteúdo editorial que oferte, promova ou facilite o acesso é vedado. Conteúdo publicado antes de 25/09/2026 só escapa quando a publicidade de apostas é acessória a ele (art. 17). Informação neutra não é tratada (leitura desta lista). | MP 1.394 arts. 16 §1º e 17 |
| Advertências obrigatórias | Não tratado | As advertências, a vedação a menores e o aviso de classificação indicativa da Lei 14.790 foram revogados com ela. O regime novo não tem exigência de advertência porque a própria publicidade é vedada. | n/d |

**Na prática, para SEO**

- Site de afiliado, comparador e página de bônus dirigidos ao público brasileiro caem na vedação do art. 16 §1º, seja qual for o modelo de remuneração.
- Anúncio, post de criador e patrocínio são vedados (art. 16), e a plataforma que os veicula também responde (arts. 19 a 22).
- O regime depende de medida provisória em análise no Congresso e no STF. Confira a situação antes de qualquer decisão sobre conteúdo antigo.

Conferido em: 2026-12-18.

### CVM: investimentos

**O que cobre:** Ofertas públicas de valores mobiliários, fundos de investimento, analistas e consultores de valores mobiliários.

**Normas conferidas**

- [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html): ofertas públicas de distribuição de valores mobiliários, de 13/07/2022, em vigor com alterações posteriores. Os arts. 10 a 12 tratam da publicidade da oferta.
- [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html): atividade de analista de valores mobiliários, de 25/02/2021, em vigor com alterações posteriores.
- [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf): atividade de consultoria de valores mobiliários (orientação e recomendação individualizadas), de 25/02/2021, em vigor com alterações posteriores.
- [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf): fundos de investimento, de 23/12/2022, em vigor com alterações posteriores. Os arts. 47 e 54 a 60 da parte geral tratam de material de divulgação. Os anexos por tipo de fundo não foram lidos um a um.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | As quatro resoluções lidas não tratam de depoimento. Recomendação de investimento cai nas regras de analista e consultor (veja Site e conteúdo). | n/d |
| Antes e depois | Não tratado | Sem regra sobre antes e depois. Rentabilidade passada está em Advertências obrigatórias. | n/d |
| Preço e promoção | Não tratado | Nenhuma regra sobre promoção, brinde, sorteio ou desconto nos textos lidos. Taxas só são exigidas quando a peça cita rentabilidade (Res. 175 art. 56). | n/d |
| Promessa de resultado | Vedado | A comunicação não pode conter promessa de rentabilidade futura nem assegurar ou sugerir garantia de resultado ou isenção de risco. A linguagem não pode omitir riscos nem induzir a erro. | Res. 20 art. 14 §1º; Res. 19 art. 12 §1º; Res. 175 art. 47 §2º; Res. 160 art. 12 §2º IV |
| Anúncio pago e redes | Com condições | Antes do período de oferta, quem participa deve abster-se de publicidade, com exceções (art. 11). Depois do início, material publicitário é permitido com identificação do remetente e linguagem serena e moderada (art. 12). As regras de analista valem para internet, aplicativos e mensagens eletrônicas (Res. 20 art. 14 §2º). | Res. 160 arts. 11 e 12; Res. 20 art. 14 §2º; Res. 175 art. 54 |
| Avaliações online | Não tratado | Nenhuma das quatro resoluções trata de avaliação online de cliente. | n/d |
| Site e conteúdo | Com condições | Texto, vídeo ou apresentação que analisa valor mobiliário ou emissor determinado e possa influenciar decisão de investimento é relatório de análise, atividade privativa de analista credenciado. Orientação individualizada é privativa de consultor autorizado. Leitura desta lista: conteúdo educativo geral, sem indicar valor mobiliário específico, fica fora dessas definições. | Res. 20 arts. 1º e 2º; Res. 19 arts. 1º e 2º; Res. 160 art. 12 II |
| Advertências obrigatórias | Obrigatório | Material de fundo: identificado como material de divulgação, com alerta de risco e referência ao regulamento (art. 54). Citar rentabilidade exige os dados do art. 56 e comparação com índice de mercado (art. 57), e rentabilidade passada exige a advertência de que ela não garante resultado futuro e de que fundos não têm garantia do administrador, gestor, seguro nem FGC (art. 59). | Res. 175 arts. 54, 55, 56, 57 e 59; Res. 160 art. 12 §1º |

**Na prática, para SEO**

- Página ou post que cita rentabilidade de fundo traz, no mesmo material, a advertência do art. 59 e os dados do art. 56. Rentabilidade garantida e sem risco são vedados (Res. 175 art. 47 §2º).
- Artigo e vídeo que analisam ação ou emissor específico são relatório de análise (Res. 20 art. 1º). Mantenha o blog em educação geral, salvo se um analista credenciado assinar.

Conferido em: 2026-12-18.

### Crédito ao consumidor

**O que cobre:** Oferta de crédito, financiamento e venda a prazo ao consumidor, por instituições financeiras, varejistas e intermediários.

**Normas conferidas**

- [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm): Código de Defesa do Consumidor, de 11/09/1990, em vigor. Os arts. 54-A a 54-G foram incluídos pela Lei 14.181/2021 (superendividamento). Arts. 37, 52, 54-B e 54-C lidos no Planalto em 2026-12-18.
- [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949): princípios do relacionamento das instituições financeiras com clientes, de 30/09/2021, em vigor, alterada pela Res. CMN 5.117/2024. Só o art. 7º foi lido.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Sem regra específica. Vale a vedação geral à publicidade enganosa (CDC art. 37). | n/d |
| Antes e depois | Não tratado | Sem regra específica. | n/d |
| Preço e promoção | Obrigatório | Antes da contratação: preço em moeda nacional, juros de mora e taxa efetiva anual, acréscimos legais, número e periodicidade das prestações e soma total a pagar (art. 52). No momento da oferta: custo efetivo total, taxa efetiva mensal e encargos de atraso, montante das prestações e validade da oferta de no mínimo 2 dias, nome e endereço do fornecedor e o direito à liquidação antecipada (art. 54-B). A própria oferta deve indicar, no mínimo, o custo efetivo total, o agente financiador e a soma total a pagar, com e sem financiamento (§3º). | CDC arts. 52 e 54-B I a V e §3º |
| Promessa de resultado | Vedado | Em qualquer oferta de crédito, publicitária ou não, é vedado indicar, expressa ou implicitamente, que a operação poderá ser concluída sem consulta a serviços de proteção ao crédito ou sem avaliação da situação financeira do consumidor, e ocultar ou dificultar a compreensão dos ônus e riscos. | CDC art. 54-C II e III |
| Anúncio pago e redes | Com condições | As vedações do art. 54-C valem para a oferta publicitária, e é vedado assediar ou pressionar o consumidor a contratar, principalmente idoso, analfabeto, doente ou em vulnerabilidade agravada ou quando houver prêmio. As instituições devem manter oferta e publicidade consistentes com a política de relacionamento (CMN 4.949 art. 7º). | CDC art. 54-C caput e IV; Res. CMN 4.949 art. 7º |
| Avaliações online | Não tratado | Sem regra específica. | n/d |
| Site e conteúdo | Não tratado | Sem regra sobre conteúdo editorial de crédito. Quando o texto é publicidade, vale a vedação à publicidade enganosa (CDC art. 37 §1º). | n/d |
| Advertências obrigatórias | Obrigatório | As informações mínimas da oferta, listadas em Preço e promoção, funcionam como a advertência obrigatória de todo anúncio de crédito. | CDC arts. 52 e 54-B §3º |

**Na prática, para SEO**

- Página ou anúncio que destaca taxa ou parcela mostra, na mesma oferta, o custo efetivo total, o agente financiador e a soma total com e sem financiamento (art. 54-B §3º).
- Keyword e texto de anúncio como sem consulta ao SPC ou sem análise de crédito são vedados pelo art. 54-C II, em qualquer oferta.
- Leitura desta lista: chamada de urgência dirigida a idoso ou público vulnerável esbarra no art. 54-C IV.

Conferido em: 2026-12-18.

### SUSEP: seguros

**O que cobre:** Seguradoras, capitalização, previdência aberta e intermediários, pelas regras de conduta no relacionamento com o cliente.

**Normas conferidas**

- [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953): princípios de conduta no relacionamento com o cliente, de 04/03/2020, com vigência a partir de 01/07/2020. Foi lido o texto original. Alterações posteriores não foram confirmadas, e é norma de conduta, não norma específica de publicidade do corretor.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Sem regra específica. | n/d |
| Antes e depois | Não tratado | Sem regra específica. | n/d |
| Preço e promoção | Não tratado | A resolução não trata de preço, promoção ou sorteio. Outras normas sobre capitalização e sorteio não foram verificadas. | n/d |
| Promessa de resultado | Não tratado | Sem vedação literal. Vale o dever de oferta clara que minimize a má compreensão, e promessa de cobertura enganosa cai na vedação geral à publicidade enganosa (CDC art. 37), na leitura desta lista. | Res. 382 art. 3º §1º V (leitura) |
| Anúncio pago e redes | Com condições | Oferta, promoção e divulgação devem ser claras e adequadas, com práticas que minimizem a má compreensão. Os entes mantêm rotinas consistentes de publicidade, e o cliente oculto pode testar a promoção e a divulgação, de forma presencial ou remota. | Res. 382 arts. 3º §1º V, 7º III e 9º |
| Avaliações online | Não tratado | Sem regra específica. | n/d |
| Site e conteúdo | Com condições | A informação contratual deve ser clara, tempestiva e apropriada, e a divulgação clara e adequada. | Res. 382 art. 3º §1º V e VI |
| Advertências obrigatórias | Não tratado | A resolução não impõe advertência nem número de registro em toda peça. Se o registro do corretor na SUSEP precisa aparecer no anúncio não foi confirmado. | n/d |

**Na prática, para SEO**

- Página e anúncio de seguradora e corretor precisam bater com o que é vendido, porque o cliente oculto pode testá-los remotamente (Res. 382 arts. 3º §1º V e 9º).
- A responsabilidade pela publicidade permanece com o ente mesmo quando terceirizada (art. 3º §3º), o que alcança agência, afiliado e página de comparação que divulguem em nome dele.

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/segmentos/marketing-digital-para-corretores-de-seguros/>

### ANS: planos de saúde

**O que cobre:** Material publicitário institucional das operadoras de planos de saúde.

**Normas conferidas**

- [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5): material publicitário institucional das operadoras, de 05/11/2002 pelo texto da ANS (a Portaria ANS 18/2023 lista 15/11/2002). Sem marca de revogação, listada como vigente pela Portaria ANS 18/2023. Situação depois de outubro de 2023 não confirmada.
- [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html): penalidades por infrações à legislação dos planos de saúde, de 30/03/2006. Texto sem marca de revogação; vigência atual não confirmada.

| Tema | Situação | O que a norma diz | Referência |
|---|---|---|---|
| Depoimentos | Não tratado | Nenhuma norma da ANS lida trata de depoimento. | n/d |
| Antes e depois | Não tratado | Sem regra. | n/d |
| Preço e promoção | Não tratado | A RN 16 não trata de preço ou promoção. | n/d |
| Promessa de resultado | Não tratado | Nenhuma norma da ANS lida sobre promessa de resultado. Leitura desta lista: cobertura não pode ser prometida além do contrato, pela vedação geral à publicidade enganosa (CDC art. 37). | n/d |
| Anúncio pago e redes | Com condições | A exigência de registro vale para material institucional como mala direta, folheto, anúncio impresso, pôster e painel. Mídia digital não está listada. Leitura desta lista: a lista é exemplificativa, então pode alcançar anúncio digital. | RN 16 art. 1º e parágrafo único |
| Avaliações online | Não tratado | Sem regra. | n/d |
| Site e conteúdo | Com condições | Operadora que tem página na internet deve incluir link para a página da ANS. | RN 16 art. 2º |
| Advertências obrigatórias | Obrigatório | Material publicitário institucional traz o número de registro da operadora na ANS, no modelo do anexo. Descumprir as regras de identificação, inclusive as de material publicitário institucional, é infração com advertência e multa de R$ 10.000,00 (RN 124 art. 29). | RN 16 arts. 1º e 2º; RN 124 art. 29 |

**Na prática, para SEO**

- Coloque o número de registro na ANS no rodapé do site, nas páginas de plano e nos anúncios, e inclua link para o site da ANS (RN 16 arts. 1º e 2º).
- A RN 16 se dirige às operadoras. A extensão a corretoras e agências que vendem planos não foi confirmada, então a leitura desta lista é aplicá-la quando a peça mostra a marca da operadora.

Conferido em: 2026-12-18.
<!-- END:sectors -->

## Avaliados e deixados de fora

Normas pesquisadas que não entraram na lista, normas que guias ainda
citam mas que foram revogadas, e partes de uma norma que não puderam ser
confirmadas em fonte oficial, com o motivo.

<!-- BEGIN:excluded -->
| Norma | Por que ficou de fora |
|---|---|
| ANVISA, RDC 752/2022 | Antiga norma de rotulagem de cosméticos, ainda citada em guias. Revogada pela RDC 907/2024, como a Anvisa confirma no Voto 78/2026. |
| ANVISA, RDC 24/2010 | Publicidade de alimentos com alto teor de açúcar, gordura saturada, gordura trans e sódio. A vigência efetiva é conflitante (decisões judiciais em sentidos opostos e ADI 7.788 pendente no STF) e não pôde ser confirmada em fonte oficial. |
| ANVISA, RDC 46/2009 | Antiga norma sobre dispositivos eletrônicos para fumar, revogada pela RDC 855/2024 (art. 8º). |
| ANVISA, RDC 751/2022 e IN 28/2018 | A RDC 751/2022 (rotulagem de dispositivos) e a lista de alegações autorizadas de suplementos da IN 28/2018 não foram abertas em fonte oficial. |
| Decreto 9.579/2018 (regulamento da NBCAL) | Regulamento da Lei 11.265/2006. A página oficial não abriu, então os artigos não foram lidos. |
| Lei 7.802/1989 | Antiga lei dos agrotóxicos, ainda citada em guias. Revogada pela Lei 14.785/2023 (art. 65 I). Quais artigos do regulamento dela (Decreto 4.074/2002) subsistem não foi confirmado. |
| Lei 14.790/2023, arts. 16 e 17 | Regras de publicidade de apostas (advertência, vedação a menores, proibição de afirmação sobre ganhos). Revogadas pela MP 1.394/2026 (art. 29 II). Se a medida provisória perder a eficácia, podem voltar (leitura desta lista). |
| Portaria SPA/MF 1.231/2024 e Portaria Interministerial 73/2026 | Regras sobre publicidade de apostas e jogo responsável. O texto oficial não abriu, e se ainda têm eficácia depois da MP 1.394/2026 não foi confirmado. |
| CONAR, Anexo X e Guia de Influenciadores | O Anexo X (apostas), o guia de publicidade por influenciadores e os Anexos A, H, I, J e R não foram lidos nesta versão. Só os arts. 27 a 32 e os Anexos P e Q foram lidos. |
| CVM, Instruções 400 e 476, Instrução 598 e Deliberação 633 | Normas antigas ainda citadas em guias. As Instruções 400 e 476 foram revogadas pela Res. CVM 160, e a Instrução 598 e a Deliberação 633 pela Res. CVM 20. |
| CDC, art. 54-C inciso I (crédito gratuito) | Guias dizem que o art. 54-C veda anunciar crédito gratuito ou sem juros, mas o inciso I foi vetado (Planalto, lido em 2026-12-18). A alegação continua sujeita à vedação geral à publicidade enganosa (art. 37) e ao dever de informar o custo efetivo total (art. 54-B). |
| CNSP, Resoluções 115/2004, 149/2006 e 179/2007 | Antigas normas de conduta de seguros, revogadas pela Res. CNSP 382/2020 (art. 16). |
| ANS, RN 195/2009 | Citada em guias como norma de publicidade, mas trata de classificação e contratação de planos e não tem nenhuma ocorrência de publicidade ou propaganda no texto lido. |
| ANS, RN 557/2022 | Citada em guias, mas não foi localizada em fonte oficial, então número, escopo e vigência não puderam ser confirmados. |
| Conselhos profissionais | As regras dos conselhos profissionais (OAB, CFM, CFO e outros) estão no repositório irmão publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## Perguntas frequentes

**Qual a diferença entre esta lista e a dos conselhos profissionais?**
Esta lista cobre produtos e atividades regulados por agências, leis e
pelo CONAR (medicamentos, cosméticos, alimentos, bebidas, tabaco,
apostas, investimentos, crédito, seguros e planos de saúde). A lista
irmã,
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas),
cobre os códigos de ética dos conselhos profissionais (OAB, CFM, CFO e
outros). Uma clínica que vende cosmético pode precisar das duas.

**"Não tratado" é o mesmo que permitido?**
Não. Quer dizer que a norma não fala do tema. O Código de Defesa do
Consumidor, o código do CONAR e as políticas da plataforma continuam
valendo, e o órgão regulador ou um tribunal pode ter leitura própria.

**Empresa desses setores pode pedir avaliação no Google aos clientes?**
Nenhuma das normas conferidas proíbe pelo nome, salvo onde toda promoção
é vedada (tabaco, dispositivos eletrônicos para fumar e apostas). O
Google permite pedir a todos os clientes uma avaliação sincera e proíbe
incentivo. O que a empresa republica no site vira publicidade e segue as
regras do setor sobre alegação e depoimento.

**Essas regras valem para a agência ou o afiliado que faz os anúncios?**
As normas obrigam o anunciante, e várias alcançam quem divulga o produto:
a medida provisória das apostas responsabiliza os provedores, a norma de
seguros mantém a responsabilidade com a seguradora quando o trabalho é
terceirizado, e o código do CONAR cita anunciante e agência.

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que cite a fonte (CC BY 4.0).

## Limitações

- Isto não é consultoria jurídica e não substitui a leitura da norma nem
  a consulta ao órgão regulador ou a um advogado.
- Cada norma foi lida em fonte oficial na data da conferência, salvo
  quando a seção diz o contrário (a numeração dos artigos da RDC
  907/2024 vem de cópia não oficial, e a RDC 855/2024 foi lida em cópia
  hospedada por secretaria estadual de saúde).
- Várias normas estavam em revisão ou na Justiça quando esta lista foi
  feita: a Anvisa abriu a revisão da RDC 96/2008 em 05/08/2026 e uma
  turma do STJ considerou partes dela ilegais; uma consulta pública de
  2025 propôs alterar a RDC 243/2018 dos suplementos; a MP 1.394/2026 das
  apostas depende de conversão em lei até 04/03/2027 e é questionada no
  STF.
- Do código do CONAR, só os artigos 27 a 32 e os Anexos P e Q foram
  lidos. Os Anexos A, H, I, J, R e X e o guia de influenciadores não.
- As notas são resumos. O artigo citado em cada linha é a referência.
- Quando a norma é omissa, a lista diz isso. A ligação entre um tema
  omisso e uma regra vizinha vem marcada como leitura desta lista.
- A lista não cobre todo setor regulado. Os conselhos profissionais estão
  na lista irmã, e setores como armas, telecomunicações, energia e
  educação não estão nesta versão.

## Método

1. A norma em vigor de cada setor foi procurada e lida em fonte oficial:
   Planalto, site ou sistema de normas do órgão regulador, ou PDF
   publicado por ele. O código do CONAR foi lido no site do próprio
   CONAR. Blogs e sites de agência serviram só para achar o número da
   norma, nunca como fonte da regra.
2. As leis que a primeira leitura só alcançou por resumo (Lei 9.294/1996,
   Código de Defesa do Consumidor, Lei 11.265/2006, Lei 6.360/1976 e
   Decreto 8.077/2013) foram lidas na íntegra no Planalto em 2026-12-18,
   e as notas foram corrigidas onde o texto integral era diferente.
3. Em cada tema, o texto da norma foi classificado como permitido, com
   condições, vedado, não tratado ou obrigatório, com o artigo.
4. O que não pôde ser aberto em fonte oficial ficou de fora ou foi
   escrito em linguagem cautelosa, e aparece em
   [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora).
5. As notas práticas de SEO são a leitura do autor sobre a norma aplicada
   a site, anúncio, Perfil da Empresa e conteúdo.

Última conferência: 2026-12-18.

## Formatos dos arquivos

| Arquivo | O que contém |
|---|---|
| [`data/regras.json`](data/regras.json) | Fonte única da lista: temas, setores, normas, regras, notas de SEO e o que ficou de fora, em português, inglês e espanhol |
| [`data/regras.csv`](data/regras.csv) | Uma linha por setor e tema, gerada do JSON, para planilha |
| [`data/normas.csv`](data/normas.csv) | Uma linha por norma, com o link oficial |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera os CSVs e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e
pull request, e falha se os CSVs ou os READMEs estiverem desatualizados.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): a lista irmã para os conselhos profissionais (OAB, CFM, CFO, CFP e outros), no mesmo formato de tabela.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios brasileiros para SEO local e citações de NAP.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para empresas de serviço brasileiras: clínicas, advocacia, contabilidade, imobiliárias e mais.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorias do Perfil da Empresa no Google em inglês, português e espanhol.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, cada item com fonte primária.

## Como contribuir

Correções, normas novas, mudanças publicadas por um órgão regulador e
sugestões de setores para incluir são bem-vindas. Veja
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) para os critérios e o
formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob a licença
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). As normas pertencem aos órgãos que as
publicam.
