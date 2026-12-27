# Skills de LinkedIn para o Claude, em português do Brasil

Versão em português do Brasil da [linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill), criada por
**Jake Schincariol** ([opusjake.ai](https://opusjake.ai)). São onze skills que ajudam a cuidar de uma
conta de LinkedIn. Elas escrevem; quem publica é você.

## Créditos

- **Criação e projeto original:** Jake Schincariol, [opusjake.ai](https://opusjake.ai). Repositório
  original: [linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill).
- **Tradução e adaptação para português do Brasil:** Alexsandro de Oliveira
  ([consultoria-alexoliveira](https://github.com/consultoria-alexoliveira)), com apoio do Claude.

Esta é uma versão independente, feita a partir do commit `add2c23` do original. O autor original não
revisou nem endossa as mudanças.

## Instalação

```bash
git clone https://github.com/consultoria-alexoliveira/linkedin-agent-skill-ptbr.git
mkdir -p ~/.claude/skills
cp -r linkedin-agent-skill-ptbr/skills/li-* ~/.claude/skills/
```

Se você já usa a versão original em inglês, estas têm os mesmos nomes e vão substituí-la.

Depois, copie `templates/voice.md` para `~/.claude/linkedin/voice.md` e preencha, para os textos
saírem com a sua voz. Para testar, abra o Claude Code e digite `/li-post`.

Os programas em Python não precisam de bibliotecas extras e não enviam nada pela internet.

## As onze skills

| comando | o que faz |
| --- | --- |
| `/li-post` | Transforma uma ideia em post: três ganchos tirados de 21 fórmulas e um rascunho completo, já humanizado. |
| `/li-comment` | Escreve comentários em posts de outras pessoas, sem "Ótimo post!". |
| `/li-reply` | Separa e responde os comentários nos seus posts. |
| `/li-profile` | Dá uma nota de 0 a 100 ao perfil em 12 critérios e reescreve o que perdeu pontos. |
| `/li-plan` | Monta a semana: o que postar, quando e com quem interagir. |
| `/li-human` | Tira a cara de IA do texto e dá uma nota em cinco critérios. |
| `/li-carousel` | Escreve o carrossel (post de documento), slide a slide. |
| `/li-repurpose` | Transforma um vídeo, artigo ou transcrição em uma semana de posts. |
| `/li-dm` | Escreve o convite de conexão, a primeira mensagem e dois retornos. |
| `/li-inbox` | Organiza a caixa de entrada e escreve as respostas que valem a pena. |
| `/li-audit` | Analisa o que você já publicou e o que funcionou. |

## O que mudou em relação ao original

- Tradução das 11 skills, dos exemplos e dos relatórios para português do Brasil.
- `/li-human` avalia português e inglês. A lista em português fica em `skills/li-human/slop.pt.json`, e as regras do idioma, em `idioma.py`.
- `skills/li-post/referencias-br.md`: o que rendeu mais em 178 posts de 11 perfis brasileiros, sem citar nomes. São pistas, não regras.
- Comandos com `python -X utf8`, que funcionam no Windows com acentos.

## Limites

- A nota do `/li-human` em português não foi calibrada com uma base grande de textos. Use para comparar versões, não como prova.
- São cinco estimativas feitas no seu computador. Não são o GPTZero nem outro detector, e não garantem o resultado deles.
- As skills só escrevem. Automatizar o LinkedIn viola o contrato de uso e pode restringir a conta.

## Licença

MIT, a mesma do original, com o aviso de autoria de Jake Schincariol mantido em [LICENSE](LICENSE).
