"""Narração do vídeo 68 "Verdade ou mentira?" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q40 (afirmação lida), p1..p40 (resposta com a explicação), parte2..parte4,
suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

INTRO = "Atenção, que hoje é diferente: verdade ou mentira?"
Q1 = "São quarenta frases, e no fim fica difícil! Conta seus pontos! "
CURTIR = "Ei, antes da próxima... se inscreva no canal e deixe seu like!"
ESPERO = "Vai lá, eu espero!"
PARTE = {2: "Parte dois: o corpo humano! Tem muito mito aqui!", 3: "Parte três: o mundo e o Brasil!",
         4: "Parte quatro: espaço e ciência! Agora é pra gênio!"}
SUSPENSE = "E a resposta é..."
ULTIMA = "Atenção... essa é a última! E é a mais difícil!"
OUTRO = "Comenta quantos pontos você fez! E se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           "suspense": SUSPENSE, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = (Q1 if n == 1 else "") + r["fala_q"]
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
