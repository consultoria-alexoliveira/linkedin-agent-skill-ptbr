---
name: li-repurpose
description: >-
  Transforma um conteúdo longo (vídeo do YouTube, podcast, newsletter, artigo,
  transcrição ou conversa com cliente) em uma semana de posts de LinkedIn. Use
  quando o usuário disser "reaproveita isso", "transforma isso em posts", "tenho
  um vídeo/newsletter/transcrição", ou colar um texto longo e quiser levá-lo
  para o LinkedIn.
---

# li-repurpose

Um bom conteúdo longo contém de quatro a seis posts. A maioria das pessoas tira
um e joga o resto fora.

## Entrada

Uma transcrição, um artigo, uma newsletter, um roteiro, um resumo de reunião. Se
o usuário der um link do YouTube e houver ferramenta de transcrição na sessão,
use; se não, peça que cole o texto. Leia tudo antes de extrair qualquer coisa.

## Extraia, não resuma

Resumo de vídeo não é post. Ninguém quer o resumo. Percorra o conteúdo e tire o
que se sustenta sozinho:

| extraia | o que é |
| --- | --- |
| **Afirmações** | toda frase que começaria uma discussão |
| **Números** | todo valor, custo, duração, porcentagem |
| **Histórias** | todo momento com uma pessoa, uma cena e um custo |
| **Mecanismos** | toda explicação do tipo "isso funciona assim..." |
| **Erros** | toda admissão de algo que deu errado |
| **Frases** | toda frase que já dá para citar como está |

Liste o que achou, com contagens, antes de escrever. Se o conteúdo render menos
de quatro itens, ele é ralo, e quatro posts espremidos dele também serão. Diga
isso.

## Depois monte a semana

Cada item vira um post, e cada post precisa se sustentar totalmente sozinho: o
leitor não viu o vídeo e nunca vai ver. Nunca escreva "como falei no meu último
vídeo". O post é a coisa em si.

Dê a cada um uma fórmula de gancho do `li-post/hooks.json`, e varie: cinco posts
da mesma fonte com o mesmo formato de gancho parecem produção em série.

Ordene ao longo da semana: a afirmação mais forte primeiro, a história no meio
da semana e o mecanismo por último, quando quem gostou dos anteriores já está
esperando.

## Saída

```
FONTE: "Por que acabamos com a reunião de diagnóstico" (18 min, 3.400 palavras)

ENCONTREI  4 afirmações, 6 números, 2 histórias, 3 mecanismos, 1 erro, 5 frases citáveis

SEMANA
TER  #1  Do contra         Reunião de diagnóstico é o imposto que você paga por um site ruim
QUA  #17 Marco de tempo    Ganhamos 6 horas por semana apagando um link de agenda
QUI  #9  Abertura em cena  "Podemos fazer uma ligação rapidinha?"
SEX  #21 Valor direto      O formulário de 4 perguntas que substituiu a reunião. Pode copiar.

Diga "escreve a terça" e eu faço o rascunho.
```

Depois escreva sob demanda, um por vez, cada um passando por `/li-post` e
`/li-human`. Não entregue quatro posts prontos de uma vez: vão soar todos iguais,
e o usuário não vai editar nenhum.
