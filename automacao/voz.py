"""Voz nova do Quiz Palito (Patrick, 2026-12-20: "tente melhorar a voz").

Mesma voz (Edge pt-BR-AntonioNeural, grátis e sem limite), mas mais natural:
- velocidade +10% e tom normal (antes +20% e +2Hz soava apressado e "robótico");
- texto corrigido antes de falar: números e ordinais por extenso, siglas e palavras que o Edge erra;
- silêncio do começo/fim cortado e volume igualado (ffmpeg), para as falas encaixarem no ritmo.
Uso nos gerar_vozes.py:  from voz import falar;  falar(texto, destino)
     py -3 automacao/voz.py "texto" saida.mp3   (teste rápido)
"""
import asyncio, os, re, subprocess, sys, tempfile
import edge_tts

if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
    import ssl, edge_tts.communicate as _c
    _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

VOZ, RATE, PITCH = "pt-BR-AntonioNeural", "+10%", "+0Hz"

_UN = "zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete " \
      "dezoito dezenove".split()
_DZ = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
_CT = "_ cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
_ORD = {1: "primeiro", 2: "segundo", 3: "terceiro", 4: "quarto", 5: "quinto", 6: "sexto", 7: "sétimo", 8: "oitavo",
        9: "nono", 10: "décimo"}
# palavras que o Edge fala errado -> como escrever para ele falar certo
TROCAS = {"emoji": "emôji", "emojis": "emôjis", "like": "láique"}


def extenso(n):
    if n < 20:
        return _UN[n]
    if n < 100:
        d, u = divmod(n, 10)
        return _DZ[d] + ("" if u == 0 else " e " + _UN[u])
    if n == 100:
        return "cem"
    if n < 1000:
        c, r = divmod(n, 100)
        return _CT[c] + ("" if r == 0 else " e " + extenso(r))
    if n < 1000000:
        m, r = divmod(n, 1000)
        txt = "mil" if m == 1 else extenso(m) + " mil"
        return txt + ("" if r == 0 else (" e " if r < 100 or r % 100 == 0 else " ") + extenso(r))
    return str(n)


def corrigir(txt):
    txt = re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", txt)   # 8.760 -> 8760 (ponto de milhar)
    txt = re.sub(r"\b(\d{1,2})º", lambda m: _ORD.get(int(m.group(1)), m.group(1)), txt)
    txt = re.sub(r"\b(\d{1,2})ª", lambda m: _ORD.get(int(m.group(1)), m.group(1))[:-1] + "a", txt)
    txt = re.sub(r"(\d+)%", lambda m: extenso(int(m.group(1))) + " por cento", txt)
    txt = re.sub(r"\b(\d+)/(\d+)\b", lambda m: extenso(int(m.group(1))) + " de " + extenso(int(m.group(2))), txt)
    txt = re.sub(r"\b\d{1,6}\b", lambda m: extenso(int(m.group(0))), txt)
    for a, b in TROCAS.items():
        txt = re.sub(r"\b%s\b" % re.escape(a), b, txt)
    return txt


def falar(texto, destino, voz=VOZ, rate=RATE, pitch=PITCH):
    tmp = tempfile.mktemp(suffix=".mp3")
    for k in range(4):
        try:
            asyncio.run(edge_tts.Communicate(corrigir(texto), voz, rate=rate, pitch=pitch).save(tmp))
            break
        except Exception as e:  # rede instável: tenta de novo
            if k == 3:
                raise
            print("voz: erro", e, flush=True)
    filtro = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
              "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
              "loudnorm=I=-21:TP=-1.5:LRA=11")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", filtro, "-ar", "24000", "-ac", "1",
                    "-b:a", "96k", destino], check=True)
    os.remove(tmp)


if __name__ == "__main__":
    falar(sys.argv[1], sys.argv[2])
    print(corrigir(sys.argv[1]))
