"""Narração do vídeo 70 "Quiz de Ano Novo" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q40 (pergunta + alternativas), p1..p40 (resposta), dica, parte2..parte4,
suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

# 28/12: abertura curta para a 1ª pergunta chegar logo (análise 28/12: 1ª pergunta em até 10 s)
INTRO = "Chegou o Quiz de Ano Novo! Conta seus pontos!"
Q1 = ""
CURTIR = "Antes da próxima, ajuda o Palito: se inscreva no canal e deixe seu like!"
ESPERO = "Valeu! E vamos que a virada tá chegando!"  # agradecimento (Patrick 25/12 tirou o "vai lá, eu espero")
PARTE = {2: "Parte dois: calendário! Agora tem conta!", 3: "Parte três: fogos e festa!",
         4: "Parte quatro: o mundo na virada! Essa é pra gênio!"}
SUSPENSE = "E a resposta é..."
DICA = "Vou dar uma dica!"
ULTIMA = "Atenção... essa é a última pergunta do ano! E é a mais difícil!"
OUTRO = "Comenta quantas você acertou! Feliz ano novo, e se inscreve no canal!"


def falar_opcoes(r):
    ops = [o.lower() for o in r["opcoes"]]
    if all(len(o) <= 22 for o in ops):
        return f" {ops[0]}, {ops[1]} ou {ops[2]}?"
    return ""


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           "suspense": SUSPENSE, "dica": DICA, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = (Q1 if n == 1 else "") + r["fala_q"] + falar_opcoes(r)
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
