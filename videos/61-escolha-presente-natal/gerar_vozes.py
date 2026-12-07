"""Narração do vídeo 61 "Escolha seu presente de Natal" — Edge pt-BR-AntonioNeural +20%, pitch +2Hz.

Cria em assets/: intro, q1..q36 (cores das 3 caixas + entrada variada), a<n>_1..3 (o que tinha em cada caixa,
com reação), f1..f6 (abertura de cada fase), curtir/espero, ultima, resultado, outro.
O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import asyncio, json, os, sys, time
import edge_tts

if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
    import ssl, edge_tts.communicate as _c
    _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

HERE = os.path.dirname(os.path.abspath(__file__))

INTRO = "Ho ho ho! Escolha seu presente de Natal!"        # intro rapidinha (2 a 3 s), saudação variada
# gancho + chamada de anotar (vídeo de escolher, Patrick 2026-11-12), falados por cima da 1ª rodada
Q1 = ("São trinta e seis escolhas: conta quantos presentões você pega! "
      "Abre os comentários e vai anotando junto comigo, e não esquece do coração! Primeira: ")
CURTIR = "Pera aí, antes de continuar! Se inscreva no canal e deixe seu like!"
ESPERO = "Vai lá, que eu espero!"
ULTIMA = "Atenção... última escolha! E nela tem o maior presente de todos!"
RESULTADO = "E aí, quantos presentões você pegou? Comenta o número aqui embaixo!"
OUTRO = "Feliz Natal! E se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "resultado": RESULTADO,
           "outro": OUTRO}
    for r in R:
        n = r["n"]
        if r["fase_fala"]:
            reg[f"f{r['fase']}"] = r["fase_fala"]
        reg[f"q{n}"] = (Q1 + r["fala_q"][0].lower() + r["fala_q"][1:]) if n == 1 else r["fala_q"]
        for k, f in enumerate(r["falas_a"], 1):
            reg[f"a{n}_{k}"] = f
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
        if not tudo and os.path.exists(dst):
            continue
        for _ in range(4):
            try:
                gerar(t, dst)
                break
            except Exception as e:
                print("erro", k, e, flush=True)
                time.sleep(3)
        print(f"{i}/{len(reg)} {k}", flush=True)


if __name__ == "__main__":
    main()
