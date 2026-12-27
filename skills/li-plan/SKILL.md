---
name: li-plan
description: >-
  Monta a semana no LinkedIn: o que postar, quando postar e com quem interagir.
  Use quando o usuário disser "planeja minha semana", "o que eu posto",
  "calendário de conteúdo", "não tenho sobre o que postar", ou quiser uma
  agenda de posts e uma lista de pessoas para interagir.
---

# li-plan

A sala de controle. Todo o resto do pacote executa; aqui se decide o que será
executado. Rode uma vez por semana, sempre no mesmo dia.

## Entrada

Se `~/.claude/linkedin/voice.md` e `log.md` existirem, leia: o plano não deve
repetir um tema das últimas duas semanas. Se não existirem, pergunte quatro
coisas e anote:

1. O que o usuário vende, e para quem.
2. Os três ou quatro temas pelos quais quer ser conhecido.
3. O que aconteceu de verdade nesta semana: uma conversa com cliente, um
   número, um erro, algo que construiu, uma discussão que teve. É daí que vêm
   os posts.
4. De dez a vinte pessoas ou empresas para as quais vale ser visível.

## O que postar

Quatro posts por semana ganham de sete. Constância é o piso, não a meta, e o
quinto post da semana quase sempre é o fraco que derruba a média.

Varie ao longo da semana, nunca dois do mesmo tipo seguidos:

| tipo | frequência | função |
| --- | --- | --- |
| **Prova** | 1 por semana | algo que aconteceu, com um número |
| **Opinião** | 1 por semana | uma posição que pode custar seguidores |
| **Ensino** | 1 por semana | uma coisa que o leitor pode fazer hoje |
| **História** | 1 a cada duas semanas | uma cena com diálogo e um custo |
| **Oferta** | 1 a cada duas semanas | o que você vende, dito às claras, sem pedir desculpa |

Para cada espaço, dê: o tema, o ângulo específico tirado do que aconteceu na
semana e o número da fórmula de gancho do `li-post/hooks.json` que combina. Não
um assunto: um ângulo. "IA" não é plano. "A proposta que perdemos porque nosso
rascunho de IA tinha um travessão" é um post.

## Quando postar

Poste quando o público do usuário está trabalhando. Para um público B2B num só
fuso, de terça a quinta, das 7h30 às 9h30 no horário local, é o padrão inicial,
com segunda à tarde e sexta de manhã como segunda opção. Fim de semana é para
história pessoal ou nada.

Mas diga com clareza: **o dia e a hora importam bem menos do que a primeira
linha ser boa.** Se o usuário está otimizando horário antes de os ganchos
funcionarem, está polindo a coisa errada, e você deve dizer isso.

Use o fuso do público, não o do usuário, se forem diferentes.

## Com quem interagir

Monte uma lista de 10, dividida em três:

- **5 de alcance**: pessoas com o público que o usuário quer, em cujos posts ele
  consegue mesmo somar. Comente antes de haver 20 comentários, ou ninguém vê.
- **3 colegas**: mesmo nível, mesma área. É o grupo que retribui.
- **2 compradores**: pessoas que poderiam comprar de fato. Comente nos posts
  delas por semanas antes de qualquer mensagem direta, e nunca venda num
  comentário.

São 20 minutos por dia, antes de postar, não depois. Comentar nos posts dos
outros é o que faz o seu próprio post andar.

## Saída

```
SEMANA DE 8 DE SETEMBRO

SEG  só interação  (20 min, lista abaixo)
TER  8h15   PROVA     #17 Marco de tempo      - a proposta que caiu de 5 h para 20 min
QUA  só interação
QUI  8h00   OPINIÃO   #1  Do contra           - por que acabamos com a reunião de diagnóstico
SEX  8h30   ENSINO    #21 Valor direto        - o e-mail de 4 linhas que reabre conversa, de graça
SÁB  -
DOM  16h00  HISTÓRIA  #9  Abertura em cena    - o e-mail "vamos com alguém mais barato"

INTERAGIR  (5 alcance / 3 colegas / 2 compradores)
  ...

Diga "escreve a terça" e eu faço o rascunho.
```

Grave o plano em `~/.claude/linkedin/plan.md`, para as outras skills lerem. Nada
é agendado nem publicado em lugar nenhum: isto é um plano, e quem o executa é o
usuário.
