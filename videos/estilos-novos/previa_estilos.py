"""Prévia de 4 ESTILOS NOVOS para variar os vídeos (pedido do Patrick, 2026-12-05).

Gera uma prancha 2x2 por estilo (abertura, pergunta, resposta, momento especial) + um comparativo.
Uso:  py -3 videos/estilos-novos/previa_estilos.py [pasta_saida]
Fontes: usa Anton / Bangers / Patrick Hand / Permanent Marker / Rubik (Google Fonts, OFL) da pasta
videos/estilos-novos/fontes/ se existirem; senão cai para Segoe/DejaVu.
"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
QP = os.path.abspath(os.path.join(AQUI, "..", ".."))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "previa")
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
FD = os.path.join(AQUI, "fontes")
FALLBACK = ["C:/Windows/Fonts/seguibl.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def font(name, size):
    for p in [os.path.join(FD, name)] + FALLBACK:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


ANTON = "Anton.ttf"; BANG = "Bangers.ttf"; HAND = "PatrickHand.ttf"; MARK = "Marker.ttf"; RUBIK = "RubikXB.ttf"
NAVY = (18, 32, 84); WHITE = (255, 255, 255); YELLOW = (255, 206, 40); ORANGE = (255, 140, 0)
GREEN = (40, 190, 90); RED = (235, 50, 50)


def foto(rel):
    return Image.open(os.path.join(QP, rel)).convert("RGB")


def cover(im, w, h):
    return ImageOps.fit(im, (w, h), Image.LANCZOS)


def palito(pose, height, borda=True, rosto=None):
    im = Image.open(os.path.join(QP, "personagem", "poses", f"pose-{pose}.png")).convert("RGBA")
    im = im.crop(im.getbbox())
    r = height / im.height
    im = im.resize((int(im.width * r), height), Image.LANCZOS)
    if not borda:
        return im
    pad = 22
    c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    c.paste(im, (pad, pad), im)
    a = c.getchannel("A").point(lambda v: 255 if v > 20 else 0)
    ol = a.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.5))
    out = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 255)); sh.putalpha(ol.filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.45))
    out.alpha_composite(sh)
    wh = Image.new("RGBA", c.size, WHITE + (255,)); wh.putalpha(ol)
    out.alpha_composite(wh); out.alpha_composite(c)
    return out


def put(img, sprite, cx, bottom):
    img.paste(sprite, (int(cx - sprite.width / 2), int(bottom - sprite.height)), sprite)


def txt(d, xy, s, f, fill, stroke=0, sc=NAVY, anchor="mm", spacing=6):
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor, spacing=spacing, align="center")


def selo(img, cx, cy, s=1.0, dark=False):
    d = ImageDraw.Draw(img)
    f = font(RUBIK, int(44 * s))
    w1, w2 = d.textlength("QUIZ ", font=f), d.textlength("PALITO", font=f)
    pw, ph = w1 + w2 + 60 * s, 78 * s
    x0, y0 = cx - pw / 2, cy - ph / 2
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], int(ph / 2), fill=NAVY if dark else WHITE, outline=WHITE if dark else NAVY, width=max(3, int(5 * s)))
    tx = cx - (w1 + w2) / 2
    d.text((tx, cy), "QUIZ ", font=f, fill=ORANGE, anchor="lm")
    d.text((tx + w1, cy), "PALITO", font=f, fill=WHITE if dark else NAVY, anchor="lm")


def check(d, cx, cy, size, cor, w=None):
    w = w or max(6, size // 6)
    d.line([(cx - size * 0.45, cy), (cx - size * 0.12, cy + size * 0.35), (cx + size * 0.5, cy - size * 0.4)], fill=cor, width=w, joint="curve")


def estrela(d, cx, cy, r, cor):
    pts = [(cx + (r if k % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + k * 36)),
            cy + (r if k % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(pts, fill=cor)


def glow(img, box, color, r=40, radius=30):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle(box, radius, fill=color + (200,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r)))


# ---------------------------------------------------------------- ESTILO 1: SHOW NO PALCO
def palco_bg(luz=1.0):
    img = Image.new("RGBA", (W, H), (8, 10, 40, 255))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for cx, col in [(300, (90, 60, 255)), (960, (0, 170, 255)), (1620, (255, 60, 200))]:
        d.polygon([(cx - 40, -10), (cx + 40, -10), (cx + 330, H), (cx - 330, H)], fill=col + (int(70 * luz),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(img)
    d.ellipse([360, 900, 1560, 1180], fill=(30, 40, 110, 255), outline=(0, 200, 255, 255), width=6)
    for i in range(46):  # luzinhas da plateia
        x = 40 + i * 42
        d.ellipse([x, 1040, x + 10, 1050], fill=(255, 220, 120, 160))
    return img


ESCADA = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]


def escada(img, atual, x0=1590):
    d = ImageDraw.Draw(img)
    f = font(ANTON, 34)
    d.rounded_rectangle([x0, 120, x0 + 290, 900], 24, fill=(10, 14, 60, 230), outline=(0, 200, 255, 255), width=4)
    for i, n in enumerate(reversed(ESCADA)):
        nivel = 15 - i
        y = 150 + i * 49
        cor = (120, 130, 190)
        if nivel in (5, 10, 15):
            cor = YELLOW
        if nivel == atual:
            d.rounded_rectangle([x0 + 14, y - 4, x0 + 276, y + 40], 20, fill=ORANGE)
            cor = WHITE
        elif nivel < atual:
            cor = GREEN
        d.text((x0 + 40, y + 18), f"NÍVEL {n}", font=f, fill=cor, anchor="lm")
        if nivel in (5, 10, 15):
            estrela(d, x0 + 250, y + 18, 15, cor)


def losango(d, box, letra, texto, fill, edge, tc=WHITE):
    x0, y0, x1, y1 = box
    m = (y1 - y0) // 2
    pts = [(x0, y0 + m), (x0 + 40, y0), (x1 - 40, y0), (x1, y0 + m), (x1 - 40, y1), (x0 + 40, y1)]
    d.polygon(pts, fill=fill, outline=edge, width=5)
    d.text((x0 + 70, y0 + m), letra + ":", font=font(ANTON, 50), fill=YELLOW, anchor="lm")
    d.text((x0 + 130, y0 + m), texto, font=font(ANTON, 50), fill=tc, anchor="lm")


def show_pergunta(revela=False, nivel=7):
    img = palco_bg(0.7)
    d = ImageDraw.Draw(img)
    escada(img, nivel)
    put(img, palito("apontando" if not revela else "comemorando", 430), 230, 900)
    d = ImageDraw.Draw(img)
    # pergunta
    d.polygon([(420, 420), (470, 340), (1520, 340), (1570, 420), (1520, 500), (470, 500)], fill=(14, 22, 90), outline=(0, 200, 255), width=6)
    txt(d, (995, 420), "Qual é o MAIOR planeta do Sistema Solar?", font(ANTON, 62), WHITE)
    ops = [("A", "TERRA"), ("B", "JÚPITER"), ("C", "SATURNO"), ("D", "NETUNO")]
    for i, (l, t) in enumerate(ops):
        bx = 420 + (i % 2) * 580; by = 560 + (i // 2) * 130
        ok = revela and l == "B"
        losango(d, (bx, by, bx + 560, by + 104), l, t, (30, 160, 70) if ok else (14, 22, 90), YELLOW if ok else (0, 200, 255))
    if not revela:
        # relógio
        d.ellipse([920, 120, 1070, 270], fill=(14, 22, 90), outline=YELLOW, width=8)
        d.arc([920, 120, 1070, 270], -90, 150, fill=ORANGE, width=14)
        txt(d, (995, 195), "8", font(ANTON, 80), WHITE)
        txt(d, (700, 200), "VALENDO\nNÍVEL 7!", font(ANTON, 52), YELLOW, 4, NAVY)
    else:
        txt(d, (995, 200), "RESPOSTA CERTA!", font(ANTON, 110), YELLOW, 6, NAVY)
        txt(d, (995, 860), "SOBE PRO NÍVEL 8!", font(ANTON, 54), WHITE, 4, NAVY)
    selo(img, 1735, 60, 0.75, dark=True)
    return img


def show_abertura():
    img = palco_bg(1.0)
    d = ImageDraw.Draw(img)
    put(img, palito("acenando", 560), 960, 960)
    d = ImageDraw.Draw(img)
    txt(d, (960, 170), "15 NÍVEIS.", font(ANTON, 140), WHITE, 6, (60, 20, 160))
    txt(d, (960, 310), "ATÉ ONDE VOCÊ CHEGA?", font(ANTON, 96), YELLOW, 6, (60, 20, 160))
    selo(img, 960, 1010, 1.0, dark=True)
    return img


def show_especial():
    img = palco_bg(0.4)
    d = ImageDraw.Draw(img)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([560, 120, 1360, 1000], fill=(255, 255, 200, 70))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(60)))
    put(img, palito("pensando", 520), 960, 1000)
    d = ImageDraw.Draw(img)
    txt(d, (960, 150), "PARADA SEGURA!", font(ANTON, 130), YELLOW, 6, (60, 20, 160))
    txt(d, (960, 290), "Chegou no nível 10? Comenta \"10\" aí embaixo!", font(ANTON, 56), WHITE, 4, NAVY)
    return img


# ---------------------------------------------------------------- ESTILO 2: FOTO GIGANTE
def pixel(im, n):
    small = im.resize((n, int(n * im.height / im.width)), Image.BILINEAR)
    return small.resize(im.size, Image.NEAREST)


def barra_inferior(img, texto, cor=(0, 0, 0)):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in range(640, H):
        d.line([(0, y), (W, y)], fill=cor + (int(230 * (y - 640) / 440),))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.text((90, 960), texto, font=font(BANG, 96), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))


def foto_frame(estagio):
    base = cover(foto("videos/13-animal-pela-foto/fotos/tamandua-bandeira.jpg"), W, H)
    if estagio == 0:
        im = pixel(base, 26)
    elif estagio == 1:
        im = pixel(base, 70)
    else:
        im = base
    img = im.convert("RGBA")
    d = ImageDraw.Draw(img)
    if estagio < 2:
        barra_inferior(img, "QUE ANIMAL É ESSE?")
        d = ImageDraw.Draw(img)
        # pontos que caem
        pts = 3 if estagio == 0 else 2
        d.rounded_rectangle([1460, 40, 1880, 150], 55, fill=(0, 0, 0, 170))
        d.text((1670, 95), f"VALE {pts} PONTOS", font=font(BANG, 64), fill=YELLOW, anchor="mm")
        # anel do tempo
        d.ellipse([1690, 880, 1850, 1040], outline=(255, 255, 255, 90), width=14)
        d.arc([1690, 880, 1850, 1040], -90, 200 if estagio == 0 else 60, fill=YELLOW, width=14)
        d.text((1770, 960), "6" if estagio == 0 else "3", font=font(BANG, 80), fill=WHITE, anchor="mm")
        p = palito("pensando", 300)
        img.paste(p, (40, -40 + 40), p) if False else None
        put(img, p, 1520, H + 30)
    else:
        barra_inferior(img, "TAMANDUÁ-BANDEIRA", (10, 60, 20))
        d = ImageDraw.Draw(img)
        d.text((92, 870), "ACERTOU COM A FOTO BORRADA? +3", font=font(BANG, 56), fill=YELLOW, anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
        st = Image.new("RGBA", (520, 200), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([8, 8, 512, 192], 30, outline=(40, 220, 90), width=14)
        sd.text((260, 100), "ACERTOU?", font=font(BANG, 120), fill=(40, 220, 90), anchor="mm")
        st = st.rotate(12, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(st, (1320, 60))
        put(img, palito("comemorando", 330), 1700, H + 30)
    selo(img, 200, 70, 0.7)
    return img


def foto_abertura():
    fotos = ["videos/13-animal-pela-foto/fotos/ornitorrinco.jpg", "videos/13-animal-pela-foto/fotos/axolote.jpg",
             "videos/13-animal-pela-foto/fotos/pangolim.jpg"]
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for i, p in enumerate(fotos):
        t = cover(foto(p), 640, H).convert("RGBA")
        t = pixel(t, 20 + i * 10)
        img.paste(t, (i * 640, 0))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 120)); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    txt(d, (960, 420), "A FOTO VAI FICANDO NÍTIDA…", font(BANG, 120), WHITE, 6, (0, 0, 0))
    txt(d, (960, 580), "QUANTO ANTES ACERTAR, MAIS PONTOS!", font(BANG, 90), YELLOW, 5, (0, 0, 0))
    put(img, palito("acenando", 380), 960, H + 20)
    return img


# ---------------------------------------------------------------- ESTILO 3: CADERNO (VERDADEIRO OU FALSO)
INK = (30, 50, 130)


def caderno_bg():
    img = Image.new("RGBA", (W, H), (252, 250, 240, 255))
    d = ImageDraw.Draw(img)
    for y in range(140, H, 64):
        d.line([(0, y), (W, y)], fill=(170, 200, 235), width=3)
    d.line([(190, 0), (190, H)], fill=(235, 120, 120), width=4)
    for y in range(80, H, 150):  # furos
        d.ellipse([60, y, 110, y + 50], fill=(225, 222, 210))
    return img


def rabisco(d, box, cor, w=8):
    x0, y0, x1, y1 = box
    random.seed(3)
    for k in range(2):
        pts = []
        for a in range(0, 380, 15):
            r = math.radians(a)
            pts.append(((x0 + x1) / 2 + (x1 - x0) / 2 * math.cos(r) + random.randint(-8, 8),
                        (y0 + y1) / 2 + (y1 - y0) / 2 * math.sin(r) + random.randint(-8, 8)))
        d.line(pts, fill=cor, width=w, joint="curve")


def caderno_pergunta(revela=False):
    img = caderno_bg()
    d = ImageDraw.Draw(img)
    d.text((260, 110), "Pergunta 12", font=font(HAND, 70), fill=(200, 60, 60), anchor="lm")
    d.text((260, 300), "O tomate é uma FRUTA.", font=font(MARK, 92), fill=INK, anchor="lm")
    # foto colada com fita
    ft = cover(foto("videos/12-fruta-fotos-reais/fotos/tomate.jpg") if os.path.exists(os.path.join(QP, "videos/12-fruta-fotos-reais/fotos/tomate.jpg")) else foto("videos/58-science-agua-camelo/fotos/tomate.jpg"), 340, 260)
    ft = ImageOps.expand(ft, 18, fill=WHITE).convert("RGBA").rotate(-4, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(ft, (1480, 60))
    d.polygon([(1570, 50), (1720, 62), (1712, 104), (1562, 92)], fill=(250, 230, 120, 200))
    # duas caixas V / F
    for i, (lab, cor) in enumerate([("VERDADE", (40, 150, 70)), ("MENTIRA", (200, 50, 50))]):
        x = 300 + i * 620
        d.rounded_rectangle([x, 520, x + 520, 760], 20, outline=cor, width=8)
        d.text((x + 260, 640), lab, font=font(MARK, 96), fill=cor, anchor="mm")
        if revela and i == 0:
            rabisco(d, (x - 30, 490, x + 550, 790), (40, 150, 70), 10)
            check(d, x + 500, 500, 130, (40, 150, 70), 16)
    if revela:
        d.text((300, 880), "Tem semente dentro, então é fruto! 🍅", font=font(HAND, 72), fill=INK, anchor="lm")
        put(img, palito("comemorando", 400, borda=False), 1640, 1060)
    else:
        d.text((300, 880), "Pensa rápido... 5, 4, 3...", font=font(HAND, 72), fill=(120, 120, 140), anchor="lm")
        put(img, palito("pensando", 400, borda=False), 1640, 1060)
    d = ImageDraw.Draw(img)
    # placar a lápis
    d.text((640, 110), "placar: 7", font=font(HAND, 64), fill=(80, 80, 80), anchor="lm")
    return img


def caderno_abertura():
    img = caderno_bg()
    d = ImageDraw.Draw(img)
    d.text((960, 300), "VERDADE OU MENTIRA?", font=font(MARK, 140), fill=INK, anchor="mm")
    d.line([(420, 400), (1500, 390)], fill=(235, 90, 90), width=10)
    d.text((960, 500), "30 frases que parecem mentira (mas não são)", font=font(HAND, 80), fill=(80, 80, 100), anchor="mm")
    put(img, palito("apontando", 420, borda=False), 1600, 1040)
    d = ImageDraw.Draw(img)
    d.text((300, 900), "pega papel e caneta!", font=font(HAND, 70), fill=(200, 60, 60), anchor="lm")
    selo(img, 1760, 70, 0.7)
    return img


def caderno_especial():
    img = caderno_bg()
    d = ImageDraw.Draw(img)
    d.text((960, 220), "Quantas você acertou até aqui?", font=font(MARK, 96), fill=INK, anchor="mm")
    for i in range(10):
        x = 420 + i * 110
        d.rounded_rectangle([x, 380, x + 90, 470], 10, outline=INK, width=5)
        if i < 7:
            check(d, x + 45, 425, 70, (40, 150, 70), 10)
    d.text((960, 640), "Escreve a nota nos comentários!", font=font(HAND, 90), fill=(200, 60, 60), anchor="mm")
    put(img, palito("maos_na_cintura", 380, borda=False), 1650, 1060)
    return img


# ---------------------------------------------------------------- ESTILO 4: DUELO (QUAL É MAIOR?)
def duelo_base(esq, dir_, ce=(220, 50, 60), cd=(30, 100, 230)):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    a = cover(foto(esq), 960, H).convert("RGBA")
    b = cover(foto(dir_), 960, H).convert("RGBA")
    img.paste(a, (0, 0)); img.paste(b, (960, 0))
    for x0, c in [(0, ce), (960, cd)]:
        lay = Image.new("RGBA", (960, H), c + (70,))
        img.alpha_composite(lay, (x0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(940, 0), (980, 0), (990, H), (930, H)], fill=WHITE)
    return img


def tag(d, cx, cy, s, cor):
    f = font(ANTON, 70)
    w = d.textlength(s, font=f) + 70
    d.rounded_rectangle([cx - w / 2, cy - 55, cx + w / 2, cy + 55], 20, fill=cor, outline=WHITE, width=5)
    d.text((cx, cy), s, font=f, fill=WHITE, anchor="mm")


def duelo_pergunta(revela=False):
    img = duelo_base("videos/26-pais-pelo-monumento/fotos/burj-khalifa.jpg", "videos/26-pais-pelo-monumento/fotos/estatua-da-liberdade.jpg")
    if revela:
        img.alpha_composite(Image.new("RGBA", (960, H), (0, 0, 0, 130)), (960, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([560, 30, 1360, 160], 30, fill=NAVY, outline=YELLOW, width=6)
    txt(d, (960, 95), "QUAL É MAIS ALTO?", font(ANTON, 90), YELLOW)
    tag(d, 480, 930, "BURJ KHALIFA", (220, 50, 60))
    tag(d, 1440, 930, "ESTÁTUA DA LIBERDADE", (30, 100, 230))
    if not revela:
        d.ellipse([830, 380, 1090, 640], fill=YELLOW, outline=NAVY, width=10)
        txt(d, (960, 510), "VS", font(BANG, 150), NAVY)
        put(img, palito("pensando", 330), 960, 1070)
    else:
        txt(d, (480, 560), "828 m", font(ANTON, 200), WHITE, 8, (150, 20, 30))
        txt(d, (1440, 560), "93 m", font(ANTON, 200), (200, 200, 210), 8, (10, 40, 120))
        txt(d, (480, 360), "GANHOU!", font(ANTON, 100), (120, 255, 140), 6, (0, 60, 0))
        put(img, palito("comemorando", 330), 960, 760)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([1590, 200, 1880, 300], 24, fill=(0, 0, 0, 170))
    d.text((1735, 250), "SEQUÊNCIA: 6 🔥" if False else "SEQUÊNCIA: 6", font=font(ANTON, 52), fill=ORANGE, anchor="mm")
    selo(img, 180, 250, 0.65)
    return img


def duelo_abertura():
    img = duelo_base("videos/13-animal-pela-foto/fotos/elefante.jpg", "videos/13-animal-pela-foto/fotos/baleia.jpg")
    d = ImageDraw.Draw(img)
    txt(d, (960, 200), "ESCOLHA UM LADO!", font(ANTON, 150), WHITE, 8, NAVY)
    txt(d, (960, 340), "30 DUELOS · ERROU, A SEQUÊNCIA ZERA", font(ANTON, 70), YELLOW, 5, NAVY)
    d.ellipse([830, 500, 1090, 760], fill=YELLOW, outline=NAVY, width=10)
    txt(d, (960, 630), "VS", font(BANG, 150), NAVY)
    put(img, palito("acenando", 300), 960, 1070)
    return img


def duelo_especial():
    img = duelo_base("videos/13-animal-pela-foto/fotos/girafa.jpg", "videos/13-animal-pela-foto/fotos/hipopotamo.jpg", (120, 30, 200), (240, 120, 0))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 150)); img.alpha_composite(dark)
    d = ImageDraw.Draw(img)
    txt(d, (960, 260), "DUELO FINAL", font(ANTON, 180), YELLOW, 8, (90, 0, 0))
    txt(d, (960, 420), "QUEM VIVE MAIS ANOS?", font(ANTON, 100), WHITE, 6, NAVY)
    tag(d, 480, 900, "GIRAFA", (120, 30, 200))
    tag(d, 1440, 900, "HIPOPÓTAMO", (240, 120, 0))
    put(img, palito("pensando", 380), 960, 1060)
    return img


# ---------------------------------------------------------------- montagem
ESTILOS = [
    ("1-show-no-palco", "1 · SHOW NO PALCO — escada de 15 níveis", [show_abertura, show_pergunta, lambda: show_pergunta(True), show_especial]),
    ("2-foto-gigante", "2 · FOTO GIGANTE — a foto vai ficando nítida", [foto_abertura, lambda: foto_frame(0), lambda: foto_frame(1), lambda: foto_frame(2)]),
    ("3-caderno", "3 · CADERNO — verdade ou mentira", [caderno_abertura, caderno_pergunta, lambda: caderno_pergunta(True), caderno_especial]),
    ("4-duelo", "4 · DUELO — qual é maior?", [duelo_abertura, duelo_pergunta, lambda: duelo_pergunta(True), duelo_especial]),
]
LEG = {
    "1-show-no-palco": ["abertura", "pergunta (4 alternativas, sobe de nível)", "resposta", "parada segura (nível 5/10)"],
    "2-foto-gigante": ["abertura", "pergunta SEM alternativas: só a foto e o tempo", "a foto vai clareando", "resposta"],
    "3-caderno": ["abertura", "pergunta (só verdade ou mentira)", "resposta riscada à mão", "placar a cada 10"],
    "4-duelo": ["abertura", "pergunta (escolha um lado)", "resposta com o número", "duelo final"],
}


def prancha(titulo, frames, leg):
    tw, th, pad, top = 940, 529, 20, 110
    P = Image.new("RGB", (2 * tw + 3 * pad, top + 2 * th + 3 * pad + 60), (24, 26, 40))
    d = ImageDraw.Draw(P)
    d.text((pad, 55), titulo, font=font(ANTON, 64), fill=WHITE, anchor="lm")
    for i, fr in enumerate(frames):
        x = pad + (i % 2) * (tw + pad); y = top + (i // 2) * (th + pad + 30)
        P.paste(fr.convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x + 8, y + th + 4), leg[i], font=font(RUBIK, 26), fill=(200, 200, 220), anchor="la")
    return P


if __name__ == "__main__":
    capas = []
    for slug, titulo, fns in ESTILOS:
        frames = [f() for f in fns]
        for i, fr in enumerate(frames):
            fr.convert("RGB").save(os.path.join(OUT, f"{slug}-{i + 1}.jpg"), quality=88)
        prancha(titulo, frames, LEG[slug]).save(os.path.join(OUT, f"prancha-{slug}.jpg"), quality=86)
        capas.append((titulo, frames[1]))
        print("ok", slug)
    tw, th = 940, 529
    C = Image.new("RGB", (2 * tw + 60, 2 * th + 160), (24, 26, 40))
    d = ImageDraw.Draw(C)
    for i, (t, fr) in enumerate(capas):
        x = 20 + (i % 2) * (tw + 20); y = 60 + (i // 2) * (th + 60)
        d.text((x, y - 8), t.split("—")[0].strip(), font=font(ANTON, 40), fill=YELLOW, anchor="ld")
        C.paste(fr.convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
    C.save(os.path.join(OUT, "comparativo-4-estilos.jpg"), quality=86)
    print("ok comparativo")
