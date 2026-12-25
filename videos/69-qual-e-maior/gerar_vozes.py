"""Narração do vídeo 69 "Qual é maior? Duelo" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q40 (duelo lido), p1..p40 (resposta com o número), parte2..parte4,
suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

INTRO = "Hoje é dia de duelo: qual é maior?"
Q1 = "São quarenta duelos, e no fim fica difícil! Conta seus pontos! "
CURTIR = "Tá curtindo os duelos? Então se inscreva no canal e deixe seu like!"
ESPERO = "Valeu demais! Agora, bora pro próximo duelo!"  # agradecimento (Patrick 25/12 tirou o "vai lá, eu espero")
PARTE = {2: "Parte dois: Brasil e mundo! O mapa engana!", 3: "Parte três: comida e coisas de casa!",
         4: "Parte quatro: espaço e história! Agora é pra gênio!"}
SUSPENSE = "E a resposta é..."
ULTIMA = "Atenção... esse é o último duelo! E é o mais difícil!"
OUTRO = "Comenta quantos duelos você acertou! E se inscreve no canal!"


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
