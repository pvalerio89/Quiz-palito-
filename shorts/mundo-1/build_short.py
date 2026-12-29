"""Short "VOLTA AO MUNDO" (mundo-1), do vídeo 72 (videos/72-volta-ao-mundo).

Mesmo estilo AEROPORTO do longo: céu de dia com nuvens andando, a pergunta num cartão de embarque (canhoto colorido
com a bandeira/emoji), as 3 alternativas num painel de partidas preto com letras amarelas, e a janelinha do avião com a
contagem. Uma pergunta de cada NÍVEL do longo (fácil, médio, difícil, impossível), a pill do nível muda de cor.
Na resposta a certa fica verde "CONFIRMADO" e as outras "CANCELADO" (nada por cima, Patrick 2026-12-20).
Sem abertura: a 1ª imagem já é a pergunta. Transição SPLASH. Voz nova (automacao/voz.py).
Termina na última resposta (sem despedida, 28/12).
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
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-mundo-1.mp4")
V72 = os.path.join(QP, "videos", "72-volta-ao-mundo")
R72 = {r["n"]: r for r in json.load(open(os.path.join(V72, "itens.json"), encoding="utf-8"))}
CHAMADA = "SE ACERTAR 4, VOCÊ É FERA!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Wallpaper.mp3")
PERG = [6, 14, 21, 31]                  # bandeira da Argentina, 26 estados, Camberra, Nepal (1 de cada nível)
COUNT = [4, 4, 4, 5]
FALA_Q = ["Se acertar quatro, você é fera! Qual vizinho do Brasil tem essa bandeira?",
          "Nível médio: quantos estados o Brasil tem, sem contar o Distrito Federal?",
          "Nível difícil: qual é a capital da Austrália?",
          "Nível impossível! A única bandeira que não é retangular é de qual país?"]
FALA_R = ["Argentina!", "Vinte e seis!", "Camberra! Não é Sydney!", "Nepal!"]
CEU = {1: ((90, 180, 250), (200, 235, 255)), 2: ((60, 140, 230), (170, 215, 250)),
       3: ((235, 130, 70), (255, 205, 140)), 4: ((70, 40, 140), (230, 110, 120))}
NIVEL_COR = {1: (40, 170, 80), 2: (240, 175, 20), 3: (235, 100, 30), 4: (210, 30, 60)}
NAVY, AMBAR, QUADRO, VERDE = (20, 35, 75), (255, 200, 40), (22, 24, 32), (40, 175, 80)
OP_Y, OP_H = (840, 1020, 1200), 160
JAN = (250, 1560, 120)
_cache = {}


def textos():
    t = {}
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
        im = Image.open(os.path.join(V72, "assets", "emoji", nome + ".png")).convert("RGBA")
        f = tam / max(im.size)
        _cache[key] = im.resize((max(1, int(im.width * f)), max(1, int(im.height * f))), Image.LANCZOS)
    return _cache[key]


def wrap(d, txt, f, maxw):
    ls, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            ls.append(cur)
            cur = w
    return ls + [cur]


def nuvem(tam):
    key = ("nv", tam)
    if key not in _cache:
        im = Image.new("RGBA", (tam, tam // 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        h = tam // 2
        for x, rr in ((0.25, 0.32), (0.45, 0.45), (0.68, 0.36), (0.82, 0.25)):
            r = int(h * rr * 1.1)
            d.ellipse([tam * x - r, h - 10 - 2 * r, tam * x + r, h - 10], fill=(255, 255, 255, 215))
        d.rounded_rectangle([int(tam * 0.08), h - 40, int(tam * 0.95), h - 5], 18, fill=(255, 255, 255, 215))
        _cache[key] = im
    return _cache[key]


NUVENS = [(360, 300, 20), (300, 760, 30), (420, 1420, 16), (280, 1820, 26)]


def base(k, titulo, cor, t):
    r = R72[PERG[k]]
    p = r["parte"]
    key = ("base", k, titulo)
    if key not in _cache:
        img = b.gradient(*CEU[p]).convert("RGBA")
        img = img.resize((W, H)) if img.size != (W, H) else img
        _cache[key] = img
    img = _cache[key].copy()
    for j, (tam, y, vel) in enumerate(NUVENS):
        x = int((j * 330 + vel * t) % (W + 500)) - 420
        img.alpha_composite(nuvem(tam), (x, y))
    key2 = ("top", k, titulo)
    if key2 not in _cache:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        b.selo(lay, 540, 150, 1.0)
        s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
        nn = f"NÍVEL {p}: {r['parte_nome']}" + ("  ·  VALE 2" if r["vale"] == 2 else "")
        s.pilula(d, 540, 365, nn, NIVEL_COR[p], size=40, pad=30, h=70)
        # cartão de embarque
        d.rounded_rectangle([50, 440, 1040, 800], 36, fill=(0, 0, 0, 70))
        d.rounded_rectangle([40, 425, 1030, 785], 36, fill=(252, 252, 248))
        d.rounded_rectangle([40, 425, 300, 785], 36, fill=NIVEL_COR[p])
        d.rectangle([270, 425, 300, 785], fill=NIVEL_COR[p])
        for y in range(440, 775, 32):
            d.line([(302, y), (302, y + 16)], fill=(150, 150, 160), width=5)
        d.ellipse([60, 495, 280, 715], fill=b.WHITE, outline=NAVY, width=6)
        e = emoji(r["emoji"], 185 if r.get("bandeira") else 150)
        lay.alpha_composite(e, (170 - e.width // 2, 605 - e.height // 2))
        d.text((340, 465), f"CARTÃO DE EMBARQUE · VOO QP{r['n']:03d}", font=b.font(b.F_BOLD, 26), fill=(120, 125, 140), anchor="lm")
        for tam in (60, 54, 48, 44):
            f = b.font(b.F_BLACK, tam)
            ls = wrap(d, r["pergunta"], f, 680)
            if len(ls) <= 4 and all(d.textlength(x, font=f) <= 680 for x in ls):
                break
        lh = int(f.size * 1.15)
        y = 625 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((675, y), ln, font=f, fill=NAVY, anchor="mm")
            y += lh
        _cache[key2] = lay
    img.alpha_composite(_cache[key2])
    return img


def opcoes(img, r, t, estados=None):
    d = ImageDraw.Draw(img)
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.6 or (t < 0.05) else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.1 * i) / 0.3))))
        dx = int((1 - u) * -1100)
        y0 = OP_Y[i]
        fill = VERDE if st == "certo" else QUADRO
        if st == "certo":
            d.rounded_rectangle([28 + dx, y0 - 12, 1052 + dx, y0 + OP_H + 12], 40, fill=(255, 240, 120))
        d.rounded_rectangle([40 + dx, y0, 1040 + dx, y0 + OP_H], 30, fill=fill, outline=b.WHITE if st == "certo" else (70, 75, 90), width=6)
        d.rounded_rectangle([60 + dx, y0 + 18, 170 + dx, y0 + OP_H - 18], 14, fill=(45, 48, 60))
        d.line([(60 + dx, y0 + OP_H / 2), (170 + dx, y0 + OP_H / 2)], fill=(15, 15, 20), width=4)
        apag = st == "errado"
        d.text((115 + dx, y0 + OP_H / 2), "ABC"[i], font=b.font(b.F_BLACK, 80),
               fill=(110, 100, 60) if apag else (b.WHITE if st == "certo" else AMBAR), anchor="mm")
        f = b.font(b.F_BLACK, 68)
        while d.textlength(txt, font=f) > 600 and f.size > 36:
            f = b.font(b.F_BLACK, f.size - 2)
        d.text((200 + dx, y0 + OP_H / 2), txt, font=f, fill=(110, 100, 60) if apag else (b.WHITE if st == "certo" else AMBAR), anchor="lm")
        if st:
            lab, c = ("CONFIRMADO", b.WHITE) if st == "certo" else ("CANCELADO", (200, 70, 70))
            d.text((1015 + dx, y0 + OP_H / 2), lab, font=b.font(b.F_BLACK, 34), fill=c, anchor="rm")


def janela(img, frac, count, t):
    cx, cy, rr = JAN
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - rr - 26, cy - rr - 34, cx + rr + 26, cy + rr + 34], 100, fill=(235, 238, 245), outline=(150, 155, 170), width=6)
    d.rounded_rectangle([cx - rr + 4, cy - rr - 4, cx + rr - 4, cy + rr + 4], 90, fill=(120, 190, 250))
    if frac > 0.002:
        d.arc([cx - rr - 16, cy - rr - 24, cx + rr + 16, cy + rr + 24], -90, -90 + 360 * frac,
              fill=AMBAR if frac >= 0.3 else b.RED, width=14)
    n = math.ceil(frac * count)
    d.text((cx, cy), str(n), font=b.font(b.F_BLACK, 130), fill=b.WHITE if frac >= 0.3 else b.RED, anchor="mm",
           stroke_width=7, stroke_fill=NAVY)


def pergunta_frames(k, fala):
    r = R72[PERG[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "VOLTA AO MUNDO"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE, t)
        opcoes(img, r, t if k > 0 else 9)          # 1º quadro = capa limpa
        janela(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, 470, 780, 1860, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R72[PERG[k]]
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(3)]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, r["opcoes"][c] + "!", (90, 255, 140), t + 9)
        opcoes(img, r, t, est)
        janela(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", 470, 780, 1860, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 1, 2, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0] if k == 0 else pf[int(3.0 * FPS)], list(resposta_frames(k, 1.0))[-1]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_mundo_")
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
        for n in range(COUNT[k]):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, fala):
            tl.frame(f)
        a = A(f"a{k + 1}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, s.duracao(a) + 0.9):
            tl.frame(f)
            ultimo = f
    # 28/12: termina na última resposta, sem tela de despedida (o Short "dá a volta"; análise 28/12)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    vozes() if "--vozes" in sys.argv else (previa() if "--previa" in sys.argv else main())
