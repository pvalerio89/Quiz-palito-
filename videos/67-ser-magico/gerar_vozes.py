"""Narração do vídeo 67 "Qual ser mágico você é?" — VOZ NOVA (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q1..q36 (pergunta), p1..p36 ("anotou o símbolo?"), fase2..fase4, contar (antes do
resultado), res_unicornio/res_sereia/res_fada/res_princesa, curtir/espero, ultima, outro.
O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

INTRO = "Oi, oi! Descubra qual ser mágico você é!"
# gancho + chamada de anotar (vídeo de escolher, Patrick 2026-11-12; frase diferente da do vídeo 61)
Q1 = ("Unicórnio, sereia, fada ou princesa? Em cada rodada, escolha uma e anote o símbolo dela! "
      "Clica no coração, abre os comentários e vai escrevendo. Terminou o vídeo? É só enviar! ")
CURTIR = "Pera aí! Se inscreva no canal e deixe seu like!"
ESPERO = "Vai lá, que eu espero!"
FASE = {2: "Agora, o seu estilo!", 3: "Agora, bichinhos e natureza!", 4: "Última parte: lugares e magia!"}
ULTIMA = "Atenção... última escolha!"
CONTAR = "Agora conta: qual símbolo você mais anotou?"
RES = {"unicornio": "Mais corações? Você é um unicórnio! Alegre, colorida e cheia de energia!",
       "sereia": "Mais gotinhas? Você é uma sereia! Calma, aventureira e ama o mar!",
       "fada": "Mais trevos? Você é uma fada! Carinhosa e apaixonada pela natureza!",
       "princesa": "Mais estrelas? Você é uma princesa! Elegante, gentil e sonhadora!"}
OUTRO = "Comenta qual ser mágico você é! E se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "contar": CONTAR, "outro": OUTRO,
           **{f"fase{k}": v for k, v in FASE.items()}, **{f"res_{k}": v for k, v in RES.items()}}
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
