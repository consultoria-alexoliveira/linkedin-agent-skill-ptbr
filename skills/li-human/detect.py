#!/usr/bin/env python3
"""
detect.py - cinco critérios que estimam quanto um rascunho parece escrito por máquina.

O que é:  cinco estimativas locais inspiradas nos sinais que os detectores
públicos medem: ritmo das frases, concretude, clichês, marcas tipográficas e
voz. Tudo é calculado no seu computador. Nada é enviado.

O que NÃO é:  GPTZero, Originality, Copyleaks, Winston ou Turnitin. Não chama
esses serviços e não promete o resultado deles.

Cada critério dá uma nota HUMANA de 0 a 100. Quanto maior, melhor.

Uso
  python -X utf8 detect.py rascunho.txt
  python -X utf8 detect.py rascunho.txt --json
  python -X utf8 detect.py antes.txt depois.txt      # compara duas versões
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

import idioma

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-z']+")
CONTRACTIONS = re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.IGNORECASE)
PRONOUNS = re.compile(r"\b(i|me|my|mine|we|us|our|you|your)\b", re.IGNORECASE)
NUMBERS = re.compile(r"\b\d[\d,.]*%?\b|\$\d")
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Map value onto 0-100 where `human` -> 100 and `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text, pt=False):
    """Humans vary sentence length hard. Models write even."""
    lens = [len(s.split()) for s in (idioma.sentences(text) if pt else sentences(text))]
    if len(lens) < 4:
        return 50.0, "texto curto demais para avaliar"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"variação {cv:.2f} em {len(lens)} frases (ideal: 0.55 ou mais)"


def check_specificity(text, pt=False):
    """Numbers, names and concrete nouns. Slop is abstract."""
    w = idioma.WORD_RE.findall(text) if pt else words(text)
    if len(w) < 25:
        return 50.0, "texto curto demais para avaliar"
    per100 = 100 / len(w)
    hits = len(NUMBERS.findall(text)) + len(set((idioma.PROPER if pt else PROPER).findall(text)))
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} marcas concretas, {density:.1f} por 100 palavras (ideal: 4 ou mais)"


def check_slop(text, lex):
    """Stock vocabulary density against the lexicon."""
    pt = lex.get("lang") == "pt"
    w = idioma.WORD_RE.findall(text) if pt else words(text)
    if not w:
        return 50.0, "vazio"
    hits, found = 0, []
    if pt:
        for entry, n in idioma.count_hits(text, lex):
            hits += n
            found.append(idioma.label(entry))
    for entry in [] if pt else lex["words"] + lex["phrases"]:
        pattern = re.compile(r"\b" + re.escape(entry["find"]).replace(r"\ ", r"\s+") + r"\b",
                             re.IGNORECASE)
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} clichês, {density:.1f} por 100 palavras"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text, pt=False):
    """Characters a phone keyboard does not produce."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = idioma.em_count(text) if pt else text.count("—")
    curly = sum(text.count(c) for c in "‘’“”")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} invisíveis, {em} travessões, {curly} aspas curvas, "
              f"{ellip} reticências, {nbsp} espaços fixos")
    return score, detail


def check_voice(text, lex):
    """Contractions, person, and the shapes models default to."""
    pt = lex.get("lang") == "pt"
    w = idioma.WORD_RE.findall(text) if pt else words(text)
    if len(w) < 25:
        return 50.0, "texto curto demais para avaliar"
    per100 = 100 / len(w)
    contractions = len(CONTRACTIONS.findall(text)) * per100
    person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(contractions, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if pt:
        # Quase nao ha contracao opcional em portugues: pessoa pesa mais, oralidade menos.
        oral = len(idioma.ORAL.findall(text)) * per100
        person = len(idioma.PERSON.findall(text)) * per100
        score = (scale(person, human=7.0, machine=1.0) * 0.60
                 + scale(oral, human=1.0, machine=0.0) * 0.10
                 + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("marcadores-iguais")
    detail = (f"{contractions:.1f} contrações, {person:.1f} pronomes pessoais "
              f"por 100 palavras, {tells} estrutura(s) de IA")
    if pt:
        detail = (f"{person:.1f} marcas de pessoa (eu, você, verbo em 1a pessoa), {oral:.1f} de fala "
                  f"por 100 palavras, {tells} estrutura(s) de IA")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["RITMO", "CONCRETUDE", "CLICHÊS", "MARCAS DE IA", "VOZ"]


def run(text, lex):
    results = {}
    pt = lex.get("lang") == "pt"
    results["RITMO"] = check_burstiness(text, pt)
    results["CONCRETUDE"] = check_specificity(text, pt)
    results["CLICHÊS"] = check_slop(text, lex)
    results["MARCAS DE IA"] = check_fingerprint(text, pt)
    results["VOZ"] = check_voice(text, lex)
    scores = [results[c][0] for c in CHECKS]
    # The weakest check drags the verdict: a detector only needs one signal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "APROVADO" if overall >= 70 and min(scores) >= 55 else (
        "REVISAR" if overall >= 50 else "REPROVADO")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "PAINEL: PARECE IA?" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA HUMANA':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "APROVADO":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Ponto mais fraco: {weakest}. Corrija esse primeiro.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Dá nota de quanto um rascunho parece escrito por máquina.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo, ou - para a entrada padrão")
    ap.add_argument("compare", nargs="?", help="segundo arquivo, para comparar antes e depois")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=LEX)
    ap.add_argument("--lang", choices=["auto", "pt", "en"], default="auto", help="idioma do texto")
    args = ap.parse_args()

    lex_for = lambda t: idioma.load(idioma.detect_lang(t) if args.lang == "auto" else args.lang, args.lexicon)
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex_for(text))
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex_for(text))
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "APROVADO" else 1)


if __name__ == "__main__":
    main()
