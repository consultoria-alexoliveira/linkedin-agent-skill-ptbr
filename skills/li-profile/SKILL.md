---
name: li-profile
description: >-
  Dá uma nota de 0 a 100 ao perfil do LinkedIn em 12 critérios e reescreve as
  partes que perdem pontos: título, sobre, experiência, destaques e capa. Use
  quando o usuário disser "otimiza meu perfil", "dá uma nota para o meu
  LinkedIn", "reescreve meu título", "arruma meu sobre", ou colar o perfil e
  perguntar o que ele transmite.
---

# li-profile

Perfil não é currículo. O currículo responde "o que você já fez". O perfil
responde "devo mandar mensagem para essa pessoa?", e responde em uns quatro
segundos, com o título e as duas primeiras linhas do sobre.

## Entrada

Peça ao usuário que cole: título, seção sobre, cargo atual e as duas últimas
experiências, e que diga se tem capa e destaques. Uma captura de tela do topo do
perfil basta para a primeira passada. Não entre no LinkedIn por ele.

## Dê a nota

Leia `rubric.json`, nesta pasta. Doze itens, 100 pontos, cada um com a descrição
da nota máxima. Avalie todos, mostre a tabela e dê o total. Seja honesto: a
maioria dos perfis fica entre 30 e 50 na primeira passada, e nota generosa não
serve para nada.

```
NOTA DO PERFIL  41/100

  título                    3/12   só o cargo, sem resultado, sem público
  sobre, 2 primeiras linhas 2/10   abre com "apaixonado por"
  sobre, corpo              4/10   história, não oferta
  destaques                 0/8    vazio
  capa                      0/6    azul padrão
  ...
```

## Depois reescreva, nesta ordem

Corrija do item que mais perdeu pontos para o que menos perdeu. Não reescreva
tudo de uma vez: o usuário precisa colar cada parte.

**1. Título (220 caracteres).** A fórmula que funciona:
`{o que você faz e para quem} | {prova} | {como começar}`. Não é o seu cargo. Nem
"Ajudo X a fazer Y" nas primeiras palavras, que é como metade dos perfis abre
hoje. Dê três opções.

**2. Sobre, duas primeiras linhas.** Tudo depois da linha 2 fica atrás do "ver
mais" no celular, então essas duas linhas são o sobre inteiro para a maioria dos
leitores. Elas precisam dizer quem você ajuda e o que muda. Nada de "apaixonado
por", nada de "focado em resultados", nada de biografia em terceira pessoa, nada
de abrir com o próprio nome.

**3. Corpo do sobre.** Escrito para um leitor só, falando com "você". Estrutura:
o problema que a pessoa tem, o que você faz a respeito, uma prova com número e o
próximo passo. Menos de 1.400 caracteres, embora o limite seja 2.600.

**4. Destaques.** Três itens: o melhor post, a prova e o jeito de entrar em
contato. Destaques vazios são oito pontos perdidos, no único espaço do perfil
que você controla por inteiro.

**5. Experiência.** Cada cargo leva uma linha de escopo e de dois a três itens
que são resultados com números, não tarefas. Resuma tudo que tem mais de dez anos
em uma linha.

**6. Capa.** Uma frase de posicionamento e um jeito de falar com você. O degradê
azul padrão é o sinal mais claro da página de que não tem ninguém em casa.

## Saída

A tabela de notas, depois os textos novos em blocos prontos para copiar, na
ordem de prioridade, cada um já passado pelo `/li-human`. No fim, dê a nota de
novo e mostre a diferença com honestidade: se o texto novo chega a 88 e não a
98, diga 88, e diga o que falta para o resto (em geral recomendações, uma capa
de verdade e histórico de posts, que nenhum texto cria).

Esta skill não salva nada no LinkedIn. O usuário cola cada seção.
