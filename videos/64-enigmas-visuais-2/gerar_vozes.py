"""Narração do vídeo 64 "Enigmas visuais 2" — Edge pt-BR-AntonioNeural +20%, pitch +2Hz.

Cria em assets/: intro, q1..q30, p1..p30, nivel11/nivel21, curtir/espero, ultima, outro. O Palito não fala.
Falas diferentes das do 63 (abertura variada). Uso: py -3 gerar_vozes.py   (só o que falta; --tudo refaz)
"""
import asyncio, json, os, sys
import edge_tts

if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
    import ssl, edge_tts.communicate as _c
    _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

HERE = os.path.dirname(os.path.abspath(__file__))
NUM = {1: "um", 2: "dois", 3: "três", 4: "quatro"}
INTRO = "Voltaram os enigmas visuais! E agora mais difíceis!"
Q1 = "Trinta enigmas, oito segundos cada! Cuidado com as pegadinhas! "
ENTRADA = ["", "Olha com calma: ", "Tem pegadinha! ", "Repara nos detalhes: ", "Essa engana: ", "Pensa bem: ",
           "Lupa na mão! ", "Não vai no primeiro que parece: "]
CURTIR = "Ei! Se você tá achando as pistas, se inscreve no canal e deixa seu like!"
ESPERO = "Tô esperando, hein!"
NIVEL = {"ESPERTO": "Nível esperto! As pegadinhas aumentam!",
         "MESTRE": "Nível mestre! Só os melhores detetives passam daqui!"}
ULTIMA = "Último enigma! Esse é o mais difícil de todos!"
OUTRO = "Comenta quantos você acertou! E se inscreve pra mais enigmas!"
REACAO = ["Caiu na pegadinha?", "Acertou essa?", "Essa era difícil!", "Mandou bem se viu!", "Quem pegou essa?",
          "Detalhe pequeno, hein!"]


def textos():
    R = json.load(open(os.path.join(HERE, "enigmas.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO}
    for r in R:
        n = r["n"]
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            reg[f"nivel{n}"] = NIVEL[r["nivel"]]
        perg = r["pergunta"].capitalize()
        reg[f"q{n}"] = (Q1 if n == 1 else ENTRADA[n % len(ENTRADA)]) + perg
        reg[f"p{n}"] = f"É o número {NUM[r['resposta']]}! {r['pista']}! {REACAO[n % len(REACAO)]}"
    return reg


async def _uma(k, t, dst, sem):
    async with sem:
        for _ in range(4):
            try:
                await edge_tts.Communicate(t, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(dst)
                if os.path.getsize(dst) > 0:
                    print("ok", k, flush=True)
                    return
            except Exception as e:
                print("erro", k, e, flush=True)
            await asyncio.sleep(3)


async def _todas(pend):
    sem = asyncio.Semaphore(8)
    await asyncio.gather(*[_uma(k, t, d, sem) for k, t, d in pend])


def main():
    tudo = "--tudo" in sys.argv
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    reg = textos()
    json.dump(reg, open(os.path.join(HERE, "textos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pend = [(k, t, os.path.join(HERE, "assets", f"{k}.mp3")) for k, t in reg.items()]
    pend = [p for p in pend if tudo or not os.path.exists(p[2]) or os.path.getsize(p[2]) == 0]
    asyncio.run(_todas(pend))


if __name__ == "__main__":
    main()
