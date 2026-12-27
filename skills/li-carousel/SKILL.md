---
name: li-carousel
description: >-
  Monta um post de documento (carrossel) para o LinkedIn: o texto de cada
  slide, a capa que faz a pessoa deslizar e o PDF para subir. Use quando o
  usuário disser "carrossel", "post de documento", "slides para o LinkedIn",
  "transforma isso em carrossel", ou tiver uma ideia em formato de lista que
  morreria como post de texto.
---

# li-carousel

Posts de documento são o formato que mais segura as pessoas no LinkedIn,
porque deslizar conta e rolar a tela não. O formato premia uma ideia dividida
em etapas. E castiga um post de texto cortado em pedaços.

## Quando usar no lugar de um post de texto

Use carrossel quando a ideia tem **sequência**: etapas, contagem regressiva,
progressão de antes e depois, um método com partes. Use post de texto quando a
ideia é uma afirmação só. Espalhar uma afirmação por oito slides é o jeito mais
comum de um carrossel fracassar. Se for esse o caso do usuário, diga isso e
encaminhe para o `/li-post`.

## Estrutura

De 8 a 12 slides. Abaixo de 8 é um post de texto. Acima de 12, a taxa de quem
chega ao fim despenca.

```
1        CAPA       o gancho, 6 palavras ou menos, mais uma linha de promessa
2        O QUE ESTÁ EM JOGO   por que isso importa, em uma frase
3-N      UMA IDEIA POR SLIDE. Um título de 3 a 7 palavras e no máximo 25
                    palavras abaixo. Se o slide precisa de um parágrafo, são
                    dois slides.
N+1      RESUMO     tudo em forma de lista, para a captura de tela ser útil
ÚLTIMO   CHAMADA    uma ação. Seguir, comentar uma palavra ou o link. Uma.
```

## Regras do texto dos slides

- **O slide 1 é 80% do resultado.** Seis palavras. Grandes. O resto não salva
  uma capa que ninguém desliza.
- **Numere todos os slides** (3/10). Mais gente termina quando dá para ver o
  fim.
- **Nenhum slide é um parágrafo.** Se não cabe em 25 palavras, divida.
- **O slide de resumo é o que as pessoas fotografam.** Faça com que se
  sustente sozinho.
- **O @ do usuário em todos os slides**, pequeno, no canto de baixo. Capturas
  de tela circulam sem você.

## Como fazer o PDF

O LinkedIn pede PDF, 1080x1350 (4:5) para ocupar o máximo do feed, com menos de
100 MB e menos de 300 páginas. Monte em HTML e imprima em PDF:

```bash
# uma página por slide, 1080x1350, sem margens
# depois: Chrome headless --print-to-pdf, ou qualquer HTML para PDF que você já use
```

Escreva o HTML com uma `<section>` por slide, `width:1080px; height:1350px;
page-break-after:always`, uma única cor de destaque e letra de no mínimo 28px,
porque as pessoas leem no celular, em tamanho de miniatura. Se o usuário tiver
uma skill de marca ou um design system neste projeto, use, e não invente uma
paleta.

## Saída

Primeiro o texto slide a slide, em lista numerada que o usuário lê em dez
segundos. Depois o **texto do post** que acompanha: um carrossel ainda precisa
de 2 a 3 linhas acima dele, e são elas o gancho de verdade no feed. Passe os
dois pelo `/li-human`. Só monte o PDF se o usuário aprovar o texto.

Nada é enviado ao LinkedIn. O próprio usuário publica o PDF.
