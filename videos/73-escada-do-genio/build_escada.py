"""Quiz Palito — vídeo 73 "A ESCADA DO GÊNIO" (40 degraus em 4 níveis, estilo SHOW NO PALCO, ~11 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 72 foi AEROPORTO com 3 alternativas, o 71 GIBI):
palco escuro com HOLOFOTES que varrem a tela e chão brilhando; a pergunta num painel de vidro com borda dourada;
4 alternativas A/B/C/D em GRADE 2x2 (losangos de game show); à direita o CRONÔMETRO redondo e a ESCADA DO GÊNIO
com os degraus numerados (o atual brilha, os subidos ficam verdes) e o Palito do lado. Na resposta a escada sobe
um degrau. Análise 27/12 (Patrick aprovou): NÍVEIS que sobem (fácil, médio, difícil, impossível, tela de nível com
a escadaria) e VIRADA no meio: do nível 3 em diante só 5 SEGUNDOS por pergunta. 1ª pergunta em até 10 s.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da imagem. Gancho, aviso, dica e resultado ficam na
barra do topo. Transição SPLASH, inscreva+like depois da 3ª, dicas, suspense, última com coração, fim com "inscreva-se".
Uso: py -3 build_escada.py            (monta quiz-palito-escada-do-genio.mp4)
     py -3 build_escada.py --previa   (prancha em previa/)
     py -3 build_escada.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(VIDEOS, "modelo-opcoes"))
import opcoes as op
import humano as hu
import engaja as eg
import motion
from opcoes import b, nd, W, H, FPS

R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
TOTAL = len(R)
A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "quiz-palito-escada-do-genio.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Sneaky Snitch.mp3")
GANCHO = "40 DEGRAUS: ATÉ ONDE VOCÊ SOBE?"
CURTIR_DEPOIS = 3
# palco de cada nível (em cima, embaixo) e cor do nível
PALCO = {1: ((25, 30, 90), (70, 40, 140)), 2: ((20, 45, 95), (30, 110, 150)),
         3: ((60, 20, 70), (150, 40, 80)), 4: ((15, 10, 30), (90, 20, 40))}
NIVEL_COR = {1: (40, 170, 80), 2: (240, 175, 20), 3: (235, 100, 30), 4: (210, 30, 60)}
NAVY = (20, 25, 60)
OURO = (255, 200, 50)
VIDRO = (30, 25, 70)
VERDE = (40, 175, 80)
PAINEL = (40, 140, 1380, 450)
OPC_W, OPC_H = 655, 205
OPC_POS = [(40, 485), (725, 485), (40, 720), (725, 720)]     # canto de cima à esquerda de A, B, C, D
RELOGIO = (1640, 255, 100)
ESC_X0, ESC_X1 = 1445, 1625                                    # trilhos da escada
ESC_Y0, ESC_Y1 = 400, 1060                                     # área visível da escada
DEG_Y, DEG_PASSO = 940, 118                                    # degrau atual e distância entre degraus
PAL = (360, 1790, 1068)
LETRAS = "ABCD"
eg.TXT["ultima"] = ("ÚLTIMO", "DEGRAU", "O MAIS DIFÍCIL!")
_cache = {}                              # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def palco(parte):
    k = ("palco", parte)
    if k not in _cache:
        img = b.gradient(*PALCO[parte]).convert("RGBA")
        luz = Image.new("L", (W, H), 0)
        dl = ImageDraw.Draw(luz)
        dl.ellipse([-200, 930, W + 200, 1300], fill=150)                    # chão do palco iluminado
        cor = Image.new("RGBA", (W, H), (255, 220, 160, 255))
        img = Image.composite(cor, img, luz.filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * 0.45)))
        d = ImageDraw.Draw(img)
        for x in range(0, W, 120):                                           # tábuas do chão
            d.line([(x, 1010), (W / 2 + (x - W / 2) * 1.6, H)], fill=(0, 0, 0, 40), width=3)
        d.line([(0, 1010), (W, 1010)], fill=(255, 230, 180), width=4)
        _cache[k] = img
    return _cache[k]


def holofotes(t, parte):
    """3 fachos de luz que balançam devagar (camada leve: desenhada em 1/4 e ampliada)."""
    k = ("holo", parte, int(t * 10))
    if k in _cache:
        return _cache[k]
    for kk in [kk for kk in _cache if kk[0] == "holo"]:
        del _cache[kk]
    w, h = W // 4, H // 4
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    for j, (x0, fase) in enumerate(((0.18, 0.0), (0.5, 2.1), (0.82, 4.2))):
        ang = math.sin(t * 0.6 + fase) * 0.35
        cx, cy = x0 * w, -10
        L = h * 1.3
        for a, val in ((0.16, 40), (0.10, 55)):
            p1 = (cx + L * math.sin(ang - a), cy + L * math.cos(ang - a))
            p2 = (cx + L * math.sin(ang + a), cy + L * math.cos(ang + a))
            d.polygon([(cx, cy), p1, p2], fill=val)
    m = m.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    lay = Image.new("RGBA", (W, H), (255, 245, 210, 0))
    lay.putalpha(m)
    _cache[k] = lay
    return lay


def fundo(parte, t=0.0):
    img = palco(parte).copy()
    img.alpha_composite(holofotes(t, parte))
    return img


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    nc = NIVEL_COR[r["parte"]]
    d.rounded_rectangle([30, 25, 470, 115], 45, fill=nc, outline=b.WHITE, width=5)
    nn = f"NÍVEL {r['parte']}: {r['parte_nome']}"
    d.text((250, 71), nn, font=nd.fit(d, nn, 46, 400), fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
    d.rounded_rectangle([490, 25, 1380, 115], 45, fill=VIDRO, outline=OURO, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((935, 71), txt, font=nd.fit(d, txt, int(54 * s), 840), fill=cor, anchor="mm")
    d.rounded_rectangle([1400, 25, 1890, 115], 45, fill=OURO, outline=b.WHITE, width=5)
    d.text((1645, 71), f"DEGRAU {r['n']}/{TOTAL}", font=nd.fit(d, f"DEGRAU {r['n']}/{TOTAL}", 50, 450), fill=NAVY, anchor="mm")


def painel(r):
    k = ("p", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "p"]:
            del _cache[kk]
        x0, y0, x1, y1 = PAINEL
        w, h = x1 - x0, y1 - y0
        im = Image.new("RGBA", (w + 20, h + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([12, 18, w + 12, h + 18], 44, fill=(0, 0, 0, 90))             # sombra
        d.rounded_rectangle([0, 0, w, h], 44, fill=VIDRO + (235,), outline=OURO, width=8)
        d.rounded_rectangle([14, 14, w - 14, 60], 30, fill=(255, 255, 255, 22))             # brilho do vidro
        d.ellipse([45, h / 2 - 120, 285, h / 2 + 120], fill=(255, 255, 255), outline=OURO, width=8)
        e = emoji(r["emoji"], 200 if r.get("bandeira") else 165)
        im.alpha_composite(e, (int(165 - e.width / 2), int(h / 2 - e.height / 2)))
        txt, maxw = r["pergunta"], w - 360
        for tam in (74, 68, 62, 56, 50):
            f = b.font(b.F_BLACK, tam)
            ls = nd.wrap(d, txt, f, maxw)
            if len(ls) <= 3 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.18)
        y = h / 2 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((320 + maxw / 2, y), ln, font=f, fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
            y += lh
        _cache[k] = im
    return _cache[k]


def opcao(i, txt, estado=None):
    """Alternativa em losango de game show. estado None = normal, 'certo' = verde, 'errado' = apagada."""
    k = ("o", i, txt, estado)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "o"]) > 16:
            for kk in [kk for kk in _cache if kk[0] == "o"]:
                del _cache[kk]
        w, h = OPC_W, OPC_H
        im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        ponta = 60
        forma = lambda dx, dy, enc=0: [(ponta + enc + dx, enc + dy), (w - ponta - enc + dx, enc + dy), (w - enc + dx, h / 2 + dy),
                                       (w - ponta - enc + dx, h - enc + dy), (ponta + enc + dx, h - enc + dy), (enc + dx, h / 2 + dy)]
        d.polygon(forma(10, 14), fill=(0, 0, 0, 100))
        cor = VERDE if estado == "certo" else (35, 45, 130)
        d.polygon(forma(0, 0), fill=b.WHITE if estado == "certo" else OURO)
        d.polygon(forma(0, 0, 9), fill=cor)
        d.polygon([(ponta + 12, 14), (w - ponta - 12, 14), (w - ponta * 0.6, h * 0.42), (ponta * 0.6, h * 0.42)],
                  fill=(255, 255, 255, 28))
        d.ellipse([58, h / 2 - 55, 168, h / 2 + 55], fill=b.WHITE if estado == "certo" else OURO, outline=NAVY, width=5)
        d.text((113, h / 2 + 2), LETRAS[i], font=b.font(b.F_BLACK, 70), fill=VERDE if estado == "certo" else NAVY, anchor="mm")
        maxw = w - 235
        f = b.font(b.F_BLACK, 64)
        ls = [txt]
        while f.size > 34:
            ls = [txt] if d.textlength(txt, font=f) <= maxw else [x.replace("- ", "-") for x in nd.wrap(d, txt.replace("-", "- "), f, maxw)]
            if len(ls) <= 2 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
            f = b.font(b.F_BLACK, f.size - 2)
        lh = int(f.size * 1.1)
        y = h / 2 + 2 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((182 + maxw / 2, y), ln, font=f, fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
            y += lh
        if estado == "errado":
            im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.3)).enhance(0.55)
        _cache[k] = im
    return _cache[k]


def opcoes(img, r, t, estados=None, sc_certo=1.0):
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.8 else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.1 * i) / 0.35))))
        x, y = OPC_POS[i]
        cx, cy = x + OPC_W / 2 + 10, y + OPC_H / 2 + 10
        op.colar(img, opcao(i, txt, st), cx, cy, (sc_certo if st == "certo" else 1.0) * max(0.05, u))


def relogio(img, frac, count, t):
    """Cronômetro de palco: anel dourado que esvazia e o número contando para trás."""
    cx, cy, rr = RELOGIO
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 22, cy - rr - 22, cx + rr + 22, cy + rr + 22], fill=VIDRO, outline=b.WHITE, width=6)
    d.ellipse([cx - rr - 8, cy - rr - 8, cx + rr + 8, cy + rr + 8], outline=(70, 65, 120), width=16)
    if frac > 0.002:
        d.arc([cx - rr - 8, cy - rr - 8, cx + rr + 8, cy + rr + 8], -90, -90 + 360 * frac,
              fill=OURO if frac >= 0.3 else b.RED, width=16)
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n) if n > 0 else "0", font=b.font(b.F_BLACK, int(130 * sc)),
           fill=b.WHITE if frac >= 0.3 else b.RED, anchor="mm", stroke_width=6, stroke_fill=NAVY)


def escada(img, pos, n_atual, certo=False):
    """Escada com os degraus numerados. pos = degrau que está na altura DEG_Y (float, anima a subida)."""
    lay = Image.new("RGBA", (ESC_X1 - ESC_X0 + 160, ESC_Y1 - ESC_Y0), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ox = 80
    lw = ESC_X1 - ESC_X0
    for x in (ox, ox + lw):                                                   # trilhos
        d.rounded_rectangle([x - 14, 0, x + 14, lay.height], 10, fill=(150, 95, 45), outline=(90, 55, 25), width=3)
    for k in range(1, TOTAL + 1):
        y = DEG_Y - (k - pos) * DEG_PASSO - ESC_Y0
        if y < -60 or y > lay.height + 60:
            continue
        if k < n_atual or (k == n_atual and certo):
            cor, txt_cor = VERDE, b.WHITE
        elif k == n_atual:
            cor, txt_cor = OURO, NAVY
        else:
            cor, txt_cor = (110, 105, 140), (225, 225, 235)
        if k == n_atual and not certo:
            d.rounded_rectangle([ox - 34, y - 46, ox + lw + 34, y + 46], 30, fill=(255, 235, 120, 90))
        d.rounded_rectangle([ox - 20, y - 26, ox + lw + 20, y + 26], 14, fill=cor, outline=NAVY, width=4)
        d.text((ox + lw / 2, y), str(k), font=b.font(b.F_BLACK, 44), fill=txt_cor, anchor="mm")
        if k % 10 == 0:                                                       # fim de nível: estrela
            st = emoji("2b50", 54)
            lay.alpha_composite(st, (int(ox + lw + 26), int(y - st.height / 2)))
    # some suave em cima e embaixo
    m = Image.new("L", lay.size, 255)
    dm = ImageDraw.Draw(m)
    for j in range(60):
        dm.line([(0, j), (lay.width, j)], fill=int(255 * j / 60))
        dm.line([(0, lay.height - 1 - j), (lay.width, lay.height - 1 - j)], fill=int(255 * j / 60))
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", lay.size, 0), m))
    img.alpha_composite(lay, (ESC_X0 - ox, ESC_Y0))


def aviso_txt(r):
    if r["n"] == TOTAL:
        return "ÚLTIMO DEGRAU DA ESCADA!"
    if r["parte"] >= 3:
        return f"SÓ {int(r['count'])} SEGUNDOS! FALTAM {TOTAL - r['n'] + 1}"
    return f"QUAL É A CERTA? FALTAM {TOTAL - r['n'] + 1}"


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0, t_dica=None):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        img.alpha_composite(painel(r), PAINEL[:2])
        opcoes(img, r, t)
        if t >= fala + count:
            topo(img, r, "E A RESPOSTA É...", b.YELLOW, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        elif t_dica is not None and t >= t_dica:
            topo(img, r, "DICA: " + r["dica"], (120, 230, 255), t)
        elif r.get("aviso") and int(t * 1.2) % 2 == 1:
            topo(img, r, r["aviso"], b.YELLOW, t)
        else:
            topo(img, r, aviso_txt(r), b.WHITE, t)
        relogio(img, frac, count, t)
        escada(img, r["n"], r["n"])
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(4)]
    x, y = OPC_POS[c]
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        img.alpha_composite(painel(r), PAINEL[:2])
        dd = ImageDraw.Draw(img)
        sc = 1 + 0.05 * op.pula(min(1.0, tt / 0.35)) + 0.008 * math.sin(tt * 6)
        cx, cy = x + OPC_W / 2, y + OPC_H / 2
        dd.rounded_rectangle([cx - OPC_W * sc / 2 - 12, cy - OPC_H * sc / 2 - 12, cx + OPC_W * sc / 2 + 12,
                              cy + OPC_H * sc / 2 + 12], 60, fill=(255, 240, 120, 255))
        opcoes(img, r, 9, est, sc)
        topo(img, r, f"{LETRAS[c]}) {r['opcoes'][c]}!  +1 DEGRAU SE ACERTOU", (90, 255, 140), tt)
        relogio(img, 0.0, 1, tt)
        sobe = eg.pula(min(1.0, max(0.0, (tt - 0.3) / 0.8)))
        escada(img, r["n"] + (sobe if r["n"] < TOTAL else 0), r["n"], certo=True)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def escadaria(img, parte, u):
    """Tela de nível: 4 degraus grandes (os 4 níveis) e o Palito subindo para o degrau do nível."""
    d = ImageDraw.Draw(img)
    x0, base, larg, alt = 330, 1045, 330, 60
    for j in range(1, 5):
        xa = x0 + (j - 1) * larg
        topo_y = base - j * alt
        cor = NIVEL_COR[j] if j <= parte else (120, 120, 140)
        d.rectangle([xa, topo_y, xa + larg, base], fill=cor, outline=b.WHITE, width=6)
        nome = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}[j]
        d.text((xa + larg / 2, topo_y + 36), nome, font=nd.fit(d, nome, 40, larg - 30), fill=b.WHITE, anchor="mm",
               stroke_width=3, stroke_fill=NAVY)
    xa = x0 + (parte - 2 + min(1.0, u)) * larg + larg / 2
    ya = base - (parte - 1 + min(1.0, u)) * alt
    b.put_palito(img, "comemorando" if u >= 1 else "apontando", 230, int(xa), int(ya) + 6)


def nivel_frames(r, d):
    p = r["parte"]
    c1 = NIVEL_COR[p]
    c2 = tuple(int(v * 0.4) for v in c1)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (960, 150), f"NÍVEL {p}", b.font(b.F_BLACK, int(120 * s)), b.WHITE, w=12)
        b.text_outline(dd, (960, 320), r["parte_nome"], nd.fit(dd, r["parte_nome"], int(180 * s), 1500), OURO, w=16)
        if p == 3:
            pul = 1 + 0.06 * math.sin(t * 8)
            dd.rounded_rectangle([960 - 540 * pul, 440, 960 + 540 * pul, 550], 55, fill=b.RED, outline=b.WHITE, width=8)
            b.text_outline(dd, (960, 496), "AGORA SÓ 5 SEGUNDOS!", nd.fit(dd, "AGORA SÓ 5 SEGUNDOS!", 76, 1000), b.WHITE, w=6)
        else:
            txt = "CONTINUA COM 5 SEGUNDOS" if p == 4 else f"DEGRAUS {(p - 1) * 10 + 1} A {p * 10}"
            b.text_outline(dd, (960, 496), txt, nd.fit(dd, txt, 76, 1300), b.WHITE, w=7)
        escadaria(img, p, eg.pula(min(1.0, max(0.0, (t - 0.3) / 0.9))))
        b.selo(img, 1720, 1020, 0.7)
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 255, 255))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


INTRO_EMOJIS = ("1fa9c", "1f9e0", "1f3c6", "1f3a4")


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("A ESCADA DO GÊNIO", "40 DEGRAUS", d, fotos=fotos, cor=3,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5
SUSP = lambda: dur(A("suspense.mp3")) + 0.6


def dica_em(r, fala, count):
    return fala + count * 0.4 if r.get("dica") else None


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            t += dur(A(f"parte{r['parte']}.mp3")) + 1.2 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 1.0
        if r.get("suspense"):
            t += SUSP()
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 12, 19, 21, 34, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (21, 34):
            fr.append(list(nivel_frames(R[20 if k == 21 else 30], 1.6))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None, t_dica=dica_em(r, fala, r["count"])))
        fr.append(pf[15 if k == 0 else int((fala + r["count"] * 0.75) * FPS)])
        fr.append(list(resposta_frames(r, 1.4))[-1])
    fr.append(list(motion.transicao(fr[-1], fr[2], "splash", n=10, total=TOTAL))[12])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    fr.append(list(hu.ultima_frames(1.0))[-1])
    fr.append(list(hu.inscreva_frames(1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    fo = Image.new("RGB", (5 * 390, math.ceil(TOTAL / 5) * 225), "black")
    for i, r in enumerate(R):
        im = list(resposta_frames(r, 0.7))[-1].resize((384, 216), Image.LANCZOS)
        fo.paste(im, ((i % 5) * 390, (i // 5) * 225))
    fo.save(os.path.join(out, "todas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_escada_")
    sfx = hu.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = b.Timeline(video)
    marcas = {}
    di = dur(A("intro.mp3")) + 0.4
    tl.sound(A("intro.mp3"), at=0.15)
    ultimo = None
    for f in intro_frames(di):
        tl.frame(f)
        ultimo = f
    for r in R:
        n = r["n"]
        if n == 1 or r["parte"] != R[n - 2]["parte"]:
            marcas[str(n)] = tl.t
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            v = A(f"parte{r['parte']}.mp3")
            fr = list(nivel_frames(r, dur(v) + 1.2))
            motion.sons(tl, sfx, "splash")
            for f in motion.transicao(ultimo, fr[0], "splash"):
                tl.frame(f)
            tl.sound(sfx["acerto"], at=tl.t + 0.1, vol=0.5)
            tl.sound(v, at=tl.t + 0.3)
            for f in fr:
                tl.frame(f)
                ultimo = f
            print(f"nível {r['parte']} ({tl.t / 60:.1f} min)", flush=True)
        if r.get("final"):
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala = dur(A(f"q{n}.mp3")) + 0.3
        count = r["count"]
        susp = SUSP() if r.get("suspense") else 0.0
        gancho = GANCHO if n == 1 else None
        td = dica_em(r, fala, count)
        primeiro = next(pergunta_frames(r, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        if n == 1:
            marcas["primeira_pergunta"] = t0
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
        if td is not None:
            tl.sound(sfx["pop"], at=t0 + td)
            tl.sound(A("dica.mp3"), at=t0 + td + 0.1)
        if susp:
            tl.sound(A("suspense.mp3"), at=t0 + fala + count + 0.15)
            tl.sound(sfx["rufar"], at=t0 + fala + count + 0.1, vol=0.6)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho, susp, td):
            tl.frame(f)
        tl.sound(sfx["acerto"], at=tl.t, vol=0.8)
        tl.sound(sfx["whoosh"], at=tl.t + 0.1, vol=0.5)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.3)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 1.0):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
    marcas["final"] = tl.t
    for f in hu.inscreva(tl, sfx, A("outro.mp3")):
        tl.frame(f)
    total = tl.t
    tl.close()
    json.dump(marcas, open(os.path.join(HERE, "tempos.json"), "w", encoding="utf-8"), indent=1)
    nd.HERE, nd.SAIDA = HERE, SAIDA
    nd.A = lambda x: MUSICA if x == "musica.mp3" else A(x)
    nd.mixar(tl, video, total)
    print(f"OK {SAIDA} ({total:.1f}s)")


if __name__ == "__main__":
    if "--duracao" in sys.argv:
        print(f"{duracao():.1f}s")
    elif "--previa" in sys.argv:
        previa()
    else:
        main()
