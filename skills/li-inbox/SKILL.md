---
name: li-inbox
description: >-
  Organiza a caixa de entrada do LinkedIn: separa pedidos de conexão e
  mensagens em leads, recrutadores, colegas, pedidos e spam, e escreve as
  respostas que valem a pena. Use quando o usuário disser "minha caixa de
  entrada está uma bagunça", "organiza minhas mensagens", "devo responder
  isso?", colar várias mensagens do LinkedIn, ou estiver afogado em pedidos de
  conexão.
---

# li-inbox

A maioria das caixas de entrada do LinkedIn é 80% ruído, e o custo desse ruído
é que os outros 20% ficam uma semana sem resposta. Esta skill separa as duas
partes e escreve só o que vale escrever.

## Entrada

O usuário cola as mensagens. Capturas de tela servem. Não entre na conta dele
nem leia a caixa de entrada com ferramenta de navegador.

## Separe em cinco

| grupo | sinal | ação |
| --- | --- | --- |
| **LEAD** | descreve um problema que o usuário resolve, ou pergunta sobre trabalhar junto | responder hoje, resposta completa |
| **RECRUTADOR** | uma vaga, uma empresa, uma faixa salarial | responder se a vaga for real, uma linha se não for |
| **COLEGA** | alguém da mesma área com algo a dizer | responder nesta semana, em tom humano |
| **PEDIDO** | quer conselho, tempo, uma apresentação, um favor | responder se for rápido e específico, recusar com clareza se não |
| **SPAM** | oferta de agência, sequência de prospecção, cripto, "pergunta rápida" sem pergunta | arquivar, sem resposta |

Mostre as contagens primeiro. Ver "3 leads, 2 recrutadores, 41 spams" já é a
maior parte do valor.

## Como reconhecer uma sequência automática

Prospecção automática tem um formato: convite sem nada específico, mensagem que
chega minutos depois do aceite, "pergunta rápida", "vi que você é da área de
{setor}", link de agenda na primeira mensagem e um lembrete exatos quatro dias
depois. Quando vir isso, marque como SPAM e diga qual sinal entregou. O usuário
não deve resposta a um robô.

## Respostas

- **LEAD**: responda à pergunta da mensagem, por completo, de graça. Se houver
  encaixe, a oferta é uma frase no fim. Se não houver, diga e indique um caminho
  útil. Os dois desfechos são bons.
- **RECRUTADOR**: se a vaga interessa de verdade, pergunte as três coisas que a
  mensagem deixou de fora: faixa salarial, nível e se é presencial. Se não
  interessa, uma linha: não estou procurando, mas indico com prazer. E indique
  mesmo.
- **PEDIDO**: se custa menos de dez minutos e é específico, faça. Se é "posso
  tomar um café e te fazer umas perguntas?", recuse numa frase gentil e dê a
  resposta que você daria na conversa. É a versão educada e também a mais útil.
- **RECUSAS** são curtas, gentis e definitivas. Nada de "vamos retomar no
  próximo trimestre" se não há próximo trimestre.

## Saída

Agrupada, contagens primeiro, rascunhos só para os grupos que recebem resposta,
cada um passado pelo `/li-human`. Depois, a trava: quem envia é o usuário.

```
CAIXA DE ENTRADA  ·  52 itens  ·  3 LEAD, 2 RECRUTADOR, 4 COLEGA, 2 PEDIDO, 41 SPAM

SPAM  (41) - arquivar. 38 são a mesma sequência: convite sem nada específico,
"pergunta rápida" até 4 minutos depois do aceite, link de agenda na primeira
mensagem.
```
