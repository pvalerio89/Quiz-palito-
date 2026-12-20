"""Narração do vídeo 66 "Ache o emoji diferente" — VOZ NOVA (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q40 (entrada), p1..p40 (resposta com reação), dica_esquerda/dica_direita,
nivel2..nivel4, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

INTRO = "Bora testar seu olho? Ache o emoji diferente!"
Q1 = "São quarenta rodadas, e as últimas são de gênio! Conta seus pontos! "
CURTIR = "Ei, antes da próxima... se inscreva no canal e deixe seu like!"
ESPERO = "Tô esperando, hein!"
NIVEL = {2: "Nível médio! Agora as carinhas ficam parecidas!", 3: "Nível difícil! A grade ficou maior!",
         4: "Nível gênio! Só olho de águia passa daqui!"}
DICA = {"esquerda": "Dica: ele tá do lado direito!", "direita": "Dica: ele tá do lado esquerdo!"}
ULTIMA = "Atenção... última rodada! E é a mais difícil!"
OUTRO = "Comenta quantos você achou! E se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    # dica_X = fala quando a metade X é APAGADA (ele está do outro lado)
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           **{f"nivel{k}": v for k, v in NIVEL.items()}, **{f"dica_{k}": v for k, v in DICA.items()}}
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
