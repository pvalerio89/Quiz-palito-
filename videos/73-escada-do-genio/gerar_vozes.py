"""Narração do vídeo 73 "A escada do gênio" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q40 (pergunta + alternativas), p1..p40 (resposta), dica, parte2..parte4 (níveis; o 3 traz a
virada "só 5 segundos"), suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

# 1ª pergunta em até 10 s (análise 27/12): abertura de uma frase só
INTRO = "Prepara o cérebro: quarenta degraus, do fácil ao impossível!"
CURTIR = "Tá subindo bem? Então se inscreva no canal e deixe seu like!"
ESPERO = "Valeu! Bora pro próximo degrau!"  # agradecimento (Patrick 25/12 tirou o "vai lá, eu espero")
PARTE = {2: "Nível dois: médio! A escada começa a ficar alta!",
         3: "Atenção, a escada balançou! Nível três, difícil: agora você só tem cinco segundos!",
         4: "Nível quatro: impossível! Continua com cinco segundos!"}
SUSPENSE = "E a resposta certa é..."
DICA = "Toma uma dica!"
ULTIMA = "Atenção... último degrau! O mais difícil da escada!"
OUTRO = "Comenta até qual degrau você chegou! E se inscreve no canal pra próxima escada!"
SEM_OPCOES = {31}          # símbolos químicos: falar "au, ou, ag" fica estranho


def falar_opcoes(r):
    if r["n"] in SEM_OPCOES:
        return ""
    ops = [o.lower().replace(" °c", " graus") for o in r["opcoes"]]
    if all(len(o) <= 20 for o in ops):
        return f" {ops[0]}, {ops[1]}, {ops[2]} ou {ops[3]}?"
    return ""


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           "suspense": SUSPENSE, "dica": DICA, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = r["fala_q"] + falar_opcoes(r)
        reg[f"p{n}"] = r["fala_r"]
    return reg


def main():
    tudo = "--tudo" in sys.argv
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    reg = textos()
    json.dump(reg, open(os.path.join(HERE, "textos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, (k, t) in enumerate(reg.items(), 1):
        dst = os.path.join(HERE, "assets", f"{k}.mp3")
        if not tudo and os.path.exists(dst):
            continue
        falar(t, dst)
        print(f"{i}/{len(reg)} {k}", flush=True)


if __name__ == "__main__":
    main()
