"""Short "Enigmas visuais 2" (enigmas-2), do vídeo 64 (videos/64-enigmas-visuais-2).

Sem abertura: a 1ª imagem já é o enigma, com a chamada por cima. 4 enigmas do próprio longo (atento, esperto,
esperto, mestre), estilo CINEMA + LUPA do longo: pergunta em cima, cena do Google Flow no meio com os 4 números
roxos, anel de tempo embaixo; na resposta os errados escurecem, o certo fica verde e a LUPA GRANDE aparece no
espaço de baixo mostrando a pista ampliada. Diferente do enigmas-1 (faixa vermelha, cronômetro de lupa, Sneaky
Snitch): fundo azul-noite, música Carefree, fala final curta.
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import asyncio, json, math, os, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
LONGO = os.path.join(QP, "videos", "64-enigmas-visuais-2")
sys.path.insert(0, LONGO)
import build_enigmas as bd        # cenas, bolinhas, cores e posições do longo
from build_enigmas import op, nd, eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-enigmas-2.mp4")
CHAMADA = "SÓ QUEM PRESTA ATENÇÃO ACERTA!"
MUSICA = os.path.join(QP, "musicas", "Carefree.mp3")
COUNT = 4.5
ENIGMAS = [1, 12, 15, 29]          # números no enigmas.json do longo
R = {r["n"]: r for r in bd.R}
PERG = [R[n] for n in ENIGMAS]
FALAS = {
    "q1": "Só quem presta atenção acerta! Quem acabou de chegar do frio?",
    "q2": "Quem bebeu neste copo?",
    "q3": "Essa engana: quem NÃO saiu na chuva?",
    "q4": "A mais difícil: quem se vestiu no escuro?",
    "a1": "O três! Óculos embaçados!",
    "a2": "A um! Mesmo batom vermelho!",
    "a3": "O três! Guarda-chuva seco!",
    "a4": "A quatro! Meias trocadas!",
    "final": "Tem trinta desses no canal!",
}
CW, CH = 1080, 608                  # cena 16:9 na largura toda
CY = 560                            # topo da cena
LZ = 2.4                            # zoom da lupa
_cache = {}


def vozes():
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
        import ssl, edge_tts.communicate as _c
        _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in FALAS.items():
        if not os.path.exists(A(f"{k}.mp3")):
            asyncio.run(edge_tts.Communicate(txt, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(A(f"{k}.mp3")))
            print("voz", k, "-", txt, flush=True)


def fundo():
    if "fundo" not in _cache:
        _cache["fundo"] = s.fundo((25, 35, 90), (8, 10, 30), seed=64).convert("RGBA")
    return _cache["fundo"].copy()


def cena(r):
    if _cache.get("n") != r["n"]:
        _cache["n"] = r["n"]
        _cache["cena"] = bd.cena(r).resize((CW, CH), Image.LANCZOS)
        _cache["big"] = bd.cena(r)
    return _cache["cena"]


def posicoes(r):
    ps = []
    for x, t in r["nums"]:
        ps.append((x * CW, max(CY + 40, CY + t * CH - 30)))
    return ps


def topo(img, k, r):
    d = ImageDraw.Draw(img)
    cor = bd.NIVEL_COR[r["nivel"]]
    d.rounded_rectangle([300, 170, 780, 240], 35, fill=cor, outline=b.WHITE, width=5)
    d.text((540, 206), f"ENIGMA {k}/{len(PERG)} • {r['nivel']}", font=nd.fit(d, f"ENIGMA {k}/{len(PERG)} • {r['nivel']}", 40, 440),
           fill=b.WHITE, anchor="mm")
    f = b.font(b.F_BLACK, 78)
    linhas = nd.wrap(d, r["pergunta"], f, 1000)
    y0 = 380 - (len(linhas) - 1) * 44
    for i, l in enumerate(linhas):
        d.text((540, y0 + i * 88), l, font=f, fill=bd.CIANO if i == len(linhas) - 1 else b.WHITE, anchor="mm",
               stroke_width=6, stroke_fill=(0, 0, 0))


def quadro(img, r):
    d = ImageDraw.Draw(img)
    d.rectangle([0, CY - 8, W, CY + CH + 8], fill=b.WHITE)
    img.alpha_composite(cena(r), (0, CY))


def timer(img, frac, t):
    cx, cy, rr = 540, 1420, 120
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 14, cy - rr - 14, cx + rr + 14, cy + rr + 14], fill=(10, 12, 30))
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(60, 65, 90), width=24)
    if frac > 0.002:
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac,
              fill=bd.CIANO if frac > 0.3 else (255, 60, 60), width=24)
    n = math.ceil(frac * COUNT)
    d.text((cx, cy + 4), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, 120), fill=b.WHITE, anchor="mm")


def pergunta_frames(k, r, fala):
    total = fala + COUNT
    ps = posicoes(r)
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        te = t + (1.0 if k == 1 else 0.0)   # 1º enigma já inteiro no 1º quadro
        img = fundo()
        topo(img, k, r)
        quadro(img, r)
        for j, (x, y) in enumerate(ps):
            op.colar(img, bd.bolinha(j + 1, bd.NUM_COR, tam=66), x, y + 3 * math.sin(t * 3 + j),
                     op.pula((te - 0.2 - 0.1 * j) / 0.3))
        timer(img, frac, t)
        b.put_palito(img, "pensando", 300, 170, 1700, int(6 * math.sin(t * (5 if frac > 0.3 else 15))))
        if k == 1:
            eg.faixa_gancho(img, 540, 1260, CHAMADA.replace("ATENÇÃO ", "ATENÇÃO\n"), t, max(2.5, fala), larg=980, size=62)
        yield s_zoom(img, 1.0 + 0.02 * t / total).convert("RGB")


def s_zoom(img, z):
    if abs(z - 1) < 1e-3:
        return img
    w, h = img.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def lupa_grande(img, r, sc):
    rr = int(250 * sc)
    if rr < 8:
        return
    big = _cache["big"]
    lx, ly, _ = r["lupa"]
    px, py = lx * big.width, ly * big.height
    lado = 500 / LZ * big.width / CW
    crop = big.crop((int(px - lado / 2), int(py - lado / 2), int(px + lado / 2), int(py + lado / 2))).resize((rr * 2, rr * 2), Image.LANCZOS)
    mask = Image.new("L", (rr * 2, rr * 2), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, rr * 2 - 1, rr * 2 - 1], fill=255)
    cx, cy = 600, 1470
    d = ImageDraw.Draw(img)
    # linha da pista na cena até a lupa
    d.line([(lx * CW, CY + ly * CH), (cx, cy - rr)], fill=(230, 200, 90), width=6)
    d.ellipse([lx * CW - 22, CY + ly * CH - 22, lx * CW + 22, CY + ly * CH + 22], outline=(230, 200, 90), width=6)
    d.line([(cx + rr * 0.72, cy + rr * 0.72), (cx + rr * 1.2, cy + rr * 1.2)], fill=(60, 35, 20), width=int(44 * sc) + 1)
    img.paste(crop, (cx - rr, cy - rr), mask)
    d.ellipse([cx - rr - 16, cy - rr - 16, cx + rr + 16, cy + rr + 16], outline=(40, 40, 50), width=18)
    d.ellipse([cx - rr - 6, cy - rr - 6, cx + rr + 6, cy + rr + 6], outline=(230, 200, 90), width=7)


def resposta_frames(k, r, dur):
    ps = posicoes(r)
    fx = [(a * CW, c * CW) for a, c in r["faixas"]]
    certo = r["resposta"] - 1
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = fundo()
        quadro(img, r)
        u = min(1.0, t / 0.35)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for j, (a, z) in enumerate(fx):
            if j != certo:
                dl.rectangle([a, CY, z, CY + CH], fill=(0, 0, 0, int(160 * u)))
        img.alpha_composite(lay)
        dd = ImageDraw.Draw(img)
        a, z = fx[certo]
        dd.rounded_rectangle([a + 3, CY + 3, z - 3, CY + CH - 3], 16, outline=(70, 235, 120), width=8)
        for j, (x, y) in enumerate(ps):
            if j == certo:
                op.colar(img, bd.bolinha(j + 1, bd.VERDE, tam=96), x, y, op.pula(t / 0.35))
            else:
                op.colar(img, bd.bolinha(j + 1, (110, 110, 110), tam=60), x, y, 0.85)
        # pista no lugar da pergunta
        d = ImageDraw.Draw(img)
        d.text((540, 230), "PISTA:", font=b.font(b.F_BLACK, 70), fill=b.YELLOW, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        txt = r["pista"].upper()
        f = b.font(b.F_BLACK, 76)
        linhas = nd.wrap(d, txt, f, 1000)
        for i, l in enumerate(linhas):
            d.text((540, 350 + i * 90), l, font=f, fill=b.WHITE, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        lupa_grande(img, r, op.pula((t - 0.3) / 0.4))
        b.put_palito(img, "comemorando", 280, 150, 1800, -int(abs(14 * math.sin(t * 7))))
        yield s_zoom(img, 1.02 + 0.02 * t / dur).convert("RGB")


def final_base():
    img = s.fundo((25, 35, 90), (8, 10, 30), seed=5).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 330), "QUANTOS VOCÊ", 110, b.WHITE)
    s.texto(d, (540, 460), "ACHOU?", 150, bd.CIANO)
    d.rounded_rectangle([300, 545, 780, 655], 50, fill=b.WHITE, outline=b.NAVY, width=7)
    d.text((540, 600), f"__ / {len(PERG)}", font=b.font(b.F_BLACK, 80), fill=b.NAVY, anchor="mm")
    s.texto(d, (540, 760), "TEM 30 NO CANAL!", 80, b.YELLOW, max_w=900)
    b.selo(img, 540, 900, 1.3)
    b.put_palito(img, "apontando", 420, 540, 1500)
    return img


def final_frames(dur):
    bs = final_base()
    for n in range(int(dur * FPS)):
        yield s_zoom(bs, 1.0 + 0.05 * n / FPS / dur).convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = list(pergunta_frames(1, PERG[0], 3.0))
    ims = [fr[0], fr[40], fr[-10], list(resposta_frames(1, PERG[0], 1.5))[-1],
           list(pergunta_frames(3, PERG[2], 1.0))[-15], list(resposta_frames(2, PERG[1], 1.5))[-1],
           list(resposta_frames(3, PERG[2], 1.5))[-1], list(resposta_frames(4, PERG[3], 1.5))[-1],
           list(final_frames(1.0))[10]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_enigmas2_")
    sfx = op.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k, r in enumerate(PERG, 1):
        q = A(f"q{k}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, r, fala)), n=k, total=len(PERG))
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(int(COUNT)):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, r, fala):
            tl.frame(f)
        a = A(f"a{k}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, r, s.duracao(a) + 1.0):
            tl.frame(f)
            ultimo = f
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.2, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 0.6):
        tl.frame(f)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    if "--previa" in sys.argv:
        vozes()
        previa()
    else:
        main()
