"""Narração do vídeo 71 "Não fale o mesmo que o Palito" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q44 (tema), p1..p44 (o que o Palito falou + reação), parte2..parte4, ultima, outro.
curtir/espero = pedido de inscrição + like novo (PR 113, nunca "vai lá, eu espero"). O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

# 28/12: abertura curta para a 1ª pergunta chegar logo (análise 28/12: 1ª pergunta em até 10 s)
INTRO = "Não fale o mesmo que o Palito!"
Q1 = "Eu falo um tema, você fala uma palavra antes do tempo. Falou igual ao Palito, não ganha ponto! "
PARTE = {2: "Parte dois! Agora o Palito fala duas palavras. Não pode falar nenhuma delas!",
         3: "Parte três! Agora são três palavras. Fica mais difícil fugir!",
         4: "Parte quatro: modo rápido! Três palavras e só três segundos pra pensar!"}
CURTIR = "Tá curtindo o jogo? Então se inscreva no canal e deixe seu like!"
ESPERO = "Valeu demais! Agora, bora pra próxima!"
ULTIMA = "Atenção... última rodada! Pensa rápido!"
OUTRO = "Comenta quantos pontos você fez! E se inscreve no canal pra jogar de novo com o Palito!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = (Q1 + "Primeira: fale uma fruta!" if n == 1 else r["fala_q"])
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
