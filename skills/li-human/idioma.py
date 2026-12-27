"""idioma.py - suporte a portugues do Brasil para humanize.py e detect.py."""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LEX_PT = os.path.join(HERE, "slop.pt.json")

PT_STOP = set("que não de para com é uma você eu mais mas foi isso em da dos das ao os por ele ela são também já quando".split())
EN_STOP = set("the and of to is in that it for with you was we this but are my have not they from".split())

SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")   # nao quebra "R$ 4.200"
WORD_RE = re.compile(r"[^\W\d_]+(?:[-'][^\W\d_]+)*")
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-ZÀ-Ý][a-zà-ÿ]{2,}\b", re.MULTILINE)
ORAL = re.compile(r"\b(?:pra|pras|pro|pros|tá|tô|tava|né|cê|num|numa|daí|aí|a gente|pois é|sei lá)\b", re.I)
# Portugues esconde o sujeito ("perdi dois contratos"), entao o verbo tambem conta.
PERSON = re.compile(
    r"\b(?:eu|me|mim|meu|minha|meus|minhas|nós|nosso|nossa|nossos|nossas|comigo|conosco|você|vocês|te|contigo|a gente"
    r"|sou|estou|tô|tenho|vou|faço|posso|quero|sei|acho|digo|vejo|fui|fiz|tive|vi|disse|pude|quis|trouxe|somos|vamos|temos"
    r"|perdi|vendi|aprendi|entendi|recebi|decidi|abri|pedi|saí|caí|ouvi|escrevi|respondi|percebi|consegui|descobri|senti|vivi|li"
    r"|(?!(?:últ|próx|máx|mín|ót|legít|ínt|vít|extr|supr)[ie]mos\b)\w{2,}(?:amos|emos|imos)|\w{2,}ei)\b", re.I)


def detect_lang(text):
    toks = re.findall(r"[^\W\d_]+", text.lower())
    pt = sum(t in PT_STOP for t in toks)
    en = sum(t in EN_STOP for t in toks)
    return "en" if en > pt else "pt"


def load(lang, base_path):
    with open(base_path, encoding="utf-8") as fh:
        lex = json.load(fh)
    if lang == "pt":
        with open(LEX_PT, encoding="utf-8") as fh:
            lex.update(json.load(fh))
    lex["lang"] = lang
    return lex


def label(e):
    return e.get("label") or e["find"]


def pattern(e):
    core = e.get("regex") or re.escape(e["find"])
    core = re.sub(r"(?:\\ | )(?![){?*+])", lambda m: r"\s+", core) if "find" in e else core
    tail = r"(?!\w)"
    if e.get("replace") == "" and not core.endswith("que"):
        tail += r"(?=[ \t]*(?:[^\w\s]|\n|$))"       # so quando a expressao esta sozinha
    return re.compile(r"(?<!\w)(?:" + core + ")" + tail, re.I)


def count_hits(text, lex):
    """Conta cada trecho uma vez so."""
    hits = []
    text = re.sub(r"https?://\S+|www\.\S+|\S+@\S+\.\S+", "\x01", text)
    for e in lex["phrases"] + lex["words"]:
        text, n = pattern(e).subn("\x01", text)
        if n:
            hits.append((e, n))
    return hits


def _case(src, repl):
    if src.isupper() and len(src) > 1:
        return repl.upper()
    return repl[0].upper() + repl[1:] if src[0].isupper() else repl


def clean(text, lex):
    """Devolve (texto, trocas, apontados)."""
    done, flagged = [], []
    for e in lex["phrases"] + lex["words"]:
        pat = pattern(e)
        out, pos, n_done, n_flag = [], 0, 0, 0
        for m in pat.finditer(text):
            if m.start() < pos:
                continue
            if e.get("action") == "flag":
                n_flag += 1
                continue
            if e["replace"]:
                out += [text[pos:m.start()], _case(m.group(0), e["replace"])]
                pos = m.end()
                n_done += 1
                continue
            before = text[:m.start()].rstrip(" \t")
            if before and before[-1] not in ".!?\n":
                n_flag += 1
                continue
            out.append(text[pos:m.start()])
            pos = re.compile(r"[ \t]*[,.:;!]*[ \t]*").match(text, m.end()).end()
            if pos < len(text) and text[pos].isalpha():
                out.append(text[pos].upper())
                pos += 1
            n_done += 1
        text = "".join(out) + text[pos:]
        if n_done:
            done.append({"find": label(e), "replace": e["replace"] or "(apagado)", "count": n_done, "family": e["family"]})
        if n_flag:
            flagged.append({"name": "Clichê: " + label(e), "count": n_flag,
                            "fix": e.get("tip", "Está no meio da frase: corte e ajuste à mão.")})
    text = re.sub(r"(?<=\S)[ \t]{2,}", " ", text)
    text = re.sub(r"[ \t]+$", "", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, done, flagged


def em_dash(text):
    """Travessao vira virgula, menos em linha de dialogo (que comeca com travessao)."""
    return "\n".join(l if l.lstrip().startswith("—") else re.sub(r"[ \t]*—[ \t]*", ", ", l)
                     for l in text.split("\n"))


def em_count(text):
    return sum(l.count("—") for l in text.split("\n") if not l.lstrip().startswith("—"))


def sentences(text):
    return [s.strip() for s in SENT_SPLIT.split(text) if len(s.split()) > 1]   # "Não retornei." tambem e frase
