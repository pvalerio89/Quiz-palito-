"""Narração do vídeo 74 "Adivinhe o país pelas pistas" — voz nova (automacao/voz.py: Antonio +10%, texto corrigido).

Cria em assets/: intro, q{n}_{k} (cada pista), p{n} (resposta), dica, parte2..parte4 (níveis; o 3 traz a virada
"só duas pistas"), suspense, curtir/espero, ultima, outro. O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "automacao"))
from voz import falar

# 1ª pergunta em até 10 s (análise 27/12): abertura de uma frase só
INTRO = "Detetive, temos quarenta países misteriosos! Adivinhe pelas pistas!"
CURTIR = "Tá resolvendo os casos? Então se inscreva no canal e deixe seu like!"
ESPERO = "Valeu, detetive! Bora pro próximo caso!"
PARTE = {2: "Nível dois: médio! As pistas ficam mais difíceis!",
         3: "Atenção, detetive! Nível três, difícil: agora você só ganha duas pistas!",
         4: "Nível quatro: impossível! Continua com só duas pistas!"}
SUSPENSE = "E o país misterioso é..."
DICA = "Toma uma dica extra!"
ULTIMA = "Atenção... último caso! O mais difícil de todos!"
OUTRO = "Comenta quantos casos você resolveu! E se inscreve no canal pra próxima investigação!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           "suspense": SUSPENSE, "dica": DICA, **{f"parte{k}": v for k, v in PARTE.items()}}
    for r in R:
        for k, f in enumerate(r["falas_q"], 1):
            reg[f"q{r['n']}_{k}"] = f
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
