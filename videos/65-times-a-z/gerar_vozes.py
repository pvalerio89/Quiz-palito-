"""Narração do vídeo 65 "Fale um TIME para cada LETRA" — Edge pt-BR-AntonioNeural +20%, pitch +2Hz.

Cria em assets/: intro, q1..q26 (a letra falada), p1..p26 ("Podia ser X, Y ou Z!" + reação), curtir/espero,
metade, ultima, outro. Os nomes já vêm escritos do jeito que se fala em itens.json (fala_r).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import asyncio, json, os, sys, time
import edge_tts

if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
    import ssl, edge_tts.communicate as _c
    _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

HERE = os.path.dirname(os.path.abspath(__file__))

INTRO = "Fala, galera! Hoje é o alfabeto do futebol!"
Q1 = "Vai aparecer uma letra, e você tem dez segundos pra falar um time com ela. Valendo! "
CURTIR = "Pera aí, antes da próxima letra... se inscreva no canal e deixe seu like!"
ESPERO = "Vai lá, eu espero!"
METADE = "Metade do alfabeto! Agora vêm as letras mais difíceis!"
ULTIMA = "Atenção... última letra! E é a mais difícil!"
OUTRO = "Em quantas letras você travou? Conta nos comentários e se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "metade": METADE, "ultima": ULTIMA, "outro": OUTRO}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = (Q1 if n == 1 else "") + r["fala_q"]
        reg[f"p{n}"] = r["fala_r"]
    return reg


def gerar(texto, destino):
    asyncio.run(edge_tts.Communicate(texto, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(destino))


def main():
    tudo = "--tudo" in sys.argv
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    reg = textos()
    json.dump(reg, open(os.path.join(HERE, "textos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, (k, t) in enumerate(reg.items(), 1):
        dst = os.path.join(HERE, "assets", f"{k}.mp3")
        if os.path.exists(dst) and os.path.getsize(dst) < 1024:
            os.remove(dst)
        if not tudo and os.path.exists(dst):
            continue
        for _ in range(4):
            try:
                gerar(t, dst)
                if os.path.getsize(dst) >= 1024:
                    break
            except Exception as e:
                print("erro", k, e, flush=True)
            time.sleep(3)
        print(f"{i}/{len(reg)} {k}", flush=True)


if __name__ == "__main__":
    main()
