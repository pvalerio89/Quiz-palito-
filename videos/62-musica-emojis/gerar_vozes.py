"""Narração do vídeo 62 "Adivinhe a música do TikTok pelos emojis" — Edge pt-BR-AntonioNeural +20%, pitch +2Hz.

Cria em assets/: intro, q1..q32 (entrada falada), d1..d32 (dica: o artista), p1..p32 (resposta com reação),
nivel2..nivel4 (telas de nível), curtir/espero, ultima, outro. NUNCA cantar/ler letra de música.
O Palito não fala (Patrick, 2026-11-13).
Uso: py -3 gerar_vozes.py   (gera só o que falta; --tudo refaz)
"""
import asyncio, json, os, sys, time
import edge_tts

if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
    import ssl, edge_tts.communicate as _c
    _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

HERE = os.path.dirname(os.path.abspath(__file__))

INTRO = "Bora testar seu ouvido... sem ouvir nada!"      # intro rapidinha (2 a 3 s), saudação variada
Q1 = "São trinta e seis músicas só com emojis, e as últimas são impossíveis! Conta seus pontos! "   # gancho
CURTIR = "Rapidinho: se inscreva no canal e deixe seu like!"
ESPERO = "Vai lá, eu espero aqui!"
NIVEL = {2: "Nível médio! Agora vêm os hits do TikTok!", 3: "Nível difícil! Só quem vive no TikTok acerta!",
         4: "Nível impossível! Boa sorte!"}
ULTIMA = "Atenção... última música! E é a mais difícil!"
OUTRO = "Comenta quantas você acertou! E se inscreve no canal!"


def textos():
    R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
    reg = {"intro": INTRO, "curtir": CURTIR, "espero": ESPERO, "ultima": ULTIMA, "outro": OUTRO,
           **{f"nivel{k}": v for k, v in NIVEL.items()}}
    for r in R:
        n = r["n"]
        reg[f"q{n}"] = (Q1 if n == 1 else "") + r["fala_q"]
        reg[f"d{n}"] = r["fala_d"]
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
