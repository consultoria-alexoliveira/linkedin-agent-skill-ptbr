---
name: li-audit
description: >-
  Análise do que o usuário já publicou no LinkedIn: quais posts funcionaram de
  verdade, por quê e o que parar de fazer. Use quando o usuário colar as
  métricas do LinkedIn ou posts antigos e perguntar "o que está funcionando",
  "por que esse post não foi bem", "leia minhas métricas", "analise meu
  conteúdo", ou quiser saber no que insistir.
---

# li-audit

A única fonte honesta sobre o que funciona numa conta é a própria conta. Toda
regra de todo guia de LinkedIn, inclusive as deste pacote, é um palpite
inicial. Os últimos 30 posts do usuário são a evidência.

## Entrada

Peça o que o usuário tiver:

- A exportação de métricas dos posts (LinkedIn: Análises -> Conteúdo ->
  Exportar). CSV.
- Ou uma captura de tela por post com impressões, reações, comentários e
  compartilhamentos.
- Ou só os posts e o número de reações, o que basta para uma primeira passada.

Leia também `~/.claude/linkedin/log.md`, se existir, porque ele registra qual
fórmula de gancho cada post usou.

## O que medir de verdade

Impressões brutas são o número menos útil da página, porque dependem
principalmente de quantas pessoas já seguem o usuário. Calcule estes no lugar
e mostre a conta:

| métrica | como | o que diz |
| --- | --- | --- |
| **Taxa de engajamento** | (reações + comentários + compartilhamentos) / impressões | se o post mereceu o alcance que teve |
| **Proporção de comentários** | comentários / reações | se abriu conversa ou só ganhou um aceno |
| **Múltiplo de alcance** | impressões / número de seguidores | se foi além do público que já existia |
| **Taxa de salvamento/envio** | se disponível | o melhor sinal isolado de alcance futuro |

Ordene por taxa de engajamento e múltiplo de alcance, não por impressões. Um
post com 900 impressões e 40 comentários ganhou do que teve 12.000 impressões
e 6 comentários.

## Depois, encontre o padrão

Com os 5 melhores e os 5 piores lado a lado, procure o que realmente os separa
e esteja disposto a concluir algo de que o usuário não vai gostar:

- Fórmula do gancho. Quais números do `hooks.json` estão entre os 5 melhores?
- Formato. Texto, documento, imagem, vídeo.
- Tamanho.
- Tema.
- Dia e horário: confira **por último**, e só se os outros quatro não
  mostrarem nada. Quase nunca é a causa, e é onde as pessoas querem que esteja.
- Comentários na primeira hora. Posts em que o usuário respondeu em até uma
  hora contra os que não.

Apresente a conclusão como uma afirmação, com a evidência junto, e diga o grau
de confiança. Com 30 posts dá para ver um padrão; com 6 não dá, e você deve
dizer isso em vez de inventar um.

## Saída

```
ANÁLISE  ·  31 posts  ·  12 jun - 5 set

5 MELHORES POR TAXA DE ENGAJAMENTO
  8,1%  #3  Erro         "R$ 18.000 foi o que me custou não ter contrato"  1.940 imp
  6,4%  #20 Desistência  "Dispensei o cliente que mais pagava"             2.210 imp
  ...

5 PIORES
  0,4%  #5  Lista        "7 ferramentas que todo fundador precisa"        11.400 imp
  ...

O QUE OS DADOS DIZEM
1. Posts em que você saiu mal na história: média de 6,2% contra 1,1% de todo
   o resto. n=6. É o seu sinal mais forte, com folga.
2. Listas de ferramentas ganham impressões e mais nada. Muito alcance, nenhum
   comentário, nenhum lead. Três dos seus cinco piores.
3. O dia da semana não mostra nada. A média de terça e a de sexta estão dentro
   da variação normal. Pare de otimizar isso.

PARE: listas sobre ferramentas.
FAÇA MAIS: os que têm um custo que você pagou, e um número.
```

Depois, passe as conclusões para o `/li-plan`, para que o plano da próxima
semana parta da evidência do próprio usuário e não de padrões genéricos.
