"""Narração do vídeo 75 "Ache o intruso" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q{n} (pergunta + cartões), p{n} (resposta), dica, parte2..parte4 (níveis; o 3 traz a virada
"sem tema"), suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

# 1ª pergunta em até 10 s (análise 27/12): abertura de uma frase só
INTRO = "Bora pra lousa! Quarenta rodadas: ache o intruso!"
CURTIR = "Tá achando os intrusos? Então se inscreva no canal e deixe seu like!"
ESPERO = "Valeu! Volta pra lousa!"
PARTE = {2: "Nível dois: médio! Os intrusos ficam mais espertos!",
         3: "Atenção! Nível três, difícil: agora a lousa não diz mais o tema. Você tem que descobrir a regra!",
         4: "Nível quatro: impossível! Continua sem tema!"}
SUSPENSE = "E o intruso é..."
DICA = "Toma uma dica!"
ULTIMA = "Atenção... última rodada! A mais difícil da lousa!"
OUTRO = "Comenta quantos intrusos você achou! E se inscreve no canal pra próxima aula!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           "suspense": SUSPENSE, "dica": DICA, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        reg[f"q{r['n']}"] = r["fala_q"]
        reg[f"p{r['n']}"] = r["fala_r"]
    return reg


def main():
    tudo = "--tudo" in sys.argv
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    reg = textos()
    json.dump(reg, open(os.path.join(HERE, "textos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    faltam = [(k, t) for k, t in reg.items() if tudo or not os.path.exists(os.path.join(HERE, "assets", f"{k}.mp3"))]

    def um(kt):
        k, t = kt
        for _ in range(3):
            try:
                falar(t, os.path.join(HERE, "assets", f"{k}.mp3"))
                return k
            except Exception as e:
                print("retry", k, e, flush=True)

    with ThreadPoolExecutor(6) as ex:
        for k in ex.map(um, faltam):
            print(k, flush=True)


if __name__ == "__main__":
    main()
