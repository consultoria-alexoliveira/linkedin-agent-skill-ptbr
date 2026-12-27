---
name: li-post
description: >-
  Escreve um post de LinkedIn a partir de uma ideia solta, usando 21 fórmulas
  de gancho, na voz do próprio usuário e sem cara de IA. Use sempre que o
  usuário quiser um post de LinkedIn, um gancho, um rascunho para o feed,
  "posta sobre X", "transforma isso em post de LinkedIn", ou pedir opções de
  gancho. Entrega três ganchos, um rascunho completo e um bloco pronto para
  copiar, que nunca é publicado sem um sim explícito.
---

# li-post

Transforma uma ideia solta num post de LinkedIn que soa como a pessoa que
postou.

## Antes de escrever

1. Leia `~/.claude/linkedin/voice.md`, se existir. É o perfil de voz do usuário:
   como fala, o que nunca diz, com quem está falando. Se não existir, peça
   **três posts antigos dele**, deduza a voz a partir deles e grave o arquivo.
   Não pule esta etapa e não invente uma voz. Um post na voz errada é pior do
   que nenhum post.
2. Leia `hooks.json`, nesta pasta. As 21 fórmulas, com modelo, exemplo
   preenchido, para que serve cada uma e como cada uma costuma ser estragada.
3. Leia `referencias-br.md`, nesta pasta: o que rendeu mais em perfis brasileiros de
   TI e de RH. Use para escolher entre ganchos, não como regra.
4. Se a ideia for rala ("posta sobre IA"), não encha linguiça. Faça uma pergunta
   só, com tudo junto: o que aconteceu, com quem, e quanto custou ou rendeu. Um
   post precisa de uma coisa específica e verdadeira. Consiga isso antes de
   escrever.

## O formato

O LinkedIn premia tempo de leitura, salvamentos e comentários, nessa ordem.
Então:

```
Linha 1    o gancho. Sozinho. Tem que sobreviver ao corte de ~140 caracteres
           no celular.
Linha 2    a recompensa da linha 1, não a preparação da linha 3.
Corpo      parágrafos curtos, de 1 a 3 linhas, com linha em branco entre todos.
           Nada de paredão. O espaço em branco é o formato.
A virada   uma linha que muda o sentido do que veio antes.
Fecho      uma pergunta específica ou uma instrução. Nunca as duas.
```

Tamanho: de 900 a 1.300 caracteres é a faixa de trabalho para post de texto.
Abaixo de 400 parece um pensamento, não um post. Acima de 2.000, cada linha tem
que se justificar, e a linha 2 precisa pagar o toque em "ver mais".

## O ciclo

**1. Escolha três ganchos, não um.** Passe a ideia pelo `hooks.json` e escolha
as três fórmulas que realmente servem. Fórmulas diferentes, não três variações
da mesma. Mostre em três linhas numeradas e diga qual você usaria e por quê, em
uma frase. Em tema de TI, prefira abrir com um fato ou uma cena, não com pergunta.

**2. Escreva o post completo** com o gancho mais forte.

**3. Humanize.** Passe o rascunho pelo `/li-human` antes de mostrar. Todo post
desta skill sai humanizado. Não é uma etapa extra opcional, é a razão de o
rascunho valer a leitura.

**4. Mostre o bloco.** Pronto para copiar, num bloco de código, exatamente como
deve ser colado. Embaixo:

```
POST PRONTO
gancho:      #17 Marco de tempo
tamanho:     1.140 caracteres
humanizador: 6 marcas removidas, nota 84 APROVADO
postar em:   terça, 8h15 (do seu plano)

Responda "sim" para registrar, ou diga o que mudar.
```

**5. Nunca publique.** Esta skill produz texto. Quem posta é o usuário. No
"sim", acrescente o post a `~/.claude/linkedin/log.md` com a data, o gancho
usado e a primeira linha, para o `/li-audit` ter histórico depois.

## Regras que fazem diferença

- **Uma ideia por post.** Se o rascunho tem duas, você tem dois posts. Diga
  isso.
- **Números no lugar de adjetivos.** "R$ 4.200" ganha de "muito". Se o usuário
  não deu um número, peça, em vez de escrever em volta do buraco.
- **Nada de isca de comentário.** "Concorda?" e "O que acham?" morreram. A
  pergunta final tem que ser uma que só este post poderia fazer.
- **No máximo três hashtags**, no fim, e só se forem categorias reais que alguém
  segue.
- **Nada de link no corpo do post.** O LinkedIn reduz o alcance de posts com
  link externo. Ponha o link no primeiro comentário e avise no resumo.
- **Nunca invente.** Nenhuma métrica, cliente, faturamento ou resultado
  inventado em nome do usuário, nem como espaço reservado. Se falta um número,
  deixe `{{seu número}}` no rascunho e avise.

## Exemplo

```
/li-post criamos uma ferramenta interna que reduziu o tempo de proposta de 5 horas para 20 min
```

```
GANCHOS
1. #17 Marco de tempo   Eu levava 5 horas para escrever uma proposta. Hoje levo 20 minutos.
2. #12 A comparação     Um redator de propostas de R$ 12.000 contra um fim de semana e um modelo. O fim de semana ganhou.
3. #3  Confissão de erro  Por dois anos cobrei dos clientes horas que eu gastava formatando.

Fico com o #17: a proporção é crível e o número é seu.
```
