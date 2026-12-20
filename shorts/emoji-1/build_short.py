"""Short "ACHE O EMOJI DIFERENTE" (emoji-1), do vídeo 66 (videos/66-emoji-diferente).

Mesmo formato do longo: grade branca de emojis iguais com UM diferente. 4 rodadas do longo, uma de cada nível
(gatinhos, carinhas com dentes, carinhas de boca aberta, carinhas suando), grade crescendo (4x4 até 7x8).
REGRA (Patrick, 2026-12-20): nada por cima da grade. A chamada fica no título acima da grade (não em faixa por
cima), o cronômetro e o Palito ficam embaixo dela. Sem abertura: a 1ª imagem já é a grade. Transição SPLASH.
Voz nova (automacao/voz.py). Fala final curta + "o quiz completo tá no canal".
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-emoji-1.mp4")
V66 = os.path.join(QP, "videos", "66-emoji-diferente")
R66 = {r["n"]: r for r in json.load(open(os.path.join(V66, "itens.json"), encoding="utf-8"))}
CHAMADA = "SE ACERTAR 4, VOCÊ É FERA!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Sneaky Snitch.mp3")
# (rodada do longo, colunas, linhas, segundos)
RODADAS = [(5, 4, 4, 4), (12, 5, 6, 5), (22, 6, 7, 6), (33, 7, 8, 7)]
NOMES = ["FÁCIL", "MÉDIO", "DIFÍCIL", "GÊNIO"]
CORES = [((0, 170, 150), (0, 80, 80)), ((255, 140, 30), (190, 60, 0)), ((220, 60, 140), (120, 20, 80)),
         ((60, 70, 220), (20, 20, 110))]
GRADE = (50, 395, 1030, 1260)
FALA_Q = ["Se acertar as quatro, você é fera! Ache o gatinho diferente!", "Agora as carinhas!",
          "Complicou! Procura!", "A última é de gênio!"]
FALA_R = ["Tava aqui, de olho fechado!", "Esse mostra os dentes!", "Esse tem sobrancelha!", "Achou? Esse tem sobrancelha!"]
FINAL = "Comenta quantos achou! O quiz completo tá no canal!"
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


def rodada(k):
    n, cols, rows, count = RODADAS[k]
    r = dict(R66[n])
    rnd = random.Random(100 + k)
    r.update(cols=cols, rows=rows, count=count, pos=[rnd.randrange(cols), rnd.randrange(rows)])
    return r


def emoji(nome, tam):
    key = ("e", nome, tam)
    if key not in _cache:
        im = Image.open(os.path.join(V66, "assets", "emoji", nome + ".png")).convert("RGBA")
        f = tam / max(im.size)
        _cache[key] = im.resize((max(1, int(im.width * f)), max(1, int(im.height * f))), Image.LANCZOS)
    return _cache[key]


def colar(img, spr, cx, cy, sc=1.0):
    if sc <= 0.02:
        return
    w, h = max(1, int(spr.width * sc)), max(1, int(spr.height * sc))
    im = spr if abs(sc - 1) < 1e-3 else spr.resize((w, h), Image.BILINEAR)
    img.alpha_composite(im, (int(cx - w / 2), int(cy - h / 2)))


def celulas(r):
    x0, y0, x1, y1 = GRADE
    cel = min((x1 - x0 - 40) / r["cols"], (y1 - y0 - 40) / r["rows"])
    gx, gy = (x0 + x1) / 2 - cel * r["cols"] / 2, (y0 + y1) / 2 - cel * r["rows"] / 2
    return cel, lambda c, l: (gx + cel * (c + 0.5), gy + cel * (l + 0.5))


def base(k, titulo, cor=b.WHITE):
    key = ("base", k, titulo)
    if key not in _cache:
        img = s.fundo(*CORES[k], seed=k + 66).convert("RGBA")
        d = ImageDraw.Draw(img)
        b.selo(img, 540, 170, 1.0)
        s.texto(d, (540, 268), titulo, 64, cor, max_w=1000)
        s.pilula(d, 540, 350, f"NÍVEL {NOMES[k]}  •  {k + 1}/4", b.NAVY, size=38, pad=30, h=66)
        d.rounded_rectangle([GRADE[0] + 6, GRADE[1] + 10, GRADE[2] + 6, GRADE[3] + 10], 40, fill=(0, 0, 0, 70))
        d.rounded_rectangle(GRADE, 40, fill=b.WHITE, outline=b.NAVY, width=7)
        _cache[key] = img
    return _cache[key].copy()


def grade(img, r, t=9.0):
    cel, p = celulas(r)
    tam = int(cel * 0.8)
    for c in range(r["cols"]):
        for l in range(r["rows"]):
            sc = eg.pula((t - (c + l) * 0.03) / 0.3) if t < 0.9 else 1.0
            colar(img, emoji(r["dif"] if [c, l] == list(r["pos"]) else r["base"], tam), *p(c, l), sc)


def relogio(img, frac, count, t):
    cx, cy, rr = 250, 1460, 95
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 10, cy - rr - 10, cx + rr + 10, cy + rr + 10], fill=b.WHITE)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(30, 30, 60))
    if frac > 0.002:
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac,
                   fill=(40, 200, 100) if frac > 0.3 else b.RED)
    d.ellipse([cx - rr + 22, cy - rr + 22, cx + rr - 22, cy + rr - 22], fill=(18, 16, 40))
    n = math.ceil(frac * count)
    d.text((cx, cy + 3), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, 90), fill=b.WHITE, anchor="mm")


def pergunta_frames(k, fala):
    r = rodada(k)
    total = fala + r["count"]
    titulo = CHAMADA if k == 0 else "ACHE O DIFERENTE!"
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / r["count"]
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE)
        grade(img, r, t + (1.0 if k == 0 else 0.0))   # 1ª já inteira no 1º quadro
        relogio(img, frac, r["count"], t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, 270, 620, 1580, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = rodada(k)
    cel, p = celulas(r)
    cx, cy = p(*r["pos"])
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, "ACHOU? +1 PONTO!", (90, 255, 140))
        grade(img, r)
        u = min(1.0, t / 0.3)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        dd.rounded_rectangle(GRADE, 40, fill=(20, 20, 40, int(165 * u)))
        rr = cel * (0.62 + 0.06 * math.sin(t * 7))
        dd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(0, 0, 0, 0))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(60, 220, 100), width=max(6, int(cel * 0.09)))
        colar(img, emoji(r["dif"], int(cel * 0.8)), cx, cy, 1 + 0.25 * eg.pula(t / 0.4))
        relogio(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", 270, 620, 1580, -int(abs(20 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(120 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def final_frames(dur):
    img = s.fundo((60, 70, 220), (20, 20, 110), seed=3).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 360), "QUANTOS", 110, b.WHITE)
    s.texto(d, (540, 490), "VOCÊ ACHOU?", 120, b.YELLOW)
    d.rounded_rectangle([110, 610, 970, 750], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 680), "COMENTA AÍ!", 80, b.WHITE, max_w=820)
    s.texto(d, (540, 860), "40 RODADAS NO CANAL:", 60, b.WHITE, max_w=900)
    b.selo(img, 540, 960, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1500)
    for n in range(int(dur * FPS)):
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 2, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0], pf[int(3.5 * FPS)], list(resposta_frames(k, 1.5))[-1]]
    ims.append(list(final_frames(0.5))[5])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_emoji_")
    sfx = b.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k in range(4):
        q = A(f"q{k + 1}.mp3")
        fala = s.duracao(q) + 0.2
        count = RODADAS[k][3]
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, fala)), n=k + 1, total=4)
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(count):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, fala):
            tl.frame(f)
        a = A(f"a{k + 1}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, s.duracao(a) + 0.6):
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
    previa() if "--previa" in sys.argv else main()
