"""Short "Enigmas visuais" (enigmas-1), do vídeo 63 (videos/63-enigmas-visuais).

Sem abertura (NOVO RITMO, 2026-11-17): a 1ª imagem já é o enigma, com a chamada na faixa vermelha.
4 enigmas do próprio longo (fácil, médio, médio, difícil), no mesmo estilo DETETIVE do longo: faixa vermelha com a
pergunta, cena do Google Flow com 4 personagens numerados, cronômetro de lupa e, na resposta, o número certo em
verde, os outros escurecidos e a PISTA em uma linha. Transição SPLASH. 30 a 50 s, fala final curta.
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import asyncio, json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageOps

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
LONGO = os.path.join(QP, "videos", "63-enigmas-visuais")
sys.path.insert(0, LONGO)
import build_enigmas as bd        # cenas, bolinhas e cores do longo
from build_enigmas import op, nd, eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-enigmas-1.mp4")
CHAMADA = "ACHE A PISTA! VOCÊ É DETETIVE?"   # frase própria do formato
MUSICA = os.path.join(QP, "musicas", "Sneaky Snitch.mp3")
COUNT = 5.0
ENIGMAS = [2, 11, 13, 21]          # números no enigmas.json do longo
R = {r["n"]: r for r in json.load(open(os.path.join(LONGO, "enigmas.json"), encoding="utf-8"))}
PERG = [R[n] for n in ENIGMAS]
FALAS = {
    "q1": "Ache a pista! Quem chegou da chuva?",
    "q2": "Quem está colando?",
    "q3": "Quem tocou a campainha e fugiu?",
    "q4": "A difícil: quem quebrou a janela?",
    "a1": "O quatro! Guarda-chuva pingando!",
    "a2": "O três! Cola na manga!",
    "a3": "O dois! Tênis com lama!",
    "a4": "O quatro! A luva!",
    "final": "Tem trinta enigmas no canal!",
}
CENA = (20, 470, 1060, 1055)       # 16:9 = 1040x585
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
        g = s.gradient(*bd.FUNDO).convert("RGBA")
        _cache["fundo"] = g
    return _cache["fundo"].copy()


def cena(r):
    k = ("cena", r["n"])
    if k not in _cache:
        _cache[k] = ImageOps.fit(bd.cena(r), (CENA[2] - CENA[0], CENA[3] - CENA[1])).convert("RGBA")
    return _cache[k]


def posicoes(r):
    w, h = CENA[2] - CENA[0], CENA[3] - CENA[1]
    ps = r.get("nums") or [[0.125 + 0.25 * i, 0.16] for i in range(4)]
    return [(CENA[0] + x * w, CENA[1] + y * h) for x, y in ps]


def faixas(r):
    w = CENA[2] - CENA[0]
    fx = r.get("faixas") or [[0.25 * i, 0.25 * (i + 1)] for i in range(4)]
    return [(CENA[0] + a * w, CENA[0] + c * w) for a, c in fx]


def topo(img, k, r):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 150, W, 350], fill=(215, 25, 30))
    d.rectangle([0, 346, W, 356], fill=(140, 10, 15))
    f = b.font(b.F_BLACK, 80)
    linhas = nd.wrap(d, r["pergunta"], f, 1000)
    y0 = 250 - (len(linhas) - 1) * 44
    for i, l in enumerate(linhas):
        d.text((540, y0 + i * 88), l, font=f, fill=b.YELLOW if i == len(linhas) - 1 else b.WHITE, anchor="mm",
               stroke_width=6, stroke_fill=(90, 0, 0))
    cor = bd.NIVEL_COR[r["nivel"]]
    d.rounded_rectangle([330, 380, 750, 445], 32, fill=cor, outline=b.WHITE, width=5)
    d.text((540, 413), f"ENIGMA {k}/{len(PERG)}", font=b.font(b.F_BLACK, 42), fill=b.WHITE, anchor="mm")


def moldura(img, r):
    x0, y0, x1, y1 = CENA
    ImageDraw.Draw(img).rounded_rectangle([x0 - 10, y0 - 10, x1 + 10, y1 + 10], 20, fill=b.WHITE)
    img.alpha_composite(cena(r), (x0, y0))


def timer(img, frac, t):
    cx, cy, rr = 540, 1260, 105
    d = ImageDraw.Draw(img)
    d.line([(cx + rr * 0.6, cy + rr * 0.6), (cx + rr * 1.25, cy + rr * 1.25)], fill=(70, 40, 20), width=36)
    d.ellipse([cx - rr - 14, cy - rr - 14, cx + rr + 14, cy + rr + 14], fill=(60, 60, 70))
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(220, 240, 255))
    if frac > 0.002:
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac,
                   fill=(40, 190, 100) if frac > 0.3 else b.RED)
    d.ellipse([cx - rr + 24, cy - rr + 24, cx + rr - 24, cy + rr - 24], fill=(235, 245, 255))
    n = math.ceil(frac * COUNT)
    d.text((cx, cy + 3), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, 96), fill=b.NAVY, anchor="mm")


def zoom(img, z):
    if abs(z - 1) < 1e-3:
        return img
    w, h = img.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def pergunta_frames(k, r, fala):
    total = fala + COUNT
    ps = posicoes(r)
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        te = t + (1.0 if k == 1 else 0.0)   # 1º enigma já inteiro no 1º quadro (sem abertura)
        img = fundo()
        topo(img, k, r)
        moldura(img, r)
        for j, (x, y) in enumerate(ps):
            op.colar(img, bd.bolinha(j + 1, b.RED, tam=78), x, y + 4 * math.sin(t * 3 + j),
                     op.pula((te - 0.2 - 0.1 * j) / 0.3))
        timer(img, frac, t)
        pose = "pensando" if frac > 0.3 else "assustado"
        b.put_palito(img, pose, 260, 170, 1600, int(6 * math.sin(t * (5 if pose == "pensando" else 16))))
        if k == 1:
            eg.faixa_gancho(img, 540, 1000, CHAMADA.replace("! ", "!\n"), t, max(2.5, fala), larg=900, size=60)
        yield zoom(img, 1.0 + 0.02 * t / total).convert("RGB")


def resposta_frames(k, r, dur):
    ps, fx = posicoes(r), faixas(r)
    certo = r["resposta"] - 1
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = fundo()
        topo(img, k, r)
        moldura(img, r)
        u = min(1.0, t / 0.35)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for j, (a, z) in enumerate(fx):
            if j != certo:
                dl.rectangle([a, CENA[1], z, CENA[3]], fill=(0, 0, 0, int(150 * u)))
        img.alpha_composite(lay)
        dd = ImageDraw.Draw(img)
        a, z = fx[certo]
        dd.rounded_rectangle([a + 3, CENA[1] + 3, z - 3, CENA[3] - 3], 16, outline=(60, 230, 110), width=8)
        for j, (x, y) in enumerate(ps):
            if j == certo:
                op.colar(img, bd.bolinha(j + 1, (30, 170, 70), tam=100), x, y, op.pula(t / 0.35))
            else:
                op.colar(img, bd.bolinha(j + 1, (110, 110, 110), tam=70), x, y, 0.85)
        sc = op.pula((t - 0.2) / 0.3)
        if sc > 0.02:
            txt = r["pista"].upper()
            lay = Image.new("RGBA", (960, 170), (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([5, 5, 955, 165], 50, fill=b.YELLOW, outline=b.NAVY, width=7)
            dl.text((480, 45), "PISTA:", font=b.font(b.F_BLACK, 44), fill=b.RED, anchor="mm")
            dl.text((480, 112), txt, font=nd.fit(dl, txt, 58, 900), fill=b.NAVY, anchor="mm")
            op.colar(img, lay, 540, 1230, sc)
        sc = eg.pula((t - 0.45) / 0.3)
        if sc > 0.02:
            op.colar(img, eg._faixa_sprite("+1 SE ACERTOU!", 640, 60, (40, 170, 70)), 600, 1400, sc)
        b.put_palito(img, "comemorando", 260, 170, 1600, -int(abs(14 * math.sin(t * 7))))
        yield zoom(img, 1.03 + 0.02 * t / dur).convert("RGB")


def final_base():
    img = s.fundo((215, 25, 30), (70, 5, 10), seed=5).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 330), "QUANTOS VOCÊ", 110, b.WHITE)
    s.texto(d, (540, 460), "ACERTOU?", 150, b.YELLOW)
    d.rounded_rectangle([300, 545, 780, 655], 50, fill=b.WHITE, outline=b.NAVY, width=7)
    d.text((540, 600), f"__ / {len(PERG)}", font=b.font(b.F_BLACK, 80), fill=b.NAVY, anchor="mm")
    d.rounded_rectangle([110, 690, 970, 830], 50, fill=b.NAVY, outline=b.WHITE, width=8)
    s.texto(d, (540, 760), "COMENTA SUA NOTA!", 66, b.WHITE, max_w=820)
    s.texto(d, (540, 900), "OS 30 ENIGMAS NO CANAL:", 58, b.WHITE, max_w=900)
    b.selo(img, 540, 1000, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1520)
    return img


def final_frames(dur):
    bs = final_base()
    for n in range(int(dur * FPS)):
        yield zoom(bs, 1.0 + 0.05 * n / FPS / dur).convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = list(pergunta_frames(1, PERG[0], 3.0))
    ims = [fr[0], fr[40], fr[-10], list(resposta_frames(1, PERG[0], 1.5))[-1],
           list(pergunta_frames(3, PERG[2], 1.0))[-15], list(resposta_frames(4, PERG[3], 1.5))[-1],
           list(final_frames(1.0))[10]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_enigmas1_")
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
        for f in resposta_frames(k, r, s.duracao(a) + 0.8):
            tl.frame(f)
            ultimo = f
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.2, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 0.7):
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
