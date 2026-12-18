[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# publicidade-setores-regulados

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/publicidade-setores-regulados/actions/workflows/validate.yml)

Lista curada de las **reglas de publicidad de los sectores regulados en
Brasil** aplicadas al SEO, al sitio web, al Perfil de Empresa de Google,
a las reseñas en línea, al contenido y a los anuncios. Para cada sector
(código general del CONAR, medicamentos, productos para la salud,
cosméticos, alimentos y suplementos, alimentos infantiles, bebidas
alcohólicas, tabaco, agrotóxicos, apuestas, inversiones, crédito al
consumidor, seguros y planes de salud) trae la norma vigente con enlace
al texto oficial, lo que dice sobre testimonios, antes y después,
precios, promesa de resultados, anuncios pagos, reseñas en línea,
contenido y advertencias obligatorias, el artículo que respalda cada
respuesta, notas prácticas de SEO y la fecha de la verificación.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

> **Esto no es asesoría jurídica.** Es un resumen de las normas, hecho
> para que el trabajo de marketing se mantenga dentro de ellas. Lea la
> norma antes de publicar algo cerca de un límite y, ante la duda,
> consulte al organismo regulador o a un abogado.

## De un vistazo

| | |
|---|---|
| Qué es | Lista curada de las reglas de publicidad de los sectores regulados en Brasil, leídas para SEO, sitio web, Perfil de Empresa de Google, reseñas, contenido y anuncios |
| Para quién | Profesionales de SEO, agencias, redactores y empresas que promocionan un producto o servicio regulado en Brasil |
| Problema que resuelve | Saber, antes de publicar una página, un anuncio o un post, qué permite la norma del sector en testimonios, antes y después, precios, promesas, anuncios pagos, reseñas, contenido y advertencias obligatorias |
| Qué incluye | 14 sectores, 8 temas en cada uno, con situación, artículo y nota en portugués, inglés y español, las normas vigentes con enlace oficial, notas prácticas de SEO y el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Búsqueda de Google, Google Ads, Perfil de Empresa de Google, reseñas de Google Maps, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitaciones | Las normas cambian, varias estaban en revisión cuando se hizo esta lista, y los tribunales las interpretan. No es asesoría jurídica. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `anvisa-medicamentos` o `apostas` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Reglas por sector](#reglas-por-sector)
- [Cómo leer la tabla](#cómo-leer-la-tabla)
- [Normas vigentes](#normas-vigentes)
- [Reglas que valen para todo sector](#reglas-que-valen-para-todo-sector)
- [Por dónde empezar](#por-dónde-empezar)
- [Sectores](#sectores)
- [Evaluados y dejados fuera](#evaluados-y-dejados-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de los archivos](#formatos-de-los-archivos)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Reglas por sector

<!-- BEGIN:matrix -->
| Sector | Testimonios | Antes y después | Precio y promociones | Promesa de resultados | Anuncios pagos y redes | Reseñas en línea | Sitio y contenido | Advertencias obligatorias |
|---|---|---|---|---|---|---|---|---|
| [CONAR: código general](#conar-código-general) | Con condiciones | No tratado | Con condiciones | Con condiciones | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [ANVISA: medicamentos](#anvisa-medicamentos) | Con condiciones | Con condiciones | Con condiciones | Con condiciones | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [ANVISA: productos para la salud](#anvisa-productos-para-la-salud) | No tratado | No tratado | No tratado | Con condiciones | Con condiciones | No tratado | Con condiciones | No tratado |
| [ANVISA: cosméticos](#anvisa-cosméticos) | No tratado | No tratado | No tratado | Prohibido | No tratado | No tratado | Con condiciones | No tratado |
| [ANVISA: alimentos y suplementos](#anvisa-alimentos-y-suplementos) | Con condiciones | Con condiciones | No tratado | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [NBCAL: alimentos infantiles y biberones](#nbcal-alimentos-infantiles-y-biberones) | Con condiciones | No tratado | Con condiciones | No tratado | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [Bebidas alcohólicas](#bebidas-alcohólicas) | Con condiciones | No tratado | Con condiciones | Con condiciones | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [Tabaco y cigarrillo electrónico](#tabaco-y-cigarrillo-electrónico) | Prohibido | Prohibido | Con condiciones | Prohibido | Prohibido | Prohibido | Con condiciones | Obligatorio |
| [Agrotóxicos](#agrotóxicos) | No tratado | No tratado | No tratado | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [Apuestas de cuota fija](#apuestas-de-cuota-fija) | Prohibido | No tratado | Prohibido | Prohibido | Prohibido | Prohibido | Con condiciones | No tratado |
| [CVM: inversiones](#cvm-inversiones) | No tratado | No tratado | No tratado | Prohibido | Con condiciones | No tratado | Con condiciones | Obligatorio |
| [Crédito al consumidor](#crédito-al-consumidor) | No tratado | No tratado | Obligatorio | Prohibido | Con condiciones | No tratado | No tratado | Obligatorio |
| [SUSEP: seguros](#susep-seguros) | No tratado | No tratado | No tratado | No tratado | Con condiciones | No tratado | Con condiciones | No tratado |
| [ANS: planes de salud](#ans-planes-de-salud) | No tratado | No tratado | No tratado | No tratado | Con condiciones | No tratado | Con condiciones | Obligatorio |
<!-- END:matrix -->

## Cómo leer la tabla

- **Permitido.** La norma lo permite, dentro de sus límites generales.
- **Con condiciones.** La norma lo permite solo bajo ciertas condiciones,
  descritas en la sección del sector.
- **Prohibido.** La norma lo prohíbe, por su nombre o mediante una regla
  que lo alcanza. La sección dice cuál.
- **No tratado.** La norma no habla del tema. Eso no es un permiso: las
  reglas generales del sector, el Código de Defensa del Consumidor y las
  políticas de la plataforma siguen vigentes.
- **Obligatorio.** La norma lo exige en la pieza publicitaria (o, cuando
  la sección lo dice, en el rótulo).

Los temas son: testimonios, imágenes de antes y después, precio y
promociones (incluidos la gratuidad, los regalos y los descuentos),
promesa o garantía de resultados, anuncios pagos y redes sociales,
reseñas en línea (Google y plataformas similares), sitio y contenido
(blog, artículos, publicaciones educativas) y **advertencias
obligatorias**: las frases, avisos y datos que la norma exige en la
pieza, como la advertencia de medicamentos, la cláusula de advertencia
de bebidas, el aviso de alimentos infantiles o el costo efectivo total
de una oferta de crédito.

**El CONAR es autorregulación.** El CONAR (Conselho Nacional de
Autorregulamentação Publicitária) es una entidad privada. Su código
vincula a sus asociados y lo aplica su Consejo de Ética; no es ley y no
tiene sanción estatal. Está en la lista porque alcanza a todo anuncio, en
cualquier medio, y porque algunos sectores (cervezas y vinos) dependen
principalmente de él. La columna Tipo de la tabla de abajo muestra qué
normas son ley y cuáles son autorregulación.

Las notas marcadas como **lectura de esta lista** son una interpretación
del texto, no lo que la norma dice textualmente.

## Normas vigentes

<!-- BEGIN:norms -->
| Sector | Quién regula | Tipo | Normas vigentes | Verificado el |
|---|---|---|---|---|
| CONAR: código general | CONAR | Autorregulación | [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| ANVISA: medicamentos | ANVISA | Ley y reglamento | [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html); [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html); [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm) | 2026-12-18 |
| ANVISA: productos para la salud | ANVISA | Ley y reglamento | [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm); [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file) | 2026-12-18 |
| ANVISA: cosméticos | ANVISA | Ley y reglamento | [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances); [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file); [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm); [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm) | 2026-12-18 |
| ANVISA: alimentos y suplementos | ANVISA | Ley y reglamento | [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm); [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf); [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf) | 2026-12-18 |
| NBCAL: alimentos infantiles y biberones | Ministério da Saúde e ANVISA | Ley y reglamento | [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm) | 2026-12-18 |
| Bebidas alcohólicas | Lei 9.294/1996 e CONAR | Ley y autorregulación | [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo) | 2026-12-18 |
| Tabaco y cigarrillo electrónico | Lei 9.294/1996 e ANVISA | Ley y reglamento | [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf) | 2026-12-18 |
| Agrotóxicos | Lei 9.294/1996 e MAPA | Ley y reglamento | [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm); [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm) | 2026-12-18 |
| Apuestas de cuota fija | Presidência e Ministério da Fazenda | Ley y reglamento | [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm); [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm) | 2026-12-18 |
| CVM: inversiones | CVM | Ley y reglamento | [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html); [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html); [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf); [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf) | 2026-12-18 |
| Crédito al consumidor | Lei 8.078/1990 e CMN | Ley y reglamento | [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm); [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949) | 2026-12-18 |
| SUSEP: seguros | SUSEP e CNSP | Ley y reglamento | [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953) | 2026-12-18 |
| ANS: planes de salud | ANS | Ley y reglamento | [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5); [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html) | 2026-12-18 |
<!-- END:norms -->

## Reglas que valen para todo sector

La norma del sector es una capa. Estas valen además de ella, para todo
sector de la lista:

- **Reseñas de Google.** La
  [política de contenido prohibido y restringido de Google Maps](https://support.google.com/contributionpolicy/answer/7400114)
  no permite ofrecer incentivos (pago, descuentos, regalos o servicios) a
  cambio de una reseña, desalentar las reseñas negativas ni pedirlas solo
  a los clientes satisfechos. Pedir a todos los clientes una reseña
  honesta está dentro de la política de Google; lo que dice la norma del
  sector está en cada sección.
- **Defensa del consumidor.** El Código de Defensa del Consumidor de
  Brasil ([Ley 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm))
  prohíbe la publicidad engañosa y la abusiva en cualquier negocio
  (art. 37). Engañosa incluye la omisión de un dato esencial (art. 37
  §3º).
- **Datos personales.** Las fotos, los testimonios y los datos de salud
  de los clientes son datos personales según la
  [LGPD (Ley 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm),
  y los datos de salud son datos personales sensibles. Aunque la norma
  permita la imagen o el testimonio, el consentimiento por escrito sigue
  siendo necesario.
- **Plataformas de anuncios.** Google Ads y las redes sociales tienen
  políticas propias para contenido restringido (salud, alcohol, juegos,
  servicios financieros y otros), que pueden exigir certificación o
  bloquear el anuncio aunque la ley brasileña lo permita. Revise la
  política de la plataforma para el sector antes de lanzar la campaña.

## Por dónde empezar

1. Busque el sector en [la tabla](#reglas-por-sector) y abra las normas
   enlazadas en su sección.
2. Verifique lo que permite el registro, la notificación o la
   autorización del producto (Anvisa, CVM, SUSEP, ANS) y no escriba nada
   más allá de eso en title, H1, meta description y anuncios.
3. Ponga las advertencias y los datos obligatorios en la propia pieza:
   página de producto, anuncio, publicación y oferta del Perfil de
   Empresa. Una advertencia en otra página no vale para la pieza que no
   la tiene.
4. Revise el title, el H1, la meta description y el nombre y las
   publicaciones del Perfil de Empresa: afirmaciones de salud, precios,
   promociones y promesas suelen aparecer ahí primero.
5. Revise los bloques de testimonios y los widgets de reseñas contra las
   reglas del sector y el Anexo Q del CONAR.
6. Anote la fecha en que verificó la norma. Varios sectores tenían una
   revisión, un proceso judicial o una medida provisional en curso cuando
   se hizo esta lista.

## Sectores

<!-- BEGIN:sectors -->
### CONAR: código general

**Qué cubre:** Todo anuncio, en cualquier medio, según el código de autorregulación privada que aplica el Consejo de Ética del CONAR. No es ley y no tiene sanción estatal.

**Normas verificadas**

- [Código Brasileiro de Autorregulamentação Publicitária (CBAP), arts. 27, 28, 30 e 32 e Anexo Q](https://www.conar.org.br/codigos?section=codigo): el Código Brasileño de Autorregulación Publicitaria, leído en la página del código en el sitio del CONAR el 2026-12-18 (presentación verdadera, identificación publicitaria, publicidad comparativa y Anexo Q sobre testimoniales). El número de la edición no se confirmó.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | Solo testimonios personalizados y genuinos, ligados a la experiencia de quien declara y siempre comprobables. Un modelo sin personalización es licencia publicitaria y no puede pasar por testimonial. El consumidor aparece con nombre y apellido verdaderos cuando se lo identifica, un empleado o modelo profesional no se hace pasar por consumidor, y el anunciante necesita autorización escrita antes de publicar y debe comprobar el testimonial cuando se lo pidan (Anexo Q, ítems 5 y 6). | CBAP art. 27 §9º; Anexo Q |
| Antes y después | No tratado | El código no menciona el antes y después por su nombre. Lectura de esta lista: una imagen de resultado es una afirmación sobre un hecho objetivo, así que debe ser comprobable (§1º) y no puede engañar por implicación, omisión, exageración o ambigüedad (§2º). | CBAP art. 27 §§1º e 2º (leitura) |
| Precio y promociones | Con condiciones | El anuncio debe ser claro sobre el precio total, una rebaja anunciada debe poder probarse con un documento del precio anterior, y la oferta a crédito muestra entrada, cuotas y tasas. Gratis solo cuando no haya ningún costo para el consumidor, con envío, impuestos u otros gastos aclarados. Directo de fábrica, precio mayorista y sin entrada solo si son comprobables. | CBAP art. 27 §§3º, 4º e 5º |
| Promesa de resultados | Con condiciones | Las descripciones, afirmaciones y comparaciones sobre hechos o datos objetivos deben ser comprobables, y anunciante y agencia aportan la prueba cuando se la piden. Nada de encuestas o estadísticas sin fuente identificable y responsable, y solo información científica pertinente y defendible, clara para legos. | CBAP art. 27 §§1º, 7º e 8º |
| Anuncios pagos y redes | Con condiciones | El anuncio debe distinguirse claramente como tal, cualquiera que sea su forma o medio, lo que alcanza publicaciones impulsadas y contenido de creadores. El CONAR publica una guía de publicidad con influenciadores, cuyo texto no se leyó en esta versión. | CBAP art. 28 |
| Reseñas en línea | No tratado | El código no trata de las reseñas en línea. Lectura de esta lista: una reseña de cliente republicada por el anunciante funciona como testimonial de consumidor y sigue el Anexo Q (identidad real, experiencia personal, prueba y autorización). | Anexo Q (leitura) |
| Sitio y contenido | Con condiciones | Una pieza periodística (reportaje, artículo, nota, pie de foto) publicada mediante pago debe identificarse para distinguirse del contenido editorial. Las publicaciones patrocinadas y los artículos pagos en sitios de terceros entran aquí. | CBAP arts. 28 e 30 |
| Advertencias obligatorias | Obligatorio | El ítem obligatorio en toda pieza es la identificación publicitaria. Las advertencias de cada sector (bebidas, medicamentos, apuestas y otros) están en los anexos, y solo los Anexos P y Q se leyeron para esta lista. | CBAP arts. 28 e 30 |

**En la práctica, para SEO**

- Los guest posts pagos, los artículos patrocinados y las publicaciones de creadores deben identificarse como publicidad (arts. 28 y 30). Ponga la identificación donde el lector la vea.
- Bloques de testimonios en el sitio: guarde la autorización escrita y una forma de probar cada testimonio, y nunca use a un modelo o empleado como cliente (Anexo Q).
- Ofertas en anuncios y en publicaciones del Perfil de Empresa de Google: gratis solo sin ningún costo, y un precio tachado necesita un registro del precio anterior (art. 27 §§3º y 4º).
- Las estadísticas en el contenido y en las páginas de destino necesitan una fuente identificable, lo que además facilita citar la página (art. 27 §7º).

Verificado el: 2026-12-18.

### ANVISA: medicamentos

**Qué cubre:** Publicidad de medicamentos con receta y de venta libre en cualquier medio, hecha por la industria, las farmacias y quien los promueva.

**Normas verificadas**

- [Resolução-RDC 96/2008 (com a RDC 23/2009)](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2008/rdc0096_17_12_2008.html): norma de la Anvisa sobre publicidad y promoción comercial de medicamentos, del 17/12/2008, modificada por la RDC 23/2009. Vigente. La Anvisa abrió un proceso de revisión el 05/08/2026, y la norma sigue vigente durante él. La 1ª Sala del STJ (REsp 2.035.645, noticia del 26/08/2024) consideró ilegales disposiciones que van más allá de la ley federal, y la ADI 7.788 en el STF discute su validez.
- [Resolução-RDC 23/2009](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2009/rdc0023_20_05_2009.html): del 20/05/2009, modifica artículos de la RDC 96/2008 y forma parte del texto consolidado.
- [Lei 9.294/1996, art. 7º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): ley federal sobre publicidad de medicamentos y terapias, del 15/07/1996, vigente. Art. 7º leído completo en Planalto el 2026-12-18.
- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): ley de vigilancia sanitaria, del 23/09/1976, vigente. Publicidad solo tras autorización según reglamento, productos con receta restringidos a publicaciones para médicos, dentistas y farmacéuticos, y nada que induzca a error. Leída en Planalto el 2026-12-18.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | En medicamentos de venta libre, está prohibido el nombre, la imagen o la voz de una persona lega reconocible como celebridad que afirme usar o recomiende el medicamento (art. 26 III). El profesional de salud mostrado como respaldo necesita nombre y número de inscripción en el consejo (art. 21). La ley prohíbe testimonios de profesionales que no estén legalmente calificados para darlos (art. 7º §2º). | RDC 96 arts. 21 e 26 III; Lei 9.294 art. 7º §2º |
| Antes y después | Con condiciones | No hay prohibición literal del antes y después. En los de venta libre, está prohibido relacionar el uso con el desempeño físico, intelectual, emocional o sexual o con la belleza, salvo propiedad aprobada, y representar de forma abusiva, engañosa o atemorizante los cambios del cuerpo causados por enfermedades. La regla sobre imágenes de personas usando el medicamento (art. 8º III) es uno de los puntos que la noticia del STJ señala como ilegal (lectura de esta lista sobre la numeración). | RDC 96 arts. 8º III e XI, 14 e 26 V e VI |
| Precio y promociones | Con condiciones | Nada de regalos, beneficios o ventajas al público en general (art. 5º). Un descuento en porcentaje o un precio promocional exige mostrar también el precio completo (art. 11 §4º). Los programas de fidelidad no pueden puntuar, canjear ni sortear medicamentos (art. 10), y las muestras gratis de venta libre están prohibidas (art. 33 §3º). Las listas de precios siguen el art. 18. | RDC 96 arts. 5º, 10, 11 §4º, 18 e 33 §3º |
| Promesa de resultados | Con condiciones | Las informaciones deben estar comprobadas científicamente (art. 7º), y la ley prohíbe afirmaciones que no puedan comprobarse científicamente (art. 7º §2º). Seguro, eficaz y calidad solo con justificación tomada de un estudio referenciado, y términos absolutos solo si se reproducen fielmente de él. La publicidad de venta libre no puede decir demostrado en ensayos clínicos o comprobado científicamente, ni sugerir que la consulta médica es innecesaria. | RDC 96 arts. 7º, 9º III e IV e 26 I e II; Lei 9.294 art. 7º §2º |
| Anuncios pagos y redes | Con condiciones | Medicamentos con receta: publicidad solo en publicaciones para profesionales de salud y, en internet, solo en un área restringida y con registro. Los de venta libre pueden anunciarse en los medios con advertencias. Están prohibidos los imperativos como tome, use y pruebe (art. 8º VII) y la publicidad no declarada en espacios editoriales (art. 4º). La RDC no tiene una regla específica sobre influenciadores. | Lei 9.294 art. 7º caput e §1º; Lei 6.360 art. 58 §1º; RDC 96 arts. 4º, 8º VII, 27 e 29 |
| Reseñas en línea | No tratado | La RDC 96 no menciona las reseñas en línea. Lectura de esta lista: una reseña republicada por el anunciante para promover un medicamento es publicidad y sigue los arts. 3º, 7º, 8º y 26. | n/d |
| Sitio y contenido | Con condiciones | La publicidad indirecta, incluso citar un tratamiento para una condición específica para promover un producto, está prohibida (art. 4º), así como sugerir diagnósticos al público (art. 8º II). El prospecto de un medicamento con receta publicado en un área abierta debe reproducir el aprobado, sin argumentos publicitarios. Lectura de esta lista: el contenido educativo sin marca y sin inducción al consumo queda fuera del concepto de publicidad. | RDC 96 arts. 2º, 4º, 8º II e 29 parágrafo único |
| Advertencias obligatorias | Obligatorio | La ley exige, en toda publicidad de medicamentos, la advertencia de que, si persisten los síntomas, se debe consultar al médico (art. 7º §5º). La pieza de venta libre lleva además nombre comercial, sustancia activa, número de registro y la advertencia de la RDC, y en internet la advertencia queda permanente y visible (art. 24 III). La advertencia de sedación (art. 17) está entre los puntos que la noticia del STJ señala como ilegales. | Lei 9.294 art. 7º §5º; RDC 96 arts. 22, 23 e 24 III |

**En la práctica, para SEO**

- Un sitio de farmacia o clínica no debe mostrar nombre comercial, precio o beneficios de un medicamento con receta en páginas abiertas, anuncios o el Perfil de Empresa (Lei 9.294 art. 7º; RDC 96 arts. 27 y 29).
- Las páginas de producto y los anuncios de venta libre llevan la advertencia del art. 7º §5º de la ley y los ítems del art. 22 de la RDC 96, en un bloque visible (art. 24 III).
- Los descuentos muestran el precio completo junto al promocional, y los puntos de fidelidad nunca se aplican a medicamentos (RDC 96 arts. 10 y 11 §4º).

Verificado el: 2026-12-18.

### ANVISA: productos para la salud

**Qué cubre:** Publicidad de productos para la salud (equipos, materiales y software como dispositivo médico). No hay una norma específica de publicidad de la Anvisa para ellos, así que rige la ley general.

**Normas verificadas**

- [Lei 6.360/1976, arts. 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): ley de vigilancia sanitaria, vigente. Publicidad solo tras autorización según reglamento, productos con receta restringidos a publicaciones para médicos, dentistas y farmacéuticos (art. 58 §1º), y ninguna indicación que induzca a error o atribuya características que el producto no tiene (art. 59). Leída en Planalto el 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): reglamento de la Lei 6.360, del 14/08/2013, vigente. La publicidad de los productos y las marcas, en cualquier medio, está sujeta a la vigilancia sanitaria y a la reglamentación específica de la Anvisa. Leído en Planalto el 2026-12-18.
- [Manual para regularização de equipamento médico e SaMD (Anvisa, 2025), cap. III](https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/produtos-para-a-saude/manuais/manual-regularizacao-gquip/@@download/file): orientación de la Anvisa, no es norma. Toda comunicación del dispositivo debe guardar estricta concordancia con la información presentada a la Anvisa en el registro o la notificación.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Ninguna regla de productos para la salud trata de testimonios. El art. 59 de la Lei 6.360 (nada que induzca a error) y la concordancia con el registro siguen valiendo para lo que dice el testimonio. | n/d |
| Antes y después | No tratado | Sin regla específica. Lectura de esta lista: una imagen de resultado no puede inducir a error ni ir más allá de las indicaciones registradas o notificadas a la Anvisa. | Lei 6.360 art. 59 (leitura) |
| Precio y promociones | No tratado | Ninguna regla de precio o promoción de productos para la salud en los textos leídos. | n/d |
| Promesa de resultados | Con condiciones | Las afirmaciones de eficacia o desempeño deben corresponder a la información presentada a la Anvisa. La ley prohíbe atribuir al producto finalidades o características que no tiene, y la orientación de la Anvisa dice que la publicidad que contradiga el registro queda sujeta a la acción de vigilancia. | Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º |
| Anuncios pagos y redes | Con condiciones | La publicidad depende de autorización según reglamento (caput). Un producto de venta con receta queda restringido a publicaciones para médicos, dentistas y farmacéuticos (§1º). Qué dispositivos se consideran de venta con receta no está definido en los textos leídos. | Lei 6.360 art. 58 caput e §1º |
| Reseñas en línea | No tratado | Sin regla específica. Lectura de esta lista: una reseña republicada por el anunciante pasa a ser publicidad y sigue el art. 59. | n/d |
| Sitio y contenido | Con condiciones | El contenido que describe finalidad, desempeño o indicaciones debe corresponder al registro o a la notificación. | Lei 6.360 art. 59; Manual Anvisa 2025 cap. III |
| Advertencias obligatorias | No tratado | No se encontró ninguna advertencia obligatoria en la publicidad de dispositivos en los textos leídos. Las exigencias de rotulado están en una norma propia de la Anvisa, cuyo texto no se abrió. | n/d |

**En la práctica, para SEO**

- Antes de escribir la página de un dispositivo, verifique finalidad, indicaciones y clase de riesgo en el registro o la notificación de la Anvisa, y no vaya más allá de ellos en title, H1, meta description o anuncios (Lei 6.360 art. 59).
- Mejor, sin riesgo o un resultado prometido sin respaldo en el registro pueden leerse como publicidad engañosa (Lei 6.360 art. 59; Decreto 8.077 art. 15 §3º).

Verificado el: 2026-12-18.

### ANVISA: cosméticos

**Qué cubre:** Productos de higiene personal, cosméticos y perfumes. La norma de la Anvisa regula el rotulado y las afirmaciones, y la publicidad sigue la ley general.

**Normas verificadas**

- [Resolução-RDC 907/2024](https://www.gov.br/anvisa/en/regulation-of-products/personal-hygiene-products-cosmetics-and-fragrances): norma de la Anvisa sobre definición, clasificación, rotulado y regularización de productos de higiene personal, cosméticos y perfumes, del 19/09/2024, vigente, en lugar de la RDC 752/2022. El texto oficial completo no se abrió; la numeración de los artículos viene de una copia no oficial, y el vínculo entre las dos RDC lo confirmó la Anvisa en el Voto 78/2026.
- [Voto 78/2026/SEI/DIRE3/ANVISA](https://www.gov.br/anvisa/pt-br/composicao/diretoria-colegiada/reunioes-da-diretoria/votos/2026/rop-5.2026/3-5-5-2.pdf/@@display-file/file): decisión de la Anvisa de 2026 en un recurso de rotulado. Afirma que la prohibición de afirmaciones terapéuticas de la RDC 752/2022 se mantuvo en la RDC 907/2024 y trata como terapéutica la afirmación de alivio de irritaciones de la piel.
- [Lei 6.360/1976, arts. 3º, 58 e 59](https://www.planalto.gov.br/ccivil_03/leis/l6360.htm): define producto de higiene, perfume y cosmético (cosmético es de uso externo, para proteger o embellecer el cuerpo) y trae las reglas de publicidad de los arts. 58 y 59. El art. 58 §2º dice que la publicidad de cosméticos y productos de higiene seguirá normas específicas en reglamento. Leída en Planalto el 2026-12-18.
- [Decreto 8.077/2013, art. 15 §3º](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d8077.htm): publicidad y rotulado sujetos a la vigilancia sanitaria y a la reglamentación específica de la Anvisa. Leído en Planalto el 2026-12-18.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Ninguna norma de cosméticos leída trata de testimonios. Lectura de esta lista: lo que dice el testimonio se atribuye al anunciante, así que una afirmación terapéutica hecha por el cliente cae en la misma prohibición. | n/d |
| Antes y después | No tratado | Sin regla literal. Lectura de esta lista: una imagen de resultado que sugiera tratamiento o acción más allá de la piel íntegra puede leerse como afirmación terapéutica o inducción a error (Voto 78/2026). | Lei 6.360 art. 59 (leitura) |
| Precio y promociones | No tratado | No se encontró ninguna regla de precio o promoción para cosméticos. | n/d |
| Promesa de resultados | Prohibido | El rotulado no puede inducir a error sobre las propiedades del producto ni traer afirmaciones terapéuticas. La Anvisa trató el alivio de irritaciones de la piel como afirmación terapéutica (Voto 78/2026). Lectura de esta lista: cura, trata y alivia caen en la misma prohibición. | RDC 907/2024 art. 12 I e II (numeração não oficial); Lei 6.360 art. 59 |
| Anuncios pagos y redes | No tratado | Sin restricción de medio u horario en los textos leídos, y no se confirmó ninguna regla sobre influenciadores. La publicidad está sujeta a vigilancia, y extender al anuncio la prohibición de afirmaciones terapéuticas del rotulado es lectura de esta lista sobre el art. 59. | Lei 6.360 art. 58; Decreto 8.077 art. 15 §3º |
| Reseñas en línea | No tratado | Sin regla específica. Lectura de esta lista: una reseña republicada por el anunciante es publicidad y sigue el art. 59. | n/d |
| Sitio y contenido | Con condiciones | El contenido educativo no puede atribuir al producto una acción terapéutica ni una propiedad distinta de la regularizada. La Anvisa afirma que el cosmético actúa sobre piel íntegra y sin finalidad terapéutica. | Lei 6.360 arts. 3º V e 59; Voto 78/2026 |
| Advertencias obligatorias | No tratado | El rotulado tiene ítems obligatorios propios (como la lista de ingredientes), pero no se encontró ninguna advertencia exigida en toda pieza publicitaria de cosméticos. | n/d |

**En la práctica, para SEO**

- Las páginas de producto, los anuncios y el Perfil de Empresa deben usar las mismas afirmaciones del rótulo, con verbos de apariencia (hidrata, embellece) y nunca cura, trata o alivia (Lei 6.360 arts. 3º V y 59; Voto 78/2026).
- Apuntar a palabras clave de enfermedades o síntomas (tratamiento del acné, alivio de dermatitis) empuja la página de un cosmético hacia una afirmación terapéutica. La lectura de esta lista es apuntar a términos de apariencia y cuidado.

Verificado el: 2026-12-18.

### ANVISA: alimentos y suplementos

**Qué cubre:** Alimentos en general y suplementos alimenticios. Las reglas de rotulado valen también para los textos publicitarios de alimentos.

**Normas verificadas**

- [Decreto-Lei 986/1969, arts. 20 a 23 e 31](https://www.planalto.gov.br/ccivil_03/decreto-lei/Del0986.htm): normas básicas sobre alimentos, del 21/10/1969, vigente con cambios posteriores. Las reglas de rotulado valen para los textos publicitarios (art. 23), y la fiscalización se extiende a la publicidad (art. 31).
- [Resolução-RDC 243/2018](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2018/rdc0243_26_07_2018.pdf): requisitos sanitarios de los suplementos alimenticios, del 26/07/2018, vigente. Una consulta pública de 2025 propuso cambios, sin resultado final confirmado.
- [Resolução-RDC 429/2020](https://www.gov.br/anvisa/en/rules-and-regulations/arquivos/rdc-429_2020.pdf): rotulado nutricional de alimentos envasados, del 08/10/2020, vigente, leída en la traducción oficial al inglés publicada por la Anvisa.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | No hay regla sobre testimonios como categoría. Las indicaciones que induzcan a error sobre calidad o naturaleza están prohibidas también en la publicidad, y un suplemento no puede afirmar ni sugerir una finalidad medicinal o terapéutica. Lectura de esta lista: un testimonio que diga que trató o curó cae en esa prohibición. | DL 986 arts. 21 e 23; RDC 243 art. 17 I |
| Antes y después | Con condiciones | Ningún artículo menciona el antes y después, pero la representación gráfica que implique finalidad terapéutica o superioridad sobre el alimento convencional está prohibida para suplementos. Lectura de esta lista: el antes y después de adelgazamiento es arriesgado. | RDC 243 art. 17 I e IV; DL 986 art. 21 |
| Precio y promociones | No tratado | Los artículos leídos no tienen reglas de precio o promoción para alimentos en general. Las fórmulas infantiles y los biberones están en el sector de la NBCAL. | n/d |
| Promesa de resultados | Prohibido | Superlativos solo según el estándar de identidad, y las indicaciones de calidad no previstas están prohibidas. Las afirmaciones de suplementos se limitan a las autorizadas por la Anvisa, sin cambio de redacción (art. 16 §1º), y la lista de afirmaciones autorizadas no se leyó en esta versión. | DL 986 arts. 20 a 22; RDC 243 arts. 16 e 17 I |
| Anuncios pagos y redes | Con condiciones | Las reglas de rotulado valen para los textos y materiales publicitarios, y la fiscalización alcanza la publicidad. No se encontró ninguna restricción de medio u horario para alimentos en general. | DL 986 arts. 23 e 31; RDC 243 arts. 16 e 17 |
| Reseñas en línea | No tratado | Sin regla sobre reseñas de clientes. Lectura de esta lista: republicar una reseña que diga que cura, adelgaza o trata equivale a la afirmación prohibida por el art. 17 de la RDC 243. | n/d |
| Sitio y contenido | Con condiciones | El contenido educativo sobre un suplemento no puede sugerir una finalidad terapéutica. | RDC 243 art. 17; DL 986 art. 23 |
| Advertencias obligatorias | Obligatorio | La denominación Suplemento Alimentar cerca de la marca, el rotulado nutricional y el rotulado frontal son obligatorios. Son reglas de rótulo, y su uso en el sitio es lectura de esta lista. | RDC 243 arts. 12 a 15; RDC 429 arts. 18 e 30 |

**En la práctica, para SEO**

- Las páginas de suplementos usan solo las afirmaciones autorizadas por la Anvisa, palabra por palabra (RDC 243 art. 16 §1º). Verifique la lista oficial antes de publicar, porque no se leyó en esta versión.
- Trata, cura, previene enfermedades e imágenes que sugieran un medicamento caen en el art. 17 I de la RDC 243, y el art. 23 del DL 986 lleva eso a la publicidad, incluidos anuncios y el Perfil de Empresa.

Verificado el: 2026-12-18.

### NBCAL: alimentos infantiles y biberones

**Qué cubre:** Alimentos para lactantes y niños de primera infancia (fórmulas, leches, alimentos de transición y a base de cereales) y biberones, tetinas y chupetes.

**Normas verificadas**

- [Lei 11.265/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11265.htm): ley sobre la comercialización de alimentos para lactantes y niños de primera infancia y productos relacionados, del 03/01/2006, vigente. Arts. 1º a 9º, 18 y 19 leídos en Planalto el 2026-12-18. Su reglamento (Decreto 9.579/2018) no se leyó.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | La promoción comercial, que incluye testimonios, está prohibida en cualquier medio para fórmulas infantiles para lactantes, fórmulas para recién nacidos de alto riesgo y biberones, tetinas y chupetes (art. 4º). Los demás alimentos cubiertos pueden promoverse con el aviso obligatorio del art. 5º. El material educativo no puede tener textos, incluso de profesionales de salud, que recomienden o puedan inducir el uso de biberones, tetinas, chupetes o sustitutos de la leche materna. | Lei 11.265 arts. 4º, 5º e 19 §1º |
| Antes y después | No tratado | Los artículos leídos no tratan del antes y después. La prohibición general del art. 4º alcanza cualquier promoción de los productos que enumera. | n/d |
| Precio y promociones | Con condiciones | La promoción comercial es toda actividad que busque inducir la compra, así que esta lista lee los descuentos, los envases promocionales y las exhibiciones especiales de los productos del art. 4º como prohibidos. Las donaciones o ventas a precio reducido a maternidades e instituciones de atención infantil están prohibidas (art. 9º). | Lei 11.265 arts. 3º V e XXVII, 4º e 9º |
| Promesa de resultados | No tratado | Los artículos leídos (1º a 9º, 18 y 19) no tratan de promesas de resultados. Los artículos de rotulado no se verificaron en esta versión. | n/d |
| Anuncios pagos y redes | Con condiciones | Prohibido en cualquier medio para fórmulas infantiles para lactantes, fórmulas para recién nacidos de alto riesgo y biberones, tetinas y chupetes (art. 4º). Las fórmulas de seguimiento para niños de primera infancia, las leches y los alimentos de transición o a base de cereales pueden anunciarse con el aviso visual o auditivo del art. 5º. | Lei 11.265 arts. 4º e 5º |
| Reseñas en línea | No tratado | Sin regla sobre reseñas. Lectura de esta lista: una reseña republicada por el vendedor para promover un producto del art. 4º es promoción comercial. | n/d |
| Sitio y contenido | Con condiciones | El material educativo sobre alimentación infantil, incluso en sistemas electrónicos de información, debe explicar los beneficios de la lactancia y los demás ítems del art. 19, no puede inducir el uso de biberones o sustitutos y no puede ser producido ni patrocinado por fabricantes, importadores, proveedores o distribuidores de los productos cubiertos (art. 19 §2º). Distribuidor incluye al comercio minorista (art. 3º XII). | Lei 11.265 arts. 3º XII e XXIV e 19 |
| Advertencias obligatorias | Obligatorio | La promoción de los alimentos que pueden promoverse lleva el aviso del Ministerio de Salud sobre lactancia, con el texto exacto en el art. 5º (uno para fórmulas de seguimiento y leches, otro para alimentos de transición). Los eventos patrocinados por estas empresas llevan el aviso del art. 8º §2º. | Lei 11.265 arts. 5º e 8º §2º |

**En la práctica, para SEO**

- Nada de anuncios pagos, ofertas en el Perfil de Empresa ni páginas promocionales para fórmulas infantiles, biberones, tetinas y chupetes (art. 4º). La tienda puede listarlos, y la lectura de esta lista es que el precio, el catálogo y el texto de la página de producto requieren revisión jurídica.
- Un blog de tienda sobre alimentación infantil es material educativo producido por un distribuidor, lo que el art. 19 §2º prohíbe. La estrategia de contenido de estos comercios debe evitar el tema (lectura de esta lista).
- Los anuncios de los alimentos que pueden promoverse llevan el aviso del art. 5º palabra por palabra, visual o auditivo según el medio.

Verificado el: 2026-12-18.

### Bebidas alcohólicas

**Qué cubre:** Bebidas alcohólicas. La ley alcanza las bebidas de más de 13 grados Gay-Lussac, y las cervezas y los vinos quedan en el Anexo P del CONAR.

**Normas verificadas**

- [Lei 9.294/1996, arts. 1º parágrafo único, 4º e 4º-A](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): ley federal, vigente. Para la ley, bebidas alcohólicas son las bebidas potables con graduación superior a trece grados Gay Lussac (art. 1º párrafo único). Leída en Planalto el 2026-12-18.
- [CBAP, Anexo P (cervejas e vinhos)](https://www.conar.org.br/codigos?section=codigo): autorregulación del CONAR para cervezas y vinos, leída en la página del código el 2026-12-18. El Anexo A (destilados) y el Anexo T (ices) no se leyeron, ni la resolución con el texto exacto de la advertencia.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Con condiciones | La ley prohíbe asociar el producto a un mayor éxito o a la sexualidad. Según el Anexo P, niños y adolescentes no aparecen, quien aparece debe ser y parecer mayor de 25 años, y una persona famosa sigue el ítem 2 del Anexo Q. | Lei 9.294 art. 4º §1º; Anexo P itens 2 e 3 |
| Antes y después | No tratado | Sin artículo específico. | n/d |
| Precio y promociones | Con condiciones | La ley no regula precios. El Anexo P prohíbe la apelación imperativa al consumo y la oferta exagerada de unidades. | Anexo P item 1 |
| Promesa de resultados | Con condiciones | Nada de asociar al deporte olímpico o de competición, al desempeño saludable de cualquier actividad, a la conducción de vehículos o a un mayor éxito o sexualidad. El Anexo P también prohíbe escenas que muestren o sugieran la ingestión y la asociación con el éxito social o la seducción. | Lei 9.294 art. 4º §1º; Anexo P item 3 |
| Anuncios pagos y redes | Con condiciones | Bebidas de más de 13 grados Gay-Lussac: publicidad en radio y TV solo entre las 21 h y las 6 h, y la ley no fija horario para internet. Cervezas y vinos: anuncios solo en programas, publicaciones o sitios dirigidos principalmente a adultos, y los videos en internet siguen la regla de la TV para la advertencia. | Lei 9.294 art. 4º caput; Anexo P itens 2 e 4 |
| Reseñas en línea | No tratado | Sin artículo específico. | n/d |
| Sitio y contenido | Con condiciones | Los sitios de marca de cervezas y vinos deben tener un dispositivo de acceso selectivo para evitar la navegación de menores. La ley no tiene artículo sobre contenido editorial. | Anexo P item 2 |
| Advertencias obligatorias | Obligatorio | Anexo P: todo anuncio, en cualquier medio, lleva la cláusula de advertencia definida en una resolución del CONAR, cuyo texto exacto no se leyó. La ley exige la advertencia Evite o Consumo Excessivo de Álcool en las etiquetas (art. 4º §2º) y un aviso, dentro de los puntos de venta, de que conducir bajo los efectos del alcohol es delito (art. 4º-A). | Anexo P item 4; Lei 9.294 arts. 4º §2º e 4º-A |

**En la práctica, para SEO**

- Los sitios de marca de cervezas y vinos necesitan verificación de edad (Anexo P ítem 2). Lectura de esta lista: mantener indexables las páginas que responden a búsquedas, con una verificación que no bloquee el rastreo, y comprobar cómo las ve el buscador.
- Bares, restaurantes y comercios también están en el Anexo P (ítem 7), así que sus publicaciones y anuncios sobre cerveza o vino siguen las mismas reglas.
- Los textos del sitio y los anuncios no deben vincular la bebida al deporte, la conducción, el desempeño, el éxito o la seducción (Lei 9.294 art. 4º §1º; Anexo P ítem 3).

Verificado el: 2026-12-18.

### Tabaco y cigarrillo electrónico

**Qué cubre:** Cigarrillos, puros, pipas y cualquier producto fumígeno, y dispositivos electrónicos para fumar, cuya publicidad está totalmente prohibida.

**Normas verificadas**

- [Lei 9.294/1996, arts. 2º, 3º, 3º-A e 3º-B](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): ley federal, vigente, art. 3º con la redacción de la Lei 12.546/2011. Leída en Planalto el 2026-12-18.
- [Resolução-RDC 855/2024](https://saude.es.gov.br/Media/sesa/Legisla%C3%A7%C3%A3o/Outros/Resolu%C3%A7%C3%A3o%20da%20Diretoria%20Colegiada%20-%20RDC%20n%C2%BA%20855,%20de%2023_04_2024.pdf): norma de la Anvisa del 23/04/2024 que prohíbe fabricar, importar, vender, distribuir, almacenar, transportar y anunciar dispositivos electrónicos para fumar, vigente desde el 02/05/2024, en lugar de la RDC 46/2009. Leída en una copia del texto de la Anvisa alojada por una secretaría estatal de salud, porque el PDF de la Anvisa no se abrió.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Prohibido | La publicidad comercial de productos fumígenos está prohibida en todo Brasil, salvo la exhibición en el punto de venta. Dispositivos electrónicos para fumar: toda publicidad está prohibida. | Lei 9.294 art. 3º caput e §1º VI; RDC 855 arts. 2º VI e 3º |
| Antes y después | Prohibido | La publicidad está prohibida, sin excepción para imágenes. | Lei 9.294 art. 3º; RDC 855 art. 3º |
| Precio y promociones | Con condiciones | Cigarrillos: la única excepción es la exhibición en el punto de venta, con las advertencias y la tabla de precios, que incluye el precio mínimo de venta al público. Muestras, regalos y venta por correo están prohibidos. Dispositivos electrónicos para fumar: nada está permitido. | Lei 9.294 arts. 3º caput e 3º-A I e II; RDC 855 art. 3º |
| Promesa de resultados | Prohibido | Nada de sugerir bienestar o salud, efectos calmantes o estimulantes, ni asociar al deporte. Para dispositivos electrónicos, una afirmación sin prueba científica ya es publicidad prohibida. | Lei 9.294 art. 3º §1º; RDC 855 art. 2º VI d |
| Anuncios pagos y redes | Prohibido | Está prohibida la publicidad por medios electrónicos, incluida internet, así como el patrocinio de actividades culturales o deportivas y el merchandising. Para dispositivos electrónicos, los artículos pagos en medios también son publicidad prohibida. | Lei 9.294 art. 3º-A III, V e VII; RDC 855 arts. 2º VI e 3º |
| Reseñas en línea | Prohibido | Para dispositivos electrónicos, cualquier otra forma de comunicación que promueva el producto y pueda estimular el consumo es publicidad. Lectura de esta lista: una reseña publicada para promoverlo entra en esa definición. | RDC 855 art. 2º VI e (leitura) |
| Sitio y contenido | Con condiciones | La definición de publicidad no alcanza el debate de carácter exclusivamente técnico y científico sobre dispositivos electrónicos. Fuera de eso, el contenido que promueva el producto es publicidad. | RDC 855 art. 2º §2º |
| Advertencias obligatorias | Obligatorio | El material publicitario y los envases llevan advertencias del Ministerio de Salud con imágenes, con las frases que fija el Ministerio. El envase también lleva una advertencia adicional en el 30% de la parte inferior de la cara frontal (desde el 01/01/2016) y la identificación ante la Anvisa. | Lei 9.294 arts. 3º §§2º a 6º e 3º-B |

**En la práctica, para SEO**

- Un sitio con precio, catálogo o fotos de productos fumígenos es publicidad por internet, que el art. 3º-A III prohíbe. La única excepción es la exhibición dentro del punto de venta.
- Para cigarrillos electrónicos y vapeadores, catálogo, exhibición y marca en cualquier medio, incluido el digital, son publicidad prohibida (RDC 855 art. 2º VI). Lectura de esta lista: un Perfil de Empresa o un anuncio pago de una tienda que los vende funciona como promoción del producto.

Verificado el: 2026-12-18.

### Agrotóxicos

**Qué cubre:** Defensivos agrícolas con efecto tóxico para el ser humano, cuya publicidad está restringida a agricultores y ganaderos.

**Normas verificadas**

- [Lei 9.294/1996, art. 8º](https://www.planalto.gov.br/ccivil_03/leis/l9294.htm): ley federal, vigente. La publicidad de defensivos agrícolas con efecto tóxico debe restringirse a programas y publicaciones dirigidos a agricultores y ganaderos. Leída en Planalto el 2026-12-18. La Lei 14.785/2023 no menciona la Lei 9.294 en los artículos leídos.
- [Lei 14.785/2023](https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2023/Lei/L14785.htm): ley de agrotóxicos del 27/12/2023, vigente, que derogó la Lei 7.802/1989 (art. 65 I). Los artículos leídos no tienen capítulo de publicidad comercial, solo reglas de rótulo y prospecto.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Sin artículo. | n/d |
| Antes y después | No tratado | Sin artículo. | n/d |
| Precio y promociones | No tratado | Sin artículo. | n/d |
| Promesa de resultados | Prohibido | La información opcional en rótulos y prospectos no puede inducir a error sobre naturaleza, composición, seguridad o eficacia, ni afirmar que el producto es seguro o no tóxico. Es una regla de rótulo, y aplicarla a la publicidad es lectura de esta lista. | Lei 14.785 art. 43 §2º |
| Anuncios pagos y redes | Con condiciones | La publicidad debe restringirse a programas y publicaciones dirigidos a agricultores y ganaderos, con explicación completa sobre aplicación y precauciones, según el Ministerio de Agricultura y sin perjuicio de las normas de salud. | Lei 9.294 art. 8º |
| Reseñas en línea | No tratado | Sin artículo. | n/d |
| Sitio y contenido | Con condiciones | El contenido promocional sigue la restricción de medio del art. 8º. La ley no trata del contenido educativo. | Lei 9.294 art. 8º |
| Advertencias obligatorias | Obligatorio | La publicidad debe traer una explicación completa sobre aplicación y precauciones (art. 8º), y rótulos y prospectos tienen contenido obligatorio. No se confirmó una frase de advertencia específica para la publicidad. | Lei 9.294 art. 8º; Lei 14.785 art. 43 |

**En la práctica, para SEO**

- Una página de producto abierta o un anuncio dirigido al público general para un defensivo tóxico va contra el art. 8º. Público y medio deben ser agricultores y ganaderos.
- Nunca escriba seguro o no tóxico sobre el producto (Lei 14.785 art. 43 §2º).

Verificado el: 2026-12-18.

### Apuestas de cuota fija

**Qué cubre:** Apuestas de cuota fija (bets). Desde el 25/09/2026 una medida provisional prohíbe su explotación, oferta y publicidad en Brasil.

**Normas verificadas**

- [Medida Provisória 1.394/2026](https://www.planalto.gov.br/ccivil_03//_ato2023-2026/2026/mpv/mpv1394.htm): medida provisional del 25/09/2026, vigente con fuerza de ley desde su publicación (art. 30). Prohíbe la explotación, la oferta, la intermediación y la publicidad de apuestas de cuota fija. Aún depende de su conversión en ley por el Congreso, con plazo hasta el 04/03/2027, y está cuestionada en acciones directas de inconstitucionalidad en el STF, según noticias no verificadas en el sitio del STF. Lectura de esta lista: si pierde eficacia, el régimen anterior puede volver.
- [Lei 14.790/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14790.htm): ley de apuestas del 29/12/2023, casi totalmente derogada por la MP 1.394/2026 (art. 29 II), incluidas las reglas de publicidad de los arts. 16 y 17. Se lista porque las guías todavía la citan.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | Prohibido | Está prohibida toda acción de comunicación, publicidad, marketing y patrocinio de apuestas de cuota fija, en cualquier medio, abarcando todo contenido que ofrezca, promueva, divulgue o facilite el acceso, sin importar el formato o la remuneración. Lectura de esta lista: los testimonios caen en la prohibición general. | MP 1.394 art. 16 caput e §1º |
| Antes y después | No tratado | La medida provisional no trata del antes y después. La prohibición general del art. 16 alcanza cualquier divulgación. | n/d |
| Precio y promociones | Prohibido | Bonos, promociones y ofertas son marketing de apuestas y entran en la prohibición. Las reglas anteriores de la Lei 14.790 fueron derogadas. | MP 1.394 art. 16 |
| Promesa de resultados | Prohibido | Toda publicidad está prohibida, así que cualquier afirmación sobre ganancias también. La prohibición específica anterior de afirmaciones infundadas sobre probabilidades o ganancias (Lei 14.790 art. 17) fue derogada con la ley. | MP 1.394 art. 16 |
| Anuncios pagos y redes | Prohibido | Prohibido cualquiera que sea la forma de remuneración. La infracción es publicidad abusiva según el Código de Defensa del Consumidor (art. 18 de la MP), y los proveedores responden si no impiden la circulación, con multa de hasta el 10% de la facturación del grupo en el país (arts. 19 a 22). | MP 1.394 arts. 16 §1º, 18 e 19 a 22 |
| Reseñas en línea | Prohibido | El contenido que promueva o facilite el acceso está prohibido. Lectura de esta lista: eso alcanza recomendaciones y reseñas publicadas de plataformas de apuestas. | MP 1.394 art. 16 §1º (leitura) |
| Sitio y contenido | Con condiciones | El contenido editorial que ofrezca, promueva o facilite el acceso está prohibido. El contenido publicado antes del 25/09/2026 solo queda exento cuando la publicidad de apuestas es accesoria a él (art. 17). La información neutra no se trata (lectura de esta lista). | MP 1.394 arts. 16 §1º e 17 |
| Advertencias obligatorias | No tratado | Las advertencias, el límite de edad y el aviso de clasificación de la Lei 14.790 fueron derogados con ella. El régimen nuevo no exige advertencias porque la propia publicidad está prohibida. | n/d |

**En la práctica, para SEO**

- Los sitios de afiliados, comparadores y páginas de bonos dirigidos al público brasileño caen en la prohibición del art. 16 §1º, cualquiera que sea el modelo de remuneración.
- Los anuncios, las publicaciones de creadores y los patrocinios están prohibidos (art. 16), y la plataforma que los difunde también responde (arts. 19 a 22).
- El régimen depende de una medida provisional en análisis en el Congreso y en el STF. Verifique su situación antes de cualquier decisión sobre contenido antiguo.

Verificado el: 2026-12-18.

### CVM: inversiones

**Qué cubre:** Ofertas públicas de valores, fondos de inversión, analistas y asesores de valores.

**Normas verificadas**

- [Resolução CVM 160](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol160.html): ofertas públicas de distribución de valores, del 13/07/2022, vigente con modificaciones posteriores. Los arts. 10 a 12 tratan de la publicidad de la oferta.
- [Resolução CVM 20](https://conteudo.cvm.gov.br/legislacao/resolucoes/resol020.html): actividad de analista de valores, del 25/02/2021, vigente con modificaciones posteriores.
- [Resolução CVM 19](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/001/resol019consolid.pdf): actividad de consultoría de valores (orientación y recomendación individualizadas), del 25/02/2021, vigente con modificaciones posteriores.
- [Resolução CVM 175](https://conteudo.cvm.gov.br/export/sites/cvm/legislacao/resolucoes/anexos/100/resol175consolid.pdf): fondos de inversión, del 23/12/2022, vigente con modificaciones posteriores. Los arts. 47 y 54 a 60 de la parte general tratan del material de divulgación. Los anexos por tipo de fondo no se leyeron uno a uno.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Las cuatro resoluciones leídas no tratan de testimonios. La recomendación de inversiones cae en las reglas de analista y asesor (vea Sitio y contenido). | n/d |
| Antes y después | No tratado | Sin regla sobre el antes y después. La rentabilidad pasada está en Advertencias obligatorias. | n/d |
| Precio y promociones | No tratado | Ninguna regla sobre promociones, regalos, sorteos o descuentos en los textos leídos. Las tasas solo se exigen cuando la pieza cita rentabilidad (Res. 175 art. 56). | n/d |
| Promesa de resultados | Prohibido | La comunicación no puede prometer rentabilidad futura ni asegurar o sugerir garantía de resultados o ausencia de riesgo. El lenguaje no puede omitir riesgos ni inducir a error. | Res. 20 art. 14 §1º; Res. 19 art. 12 §1º; Res. 175 art. 47 §2º; Res. 160 art. 12 §2º IV |
| Anuncios pagos y redes | Con condiciones | Antes del período de oferta, quienes participan deben abstenerse de hacer publicidad, con excepciones (art. 11). Después del inicio, el material publicitario está permitido con identificación del remitente y lenguaje sereno y moderado (art. 12). Las reglas de analista valen para internet, aplicaciones y mensajes electrónicos (Res. 20 art. 14 §2º). | Res. 160 arts. 11 e 12; Res. 20 art. 14 §2º; Res. 175 art. 54 |
| Reseñas en línea | No tratado | Ninguna de las cuatro resoluciones trata de reseñas en línea de clientes. | n/d |
| Sitio y contenido | Con condiciones | Un texto, video o presentación que analiza un valor o emisor determinado y pueda influir en decisiones de inversión es un informe de análisis, actividad reservada a analistas acreditados. La orientación individualizada está reservada a asesores autorizados. Lectura de esta lista: el contenido educativo general, sin indicar un valor específico, queda fuera de esas definiciones. | Res. 20 arts. 1º e 2º; Res. 19 arts. 1º e 2º; Res. 160 art. 12 II |
| Advertencias obligatorias | Obligatorio | Material de fondos: identificado como material de divulgación, con advertencia de riesgo y referencia al reglamento (art. 54). Citar rentabilidad exige los datos del art. 56 y la comparación con un índice de mercado (art. 57), y la rentabilidad pasada exige la advertencia de que no garantiza resultados futuros y de que los fondos no tienen garantía del administrador, el gestor, un seguro ni el FGC (art. 59). | Res. 175 arts. 54, 55, 56, 57 e 59; Res. 160 art. 12 §1º |

**En la práctica, para SEO**

- Una página o publicación que cita la rentabilidad de un fondo lleva, en el mismo material, la advertencia del art. 59 y los datos del art. 56. Rentabilidad garantizada y sin riesgo están prohibidos (Res. 175 art. 47 §2º).
- Los artículos y videos que analizan una acción o emisor específico son informes de análisis (Res. 20 art. 1º). Mantenga el blog en educación general, salvo que lo firme un analista acreditado.

Verificado el: 2026-12-18.

### Crédito al consumidor

**Qué cubre:** Ofertas de crédito, financiación y venta a plazos al consumidor, por instituciones financieras, comercios e intermediarios.

**Normas verificadas**

- [Lei 8.078/1990 (CDC), arts. 37, 52, 54-B e 54-C](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm): Código de Defensa del Consumidor, del 11/09/1990, vigente. Los arts. 54-A a 54-G se incluyeron por la Lei 14.181/2021 (sobreendeudamiento). Arts. 37, 52, 54-B y 54-C leídos en Planalto el 2026-12-18.
- [Resolução CMN 4.949/2021, art. 7º](https://www.bcb.gov.br/api/conteudo/app/normativos/exibenormativo?p1=Resolu%C3%A7%C3%A3o%20CMN&p2=4949): principios de la relación de las instituciones financieras con sus clientes, del 30/09/2021, vigente, modificada por la Res. CMN 5.117/2024. Solo se leyó el art. 7º.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Sin regla específica. Rige la prohibición general de la publicidad engañosa (CDC art. 37). | n/d |
| Antes y después | No tratado | Sin regla específica. | n/d |
| Precio y promociones | Obligatorio | Antes de contratar: precio en moneda nacional, intereses de mora y tasa efectiva anual, cargos legales, número y periodicidad de las cuotas y total a pagar (art. 52). En el momento de la oferta: costo efectivo total, tasa efectiva mensual y cargos por atraso, monto de las cuotas y validez de la oferta de al menos 2 días, nombre y dirección del proveedor y el derecho al pago anticipado (art. 54-B). La oferta misma debe indicar, como mínimo, el costo efectivo total, el agente financiador y el total a pagar, con y sin financiación (§3º). | CDC arts. 52 e 54-B I a V e §3º |
| Promesa de resultados | Prohibido | En cualquier oferta de crédito, publicitaria o no, está prohibido indicar, expresa o implícitamente, que la operación podrá concluirse sin consultar los servicios de protección al crédito o sin evaluar la situación financiera del consumidor, y ocultar o dificultar la comprensión de los costos y riesgos. | CDC art. 54-C II e III |
| Anuncios pagos y redes | Con condiciones | Las prohibiciones del art. 54-C valen para la oferta publicitaria, y está prohibido acosar o presionar al consumidor para contratar, sobre todo si es mayor, analfabeto, enfermo o vulnerable o si hay un premio. Las instituciones deben mantener la oferta y la publicidad coherentes con su política de relación (CMN 4.949 art. 7º). | CDC art. 54-C caput e IV; Res. CMN 4.949 art. 7º |
| Reseñas en línea | No tratado | Sin regla específica. | n/d |
| Sitio y contenido | No tratado | Sin regla sobre contenido editorial de crédito. Cuando el texto es publicidad, rige la prohibición de la publicidad engañosa (CDC art. 37 §1º). | n/d |
| Advertencias obligatorias | Obligatorio | La información mínima de la oferta, listada en Precio y promociones, funciona como la advertencia obligatoria de todo anuncio de crédito. | CDC arts. 52 e 54-B §3º |

**En la práctica, para SEO**

- Una página o anuncio que destaca una tasa o cuota muestra, en la misma oferta, el costo efectivo total, el agente financiador y el total con y sin financiación (art. 54-B §3º).
- Palabras clave y textos de anuncio como sin consulta al buró de crédito o sin análisis de crédito están prohibidos por el art. 54-C II, en cualquier oferta.
- Lectura de esta lista: los llamados de urgencia dirigidos a personas mayores o públicos vulnerables chocan con el art. 54-C IV.

Verificado el: 2026-12-18.

### SUSEP: seguros

**Qué cubre:** Aseguradoras, capitalización, previsión abierta e intermediarios, según las reglas de conducta en la relación con el cliente.

**Normas verificadas**

- [Resolução CNSP 382/2020](https://www2.susep.gov.br/safe/scripts/bnweb/bnmapi.exe?router=upload%2F21953): principios de conducta en la relación con el cliente, del 04/03/2020, vigente desde el 01/07/2020. Se leyó el texto original. No se confirmaron modificaciones posteriores, y es una norma de conducta, no una norma específica de publicidad del corredor.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Sin regla específica. | n/d |
| Antes y después | No tratado | Sin regla específica. | n/d |
| Precio y promociones | No tratado | La resolución no trata de precios, promociones o sorteos. Otras normas sobre capitalización y sorteos no se verificaron. | n/d |
| Promesa de resultados | No tratado | Sin prohibición literal. Rige el deber de una oferta clara que minimice los malentendidos, y una promesa de cobertura engañosa cae en la prohibición general de la publicidad engañosa (CDC art. 37), según la lectura de esta lista. | Res. 382 art. 3º §1º V (leitura) |
| Anuncios pagos y redes | Con condiciones | La oferta, la promoción y la divulgación deben ser claras y adecuadas, con prácticas que minimicen los malentendidos. Las entidades mantienen rutinas coherentes de publicidad, y un cliente oculto puede probar la promoción y la divulgación, de forma presencial o remota. | Res. 382 arts. 3º §1º V, 7º III e 9º |
| Reseñas en línea | No tratado | Sin regla específica. | n/d |
| Sitio y contenido | Con condiciones | La información contractual debe ser clara, oportuna y apropiada, y la divulgación clara y adecuada. | Res. 382 art. 3º §1º V e VI |
| Advertencias obligatorias | No tratado | La resolución no impone advertencias ni número de registro en todas las piezas. No se confirmó si el registro del corredor en la SUSEP debe aparecer en los anuncios. | n/d |

**En la práctica, para SEO**

- Las páginas y anuncios de aseguradoras y corredores deben coincidir con lo que se vende, porque un cliente oculto puede probarlos de forma remota (Res. 382 arts. 3º §1º V y 9º).
- La responsabilidad por la publicidad sigue siendo de la entidad aunque esté tercerizada (art. 3º §3º), lo que alcanza a agencias, afiliados y páginas de comparación que divulguen en su nombre.

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/segmentos/marketing-digital-para-corretores-de-seguros/>

### ANS: planes de salud

**Qué cubre:** Material publicitario institucional de las operadoras de planes de salud.

**Normas verificadas**

- [Resolução Normativa ANS 16/2002](http://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NTg5): material publicitario institucional de las operadoras, del 05/11/2002 según el texto de la ANS (la Portaria ANS 18/2023 indica el 15/11/2002). Sin marca de derogación, listada como vigente por la Portaria ANS 18/2023. Situación después de octubre de 2023 no confirmada.
- [Resolução Normativa ANS 124/2006, art. 29](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2006/res0124_30_03_2006.html): sanciones por infracciones a la legislación de planes de salud, del 30/03/2006. Texto sin marca de derogación; vigencia actual no confirmada.

| Tema | Situación | Qué dice la norma | Referencia |
|---|---|---|---|
| Testimonios | No tratado | Ninguna norma de la ANS leída trata de testimonios. | n/d |
| Antes y después | No tratado | Sin regla. | n/d |
| Precio y promociones | No tratado | La RN 16 no trata de precios o promociones. | n/d |
| Promesa de resultados | No tratado | Ninguna norma de la ANS leída sobre promesas de resultados. Lectura de esta lista: la cobertura no puede prometerse más allá del contrato, por la prohibición general de la publicidad engañosa (CDC art. 37). | n/d |
| Anuncios pagos y redes | Con condiciones | La exigencia de registro vale para material institucional como correo directo, folletos, anuncios impresos, pósteres y paneles. Los medios digitales no están listados. Lectura de esta lista: la lista es de ejemplos, así que puede alcanzar los anuncios digitales. | RN 16 art. 1º e parágrafo único |
| Reseñas en línea | No tratado | Sin regla. | n/d |
| Sitio y contenido | Con condiciones | La operadora que tiene sitio web debe incluir un enlace al sitio de la ANS. | RN 16 art. 2º |
| Advertencias obligatorias | Obligatorio | El material publicitario institucional lleva el número de registro de la operadora en la ANS, según el modelo del anexo. Incumplir las reglas de identificación, incluso las de material publicitario institucional, es una infracción con advertencia y multa de R$ 10.000,00 (RN 124 art. 29). | RN 16 arts. 1º e 2º; RN 124 art. 29 |

**En la práctica, para SEO**

- Ponga el número de registro en la ANS en el pie del sitio, en las páginas de planes y en los anuncios, e incluya un enlace al sitio de la ANS (RN 16 arts. 1º y 2º).
- La RN 16 se dirige a las operadoras. Su extensión a corredoras y agencias que venden planes no se confirmó, así que la lectura de esta lista es aplicarla cuando la pieza muestra la marca de la operadora.

Verificado el: 2026-12-18.
<!-- END:sectors -->

## Evaluados y dejados fuera

Normas investigadas que no entraron en la lista, normas que las guías
todavía citan pero que fueron derogadas, y partes de una norma que no se
pudieron confirmar en una fuente oficial, con el motivo.

<!-- BEGIN:excluded -->
| Norma | Por qué quedó fuera |
|---|---|
| ANVISA, RDC 752/2022 | Antigua norma de rotulado de cosméticos, todavía citada en guías. Derogada por la RDC 907/2024, como confirma la Anvisa en el Voto 78/2026. |
| ANVISA, RDC 24/2010 | Publicidad de alimentos con alto contenido de azúcar, grasa saturada, grasa trans y sodio. Su vigencia efectiva es conflictiva (decisiones judiciales en sentidos opuestos y la ADI 7.788 pendiente en el STF) y no pudo confirmarse en una fuente oficial. |
| ANVISA, RDC 46/2009 | Antigua norma sobre dispositivos electrónicos para fumar, derogada por la RDC 855/2024 (art. 8º). |
| ANVISA, RDC 751/2022 e IN 28/2018 | La RDC 751/2022 (rotulado de dispositivos) y la lista de afirmaciones autorizadas de suplementos de la IN 28/2018 no se abrieron en una fuente oficial. |
| Decreto 9.579/2018 (regulamento da NBCAL) | Reglamento de la Lei 11.265/2006. La página oficial no se abrió, así que sus artículos no se leyeron. |
| Lei 7.802/1989 | Antigua ley de agrotóxicos, todavía citada en guías. Derogada por la Lei 14.785/2023 (art. 65 I). No se confirmó qué artículos de su reglamento (Decreto 4.074/2002) siguen vigentes. |
| Lei 14.790/2023, arts. 16 e 17 | Reglas de publicidad de apuestas (advertencias, límite de edad, prohibición de afirmaciones sobre ganancias). Derogadas por la MP 1.394/2026 (art. 29 II). Si la medida provisional pierde eficacia, pueden volver (lectura de esta lista). |
| Portaria SPA/MF 1.231/2024 e Portaria Interministerial 73/2026 | Reglas sobre publicidad de apuestas y juego responsable. El texto oficial no se abrió, y no se confirmó si siguen teniendo eficacia después de la MP 1.394/2026. |
| CONAR, Anexo X e Guia de Influenciadores | El Anexo X (apuestas), la guía de publicidad con influenciadores y los Anexos A, H, I, J y R no se leyeron en esta versión. Solo se leyeron los arts. 27 a 32 y los Anexos P y Q. |
| CVM, Instruções 400 e 476, Instrução 598 e Deliberação 633 | Normas antiguas todavía citadas en guías. Las Instrucciones 400 y 476 fueron derogadas por la Res. CVM 160, y la Instrucción 598 y la Deliberación 633 por la Res. CVM 20. |
| CDC, art. 54-C inciso I (crédito gratuito) | Las guías dicen que el art. 54-C prohíbe anunciar crédito gratuito o sin intereses, pero el inciso I fue vetado (Planalto, leído el 2026-12-18). La afirmación sigue sujeta a la prohibición general de la publicidad engañosa (art. 37) y al deber de informar el costo efectivo total (art. 54-B). |
| CNSP, Resoluções 115/2004, 149/2006 e 179/2007 | Antiguas normas de conducta de seguros, derogadas por la Res. CNSP 382/2020 (art. 16). |
| ANS, RN 195/2009 | Citada en guías como norma de publicidad, pero trata de clasificación y contratación de planes y no tiene ninguna mención a publicidad en el texto leído. |
| ANS, RN 557/2022 | Citada en guías, pero no se encontró en una fuente oficial, así que no pudieron confirmarse número, alcance y vigencia. |
| Conselhos profissionais | Las reglas de los consejos profesionales (OAB, CFM, CFO y otros) están en el repositorio hermano publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Cuál es la diferencia entre esta lista y la de los consejos profesionales?**
Esta lista cubre productos y actividades regulados por agencias, leyes y
el CONAR (medicamentos, cosméticos, alimentos, bebidas, tabaco, apuestas,
inversiones, crédito, seguros y planes de salud). La lista hermana,
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas),
cubre los códigos de ética de los consejos profesionales (OAB, CFM, CFO
y otros). Una clínica que vende un cosmético puede necesitar las dos.

**¿"No tratado" es lo mismo que permitido?**
No. Significa que la norma no habla del tema. El Código de Defensa del
Consumidor, el código del CONAR y las políticas de la plataforma siguen
vigentes, y el organismo regulador o un tribunal pueden tener su propia
lectura.

**¿Una empresa de estos sectores puede pedir reseñas en Google?**
Ninguna de las normas verificadas lo prohíbe por su nombre, salvo donde
toda promoción está prohibida (tabaco, dispositivos electrónicos para
fumar y apuestas). Google permite pedir a todos los clientes una reseña
honesta y prohíbe los incentivos. Lo que la empresa republica en su
sitio pasa a ser publicidad y sigue las reglas del sector sobre
afirmaciones y testimonios.

**¿Estas reglas valen para la agencia o el afiliado que hace los anuncios?**
Las normas obligan al anunciante, y varias alcanzan a quien promueve el
producto: la medida provisional de las apuestas responsabiliza a los
proveedores, la norma de seguros mantiene la responsabilidad en la
aseguradora cuando el trabajo se terceriza, y el código del CONAR menciona
al anunciante y a la agencia.

**¿Puedo usar esta lista con mis clientes?**
Sí, también comercialmente, siempre que cite la fuente (CC BY 4.0).

## Limitaciones

- Esto no es asesoría jurídica y no reemplaza la lectura de la norma ni
  la consulta al organismo regulador o a un abogado.
- Cada norma se leyó en una fuente oficial en la fecha de la
  verificación, salvo cuando la sección dice lo contrario (la numeración
  de los artículos de la RDC 907/2024 viene de una copia no oficial, y la
  RDC 855/2024 se leyó en una copia alojada por una secretaría estatal de
  salud).
- Varias normas estaban en revisión o en los tribunales cuando se hizo
  esta lista: la Anvisa abrió la revisión de la RDC 96/2008 el 05/08/2026
  y una sala del STJ consideró ilegales partes de ella; una consulta
  pública de 2025 propuso cambiar la RDC 243/2018 de suplementos; la MP
  1.394/2026 de apuestas depende de su conversión en ley hasta el
  04/03/2027 y está cuestionada en el STF.
- Del código del CONAR solo se leyeron los artículos 27 a 32 y los
  Anexos P y Q. Los Anexos A, H, I, J, R y X y la guía de influenciadores
  no.
- Las notas son resúmenes. El artículo citado en cada fila es la
  referencia.
- Cuando la norma no dice nada, la lista lo indica. La relación entre un
  tema no tratado y una regla cercana se marca como lectura de esta lista.
- La lista no cubre todos los sectores regulados. Los consejos
  profesionales están en la lista hermana, y sectores como armas,
  telecomunicaciones, energía y educación no están en esta versión.

## Método

1. La norma vigente de cada sector se buscó y se leyó en una fuente
   oficial: Planalto, el sitio o el sistema de normas del organismo
   regulador, o un PDF publicado por él. El código del CONAR se leyó en
   el sitio del propio CONAR. Los blogs y los sitios de agencias
   sirvieron solo para encontrar el número de la norma, nunca como fuente
   de la regla.
2. Las leyes que la primera lectura solo alcanzó por resúmenes (Ley
   9.294/1996, Código de Defensa del Consumidor, Ley 11.265/2006, Ley
   6.360/1976 y Decreto 8.077/2013) se leyeron completas en Planalto el
   2026-12-18, y las notas se corrigieron donde el texto completo era
   distinto.
3. En cada tema, el texto de la norma se clasificó como permitido, con
   condiciones, prohibido, no tratado u obligatorio, con el artículo.
4. Lo que no se pudo abrir en una fuente oficial quedó fuera o se
   escribió con lenguaje cauteloso, y aparece en
   [Evaluados y dejados fuera](#evaluados-y-dejados-fuera).
5. Las notas prácticas de SEO son la lectura del autor sobre la norma
   aplicada al sitio, los anuncios, el Perfil de Empresa y el contenido.

Última verificación: 2026-12-18.

## Formatos de los archivos

| Archivo | Qué contiene |
|---|---|
| [`data/regras.json`](data/regras.json) | Fuente única de la lista: temas, sectores, normas, reglas, notas de SEO y lo que quedó fuera, en portugués, inglés y español |
| [`data/regras.csv`](data/regras.csv) | Una fila por sector y tema, generada a partir del JSON, para hojas de cálculo |
| [`data/normas.csv`](data/normas.csv) | Una fila por norma, con el enlace oficial |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera los CSV y las tablas de los tres README. Solo biblioteca estándar de Python |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si los CSV o los README están desactualizados.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): la lista hermana para los consejos profesionales (OAB, CFM, CFO, CFP y otros), con el mismo formato de tabla.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios brasileños para SEO local y citas NAP.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas de JSON-LD para empresas de servicios brasileñas: clínicas, derecho, contabilidad, inmobiliarias y más.
- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): categorías del Perfil de Empresa de Google en inglés, portugués y español.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios web, cada ítem con fuente primaria.

## Cómo contribuir

Las correcciones, las normas nuevas, los cambios publicados por un
organismo regulador y las sugerencias de sectores para incluir son
bienvenidos. Vea [CONTRIBUTING.md](CONTRIBUTING.md) para los criterios y
el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Las normas pertenecen a los organismos que
las publican.
