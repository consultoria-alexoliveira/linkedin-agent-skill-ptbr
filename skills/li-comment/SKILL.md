---
name: li-comment
description: >-
  Escreve comentários em posts de outras pessoas no LinkedIn que soam como
  alguém com opinião, não como robô. Use quando o usuário colar um post e
  quiser um comentário, disser "comenta isso", "interage com esse post", "o que
  eu falo aqui", ou quiser vários comentários para a rodada de interação.
---

# li-comment

Comentar é o que mais rende no LinkedIn e o mais fácil de fazer mal. Um
comentário num post com 400 reações é visto por mais gente do que a maioria
dos seus próprios posts. Um comentário genérico não é visto por ninguém e ainda
custa credibilidade com o autor.

## Entrada

O usuário cola o texto do post (e o nome e o cargo do autor, se tiver). Se
colar uma captura de tela, leia. Se der um link que você não consegue abrir,
peça que cole o texto. Não adivinhe o que o post dizia e não use automação de
navegador para extrair o feed.

## Os nove tipos de comentário

Escolha pelo que o post realmente é. Nunca caia no tipo 1 por padrão.

| # | tipo | quando | formato |
| --- | --- | --- | --- |
| 1 | **Somar um dado** | o post afirma algo que você sustenta com um número | "Vimos a mesma coisa: 40% dos nossos..." |
| 2 | **Somar o caso que falta** | o post está certo, mas incompleto | "Isso vale até {condição}. Depois..." |
| 3 | **Discordar com respeito** | você acha mesmo que está errado | primeiro onde concorda, depois onde diverge |
| 4 | **Estender uma linha** | uma frase do post é a boa | cite a frase e construa em cima |
| 5 | **Fazer a pergunta de verdade** | o post pulou a parte difícil | uma pergunta, específica, sem "curioso para saber" |
| 6 | **A prova** | você já fez o que descreveram | o que aconteceu, em duas frases |
| 7 | **A correção** | há um erro de fato | esteja certo, seja breve, seja gentil, tenha certeza |
| 8 | **O novo ângulo** | os fatos estão certos e o enquadramento não | "Outro jeito de ler isso:" |
| 9 | **A frase única** | o post não precisa de nada, você quer presença | menos de 12 palavras, engraçada ou verdadeira |

## Regras

- **De 2 a 4 frases.** Mais que isso parece sequestro do post. Menos parece
  enchimento.
- **Nunca abra com "Ótimo post"**, "Amei isso", "Verdade", "Concordo
  plenamente", "Isso ressoa", nem com o primeiro nome do autor seguido de
  exclamação. Os seis são invisíveis.
- **Nada de emoji na abertura.** Nem 🔥 nem 👏 como primeiro caractere.
- **Nunca repita o post.** O autor sabe o que escreveu, e quem lê também.
- **Uma ideia.** Comentário com dois pontos parece tentativa de artigo.
- **Diga a coisa específica.** Se o comentário caberia em qualquer post sobre o
  tema, não é comentário, é ruído.
- **Discordar pode e funciona**, mas a concordância vem antes e tem que ser
  real.

## Saída

Dê **duas opções de tipos diferentes**, identificadas, mais uma linha dizendo
qual você postaria e por quê. Passe as duas pelo `/li-human` antes: um travessão
num comentário entrega a máquina mais do que num post, porque comentários são
curtos e as pessoas leem com atenção.

```
OPÇÕES DE COMENTÁRIO  (no post de @autor sobre contratação)

[6 · A prova]
Testamos a versão sem currículo em 3 contratações no ano passado. Duas foram
as melhores que já fizemos. A terceira foi um desastre, e a diferença foi a
pessoa já ter feito aquele trabalho antes, não como ela foi na entrevista.

[3 · Discordar com respeito]
Concordo com o problema do sinal. Mas o que resolveu para nós não foi tirar o
currículo, foi dar a todo candidato a mesma tarefa paga de 90 minutos. Mesmo
resultado, bem menos discussão interna.

Poste o primeiro. O dado é seu e admite um fracasso, que é a parte que as
pessoas respondem.
```

Os exemplos são só modelo. Nunca escreva uma experiência que o usuário não
contou.

## Modo em lote

Se o usuário quiser uma rodada de interação, peça de 5 a 10 posts em texto
colado numa mensagem só, devolva um comentário para cada num único bloco e
mantenha em `~/.claude/linkedin/log.md` uma nota de quem ele já comentou na
semana. Comentar nas mesmas três pessoas todo dia aparece, e parece
exatamente o que é.

## Nunca

Não publique automaticamente. Não use ferramenta de navegador para publicar
comentários em nome do usuário. Publicação e extração automatizadas violam o
Contrato do Usuário do LinkedIn e põem a conta em risco. Esta skill escreve o
comentário. Quem publica é o usuário.
