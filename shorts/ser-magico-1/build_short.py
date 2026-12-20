"""Short "QUAL SER MÁGICO VOCÊ É?" (ser-magico-1), do vídeo 67 (videos/67-ser-magico), pensado para as meninas.

Mesmo formato do longo: 4 cartinhas (2x2) com emoji + nome e o SÍMBOLO embaixo (💖 unicórnio, 💧 sereia,
🍀 fada, ⭐ princesa). 4 rodadas do longo (sobremesa, cor, bichinho, poder); no fim a tela com o que cada
símbolo quer dizer, e a pessoa comenta o resultado.
REGRA (Patrick, 2026-12-20): nada por cima das cartinhas; a chamada fica no título do topo.
Sem abertura: a 1ª imagem já são as cartinhas. Transição SPLASH. Voz nova (automacao/voz.py).
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg
sys.path.insert(0, os.path.join(QP, "videos", "05-nao-diga-o-mesmo"))
from build_naodiga import wrap, fit
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-ser-magico-1.mp4")
V67 = os.path.join(QP, "videos", "67-ser-magico")
R67 = {r["n"]: r for r in json.load(open(os.path.join(V67, "itens.json"), encoding="utf-8"))}
CHAMADA = "DESCUBRA QUEM VOCÊ É!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Carefree.mp3")
RODADAS = [1, 13, 18, 32]
COUNT = 5
CORES = [((255, 150, 205), (220, 90, 170)), ((190, 160, 255), (130, 90, 220)), ((140, 220, 195), (60, 170, 140)),
         ((165, 200, 255), (95, 135, 230))]
ROXO = (90, 40, 130)
SER = [("1f496", "1f984", "UNICÓRNIO"), ("1f4a7", "1f9dc-200d-2640", "SEREIA"), ("1f340", "1f9da-200d-2640", "FADA"),
       ("2b50", "1f478", "PRINCESA")]
POS = [(290, 610), (790, 610), (290, 1075), (790, 1075)]   # centro das 4 cartinhas (2x2)
CW, CH = 430, 380
FALA_Q = ["Descubra quem você é! Escolha uma sobremesa e anote o símbolo!", "Sua cor favorita!",
          "Um bichinho!", "E um superpoder!"]
FALA_R = ["Anotou?", "Anota aí!", "Já anotou?", "Qual símbolo apareceu mais?"]
FINAL = "Comenta qual ser mágico você é!"
_cache = {}


def textos():
    t = {"final": FINAL}
    for k in range(4):
        t[f"q{k + 1}"] = FALA_Q[k]
        t[f"a{k + 1}"] = FALA_R[k]
    return t


def vozes():
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in textos().items():
        if not os.path.exists(A(f"{k}.mp3")):
            falar(txt, A(f"{k}.mp3"))
            print("voz", k, "-", txt, flush=True)


def emoji(nome, tam):
    key = ("e", nome, tam)
    if key not in _cache:
        im = Image.open(os.path.join(V67, "assets", "emoji", nome + ".png")).convert("RGBA")
        f = tam / max(im.size)
        _cache[key] = im.resize((max(1, int(im.width * f)), max(1, int(im.height * f))), Image.LANCZOS)
    return _cache[key]


def colar(img, spr, cx, cy, sc=1.0):
    if sc <= 0.02:
        return
    w, h = max(1, int(spr.width * sc)), max(1, int(spr.height * sc))
    im = spr if abs(sc - 1) < 1e-3 else spr.resize((w, h), Image.BILINEAR)
    img.alpha_composite(im, (int(cx - w / 2), int(cy - h / 2)))


def carta(c):
    key = ("c", c["emoji"], c["nome"])
    if key not in _cache:
        cv = Image.new("RGBA", (CW + 20, CH + 20), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([10, 18, CW + 10, CH + 18], 44, fill=(60, 20, 80, 80))
        d.rounded_rectangle([10, 10, CW + 10, CH + 10], 44, fill=b.WHITE, outline=ROXO, width=7)
        e = emoji(c["emoji"], 200)
        cv.alpha_composite(e, (CW // 2 + 10 - e.width // 2, 135 - e.height // 2))
        f = b.font(b.F_BLACK, 46)
        linhas = wrap(d, c["nome"], f, CW - 40)
        if len(linhas) == 1:
            f = fit(d, c["nome"], 52, CW - 40)
        y0 = 290 - (len(linhas) - 1) * f.size * 0.55
        for i, l in enumerate(linhas[:2]):
            d.text((CW / 2 + 10, y0 + i * f.size * 1.1), l, font=f, fill=ROXO, anchor="mm")
        _cache[key] = cv
    return _cache[key]


def simbolo(img, nome, cx, cy, sc=1.0):
    key = ("s", nome)
    if key not in _cache:
        cv = Image.new("RGBA", (130, 130), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.ellipse([5, 5, 125, 125], fill=b.WHITE, outline=ROXO, width=6)
        e = emoji(nome, 80)
        cv.alpha_composite(e, (65 - e.width // 2, 65 - e.height // 2))
        _cache[key] = cv
    colar(img, _cache[key], cx, cy, sc)


def base(k, titulo, cor):
    key = ("base", k, titulo)
    if key not in _cache:
        img = s.fundo(*CORES[k], seed=k + 67).convert("RGBA")
        d = ImageDraw.Draw(img)
        b.selo(img, 540, 170, 1.0)
        s.texto(d, (540, 268), titulo, 66, cor, max_w=1000)
        s.pilula(d, 540, 355, R67[RODADAS[k]]["tela"], ROXO, size=40, pad=30, h=70)
        _cache[key] = img
    return _cache[key].copy()


def cartas(img, k, t, pulo=0.0):
    r = R67[RODADAS[k]]
    for i, c in enumerate(r["cartas"]):
        sc = eg.pula((t - i * 0.1) / 0.35)
        x, y = POS[i]
        colar(img, carta(c), x, y + 5 * math.sin(t * 2 + i), sc)
        if sc > 0.5:
            simbolo(img, c["simbolo"], x, y + CH / 2 + 10, sc * (1 + 0.3 * pulo * abs(math.sin(t * 6 + i))))


def barra(img, frac, t):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 120, 1340, 960, 1400
    d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], 36, fill=b.WHITE)
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(230, 220, 240))
    if frac > 0.01:
        d.rounded_rectangle([x0, y0, x0 + (x1 - x0) * frac, y1], 30, fill=(180, 90, 230) if frac > 0.3 else (240, 60, 120))
    n = math.ceil(frac * COUNT)
    d.text((540, 1372), f"ESCOLHA UMA!  {n}" if n > 0 else "ANOTA O SÍMBOLO!", font=b.font(b.F_BLACK, 40),
           fill=(60, 20, 90), anchor="mm")


def pergunta_frames(k, fala):
    total = fala + COUNT
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        img = base(k, CHAMADA if k == 0 else "ESCOLHA E ANOTE!", b.YELLOW if k == 0 else b.WHITE)
        cartas(img, k, t + (1.0 if k == 0 else 0.0))
        barra(img, frac, t)
        b.put_palito(img, "pensando" if frac > 0.3 else "apontando", 180, 540, 1640, int(5 * math.sin(t * 5)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, "ANOTA O SÍMBOLO!", (255, 240, 120))
        cartas(img, k, t + 9, pulo=min(1, t / 0.3))
        barra(img, 0.0, t)
        b.put_palito(img, "comemorando", 180, 540, 1640, -int(abs(16 * math.sin(t * 7))))
        yield img.convert("RGB")


def final_frames(dur):
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = s.fundo((255, 120, 190), (170, 60, 160), seed=5).convert("RGBA")
        d = ImageDraw.Draw(img)
        s.texto(d, (540, 300), "MAIS ANOTOU?", 100, b.YELLOW)
        s.texto(d, (540, 400), "VOCÊ É...", 80, b.WHITE)
        for i, (sim, emo, nome) in enumerate(SER):
            y = 560 + i * 200
            sc = eg.pula((t - i * 0.15) / 0.35)
            simbolo(img, sim, 200, y, sc)
            b.text_outline(d, (310, y), "=", b.font(b.F_BLACK, 80), b.WHITE, w=8)
            colar(img, emoji(emo, 150), 440, y, sc)
            if sc > 0.3:
                b.text_outline(d, (530, y), nome, b.font(b.F_BLACK, 78), b.WHITE, outline=ROXO, w=8, anchor="lm")
        d.rounded_rectangle([140, 1240, 940, 1360], 50, fill=b.RED, outline=b.WHITE, width=7)
        s.texto(d, (540, 1300), "COMENTA O SEU!", 66, b.WHITE, max_w=760)
        b.put_palito(img, "apontando", 200, 540, 1600, int(5 * math.sin(t * 5)))
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 1, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[int(2.5 * FPS)], list(resposta_frames(k, 1.0))[20]]
    ims.append(list(final_frames(1.5))[-1])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_magico_")
    sfx = b.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k in range(4):
        q = A(f"q{k + 1}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, fala)), n=k + 1, total=4)
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(COUNT):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, fala):
            tl.frame(f)
        a = A(f"a{k + 1}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, s.duracao(a) + 0.8):
            tl.frame(f)
            ultimo = f
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.3, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 2.5):
        tl.frame(f)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    previa() if "--previa" in sys.argv else main()
