---
name: li-human
description: >-
  Tira a marca de máquina de qualquer rascunho (travessões, clichês de IA,
  caracteres invisíveis) e dá uma nota em cinco critérios antes de publicar.
  Funciona em português e inglês. Use sempre que um texto precisar soar humano,
  quando o usuário disser "humaniza", "isso parece IA?", "tira os travessões",
  "tira a cara de IA", "isso vai ser detectado?", ou antes de mostrar ao
  usuário qualquer post, comentário, resposta ou mensagem de LinkedIn.
---

# li-human

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use-as. Não
avalie no olho.

```bash
python -X utf8 humanize.py rascunho.txt --report    # limpa e mostra o que mudou
python -X utf8 detect.py rascunho.txt               # dá a nota, cinco critérios
python -X utf8 detect.py antes.txt depois.txt       # compara as duas versões
```

## Idioma

Os dois scripts detectam o idioma sozinhos (`--lang pt` ou `--lang en` força).
Em português a lista é `slop.pt.json`; em inglês, `slop.json`. As duas são para
editar: se o usuário tem uma palavra que sempre usa e a lista implica com ela,
tire do arquivo. Caracteres invisíveis e tipografia ficam no `slop.json` e
valem para os dois idiomas.

Em português há três comportamentos:

- **Troca** só o que é seguro em gênero, número e verbo (robusta -> sólida).
- **Apaga** aberturas prontas no começo da frase ("No mundo acelerado de
  hoje,").
- **Aponta** o resto como "Clichê: ..." no relatório (alavancar, sinergia,
  jornada). Reescreva cada um à mão, com o fato concreto. Nunca troque por
  palavra em inglês, e releia a concordância depois das trocas.

## O que é corrigido sozinho

**1. Caracteres invisíveis.** Espaços e conectores de largura zero, hífens
opcionais, marcas de ordem de bytes, caracteres de etiqueta Unicode, espaços
fixos e estreitos. Um teclado não produz isso. Eles sobrevivem ao copiar e
colar e não aparecem em nenhum editor. O `humanize.py` apaga ou troca por
espaço comum todos eles, inclusive os de formatação que não conhece pelo nome.

**2. Tipografia.** Travessão vira vírgula, meia-risca vira hífen, aspas curvas
viram retas, reticências viram três pontos, marcador vira hífen. Em português,
a linha de diálogo que começa com travessão é mantida.

**3. Os clichês.** Conforme a lista do idioma, preservando maiúsculas e sem
mexer em links.

## O que NÃO é corrigido sozinho

Estruturas típicas de IA são **apontadas, não reescritas**, porque mudar o
formato de uma frase pede julgamento:

- "Não é só X, é Y" e "não só X, mas também Y"
- Listas de três
- Pergunta retórica sozinha na linha: "O resultado?"
- Emojis de foguete, fogo, lâmpada, brilho e alvo
- Paredão de hashtags
- Isca de comentário: "Concorda?", "E você?", "O que acham?"
- Frases todas do mesmo tamanho e marcadores todos do mesmo tamanho

Essa lista é trabalho seu. Reescreva à mão cada linha apontada, mantendo o
sentido, e rode o `detect.py` de novo. É isso que leva a nota de REVISAR para
APROVADO, e é a parte que um script não faz.

## Os cinco critérios

O `detect.py` dá nota de 0 a 100 em cinco sinais; quanto maior, mais humano:

| critério | o que mede | como a máquina escreve |
| --- | --- | --- |
| RITMO | variação do tamanho das frases | todas as frases do mesmo tamanho |
| CONCRETUDE | números, nomes e marcas concretas por 100 palavras | substantivos abstratos, sem números |
| CLICHÊS | itens da lista por 100 palavras | vocabulário pronto |
| MARCAS DE IA | invisíveis, travessões e aspas curvas por mil caracteres | tipografia perfeita |
| VOZ | pessoa, marcas de fala e estruturas de IA | impessoal, suspense ensaiado |

Em português, VOZ conta eu/você e verbos em primeira pessoa, porque o idioma
esconde o sujeito e quase não tem contração opcional. Em inglês, conta
contrações e pronomes.

A nota final usa 60% da média e 40% do **critério mais fraco**, porque um
detector só precisa de um sinal para disparar. APROVADO exige 70 ou mais no
geral e nenhum critério abaixo de 55. De 50 para cima é REVISAR; abaixo disso,
REPROVADO.

## Diga isto com honestidade

São cinco estimativas locais, inspiradas nos sinais que os detectores públicos
usam. Rodam só no computador do usuário e nada é enviado. **Não** são GPTZero,
Originality, Copyleaks, Winston nem Turnitin, não chamam esses serviços e não
prometem o resultado deles. Corrigir o que elas medem costuma melhorar aqueles
números, porque medem as mesmas coisas. A afirmação é essa. Não faça uma maior
em nome do usuário e não diga que o texto dele é indetectável.

Os limites da nota em português não foram calibrados com uma base grande de
textos: use para comparar versões, não como prova.

## Ordem de trabalho

1. `python -X utf8 humanize.py rascunho.txt -o limpo.txt --report`
2. Leia as estruturas e os clichês apontados. Reescreva essas linhas você mesmo.
3. `python -X utf8 detect.py rascunho.txt limpo.txt` para mostrar o antes e o
   depois.
4. Se não der APROVADO, corrija o ponto mais fraco indicado na saída e repita.
   Duas rodadas é normal. Cinco significa que o rascunho foi escrito por
   fórmula, e a solução é outro rascunho, não mais passadas.
5. Mostre ao usuário o texto limpo e a nota. Nunca só a nota.
