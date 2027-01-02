"""Quiz Palito — vídeo 74 "ADIVINHE O PAÍS PELAS PISTAS" (40 casos em 4 níveis, estilo MESA DE DETETIVE, ~11 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 73 foi PALCO com 4 alternativas, o 72 AEROPORTO):
parede escura com a luz da luminária balançando, um QUADRO DE CORTIÇA com moldura de madeira; à esquerda a PASTA
do caso com uma polaroide ("?" enquanto é mistério, a bandeira quando resolve) e o carimbo RESOLVIDO embaixo dela;
à direita as PISTAS em papéis presos com tachinha e ligados à pasta por barbante vermelho, que aparecem uma a uma
junto com a voz. SEM alternativas ("só tempo", Patrick 2026-12-05): a LUPA em cima à direita é o cronômetro.
Análise 27/12 (Patrick aprovou): geografia, NÍVEIS que sobem (fácil, médio, difícil, impossível, tela de nível com
as 4 pastas) e VIRADA no meio: do nível 3 em diante só 2 PISTAS. 1ª pergunta em até 10 s.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da imagem. Gancho, aviso, dica e resultado ficam na
barra do topo; o carimbo fica embaixo da foto, nunca por cima. Transição SPLASH, inscreva+like depois da 3ª,
dica, suspense, última com coração, fim com "inscreva-se".
Uso: py -3 build_pistas.py            (monta quiz-palito-pais-em-pistas.mp4)
     py -3 build_pistas.py --previa   (prancha em previa/)
     py -3 build_pistas.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter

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
SAIDA = os.path.join(HERE, "quiz-palito-pais-em-pistas.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Wallpaper.mp3")
GANCHO = "40 PAÍSES MISTERIOSOS: QUANTOS VOCÊ DESCOBRE?"
CURTIR_DEPOIS = 3
PAREDE = {1: ((28, 62, 58), (12, 30, 30)), 2: ((30, 48, 90), (12, 20, 45)),
          3: ((80, 38, 40), (35, 15, 20)), 4: ((32, 24, 48), (10, 8, 18))}
NIVEL_COR = {1: (40, 170, 80), 2: (240, 175, 20), 3: (235, 100, 30), 4: (210, 30, 60)}
NAVY = (25, 25, 45)
PAPEL = (255, 249, 222)
MANILA = (226, 190, 120)
MADEIRA = (120, 72, 38)
VERMELHO = (205, 30, 40)
VERDE = (40, 175, 80)
QUADRO = (30, 135, 1405, 1065)
PASTA = (70, 175, 510, 1030)
FOTO = (115, 255, 465, 640)
NOTA_X = (560, 1365)
LUPA = (1655, 330, 118)
PAL = (330, 1700, 1068)
_cache = {}                              # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def parede(parte):
    k = ("parede", parte)
    if k not in _cache:
        img = b.gradient(*PAREDE[parte]).convert("RGBA")
        d = ImageDraw.Draw(img)
        for x in range(0, W, 64):                                             # papel de parede listrado
            d.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=22)
        x0, y0, x1, y1 = QUADRO
        d.rounded_rectangle([x0 + 14, y0 + 18, x1 + 14, y1 + 18], 16, fill=(0, 0, 0, 110))   # sombra
        d.rounded_rectangle([x0, y0, x1, y1], 16, fill=MADEIRA, outline=(70, 40, 20), width=4)
        cort = Image.new("RGBA", (x1 - x0 - 44, y1 - y0 - 44), (196, 150, 98, 255))
        dc = ImageDraw.Draw(cort)
        rnd = random.Random(7)
        for _ in range(9000):                                                # textura de cortiça
            px, py = rnd.randrange(cort.width), rnd.randrange(cort.height)
            c = rnd.choice(((160, 115, 70), (215, 175, 120), (140, 95, 55), (225, 190, 140)))
            rr = rnd.choice((1, 1, 2, 3))
            dc.ellipse([px, py, px + rr, py + rr], fill=c)
        img.alpha_composite(cort, (x0 + 22, y0 + 22))
        d = ImageDraw.Draw(img)
        d.rectangle([x0 + 22, y0 + 22, x1 - 22, y1 - 22], outline=(90, 55, 28), width=3)
        _cache[k] = img
    return _cache[k]


def luz(t):
    """Luz da luminária balançando devagar (camada leve: desenhada em 1/4 e ampliada)."""
    k = ("luz", int(t * 8))
    if k in _cache:
        return _cache[k]
    for kk in [kk for kk in _cache if kk[0] == "luz"]:
        del _cache[kk]
    w, h = W // 4, H // 4
    m = Image.new("L", (w, h), 0)
    cx = w * (0.42 + 0.06 * math.sin(t * 0.7))
    ImageDraw.Draw(m).ellipse([cx - 230, -60, cx + 230, h * 0.95], fill=55)
    m = m.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR)
    lay = Image.new("RGBA", (W, H), (255, 235, 180, 0))
    lay.putalpha(m)
    _cache[k] = lay
    return lay


def fundo(parte, t=0.0):
    img = parede(parte).copy()
    img.alpha_composite(luz(t))
    return img


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    nc = NIVEL_COR[r["parte"]]
    d.rounded_rectangle([30, 25, 470, 115], 20, fill=nc, outline=b.WHITE, width=5)
    nn = f"NÍVEL {r['parte']}: {r['parte_nome']}"
    d.text((250, 71), nn, font=nd.fit(d, nn, 46, 400), fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
    d.rounded_rectangle([490, 25, 1405, 115], 20, fill=(20, 20, 28), outline=PAPEL, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((947, 71), txt, font=nd.fit(d, txt, int(54 * s), 860), fill=cor, anchor="mm")
    d.rounded_rectangle([1425, 25, 1890, 115], 20, fill=PAPEL, outline=MADEIRA, width=6)
    c = f"CASO {r['n']}/{TOTAL}"
    d.text((1657, 71), c, font=nd.fit(d, c, 54, 420), fill=NAVY, anchor="mm")


def tachinha(d, x, y, cor=VERMELHO):
    d.ellipse([x - 17, y - 17 + 4, x + 17, y + 17 + 4], fill=(0, 0, 0, 90))
    d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=cor, outline=(90, 10, 15), width=3)
    d.ellipse([x - 7, y - 10, x + 3, y - 2], fill=(255, 180, 180))


def pasta(r, resolvido, tt=0.0):
    """Pasta do caso com a polaroide. resolvido=False: '?'; True: bandeira, nome e carimbo embaixo da foto."""
    k = ("pasta", r["n"], resolvido)
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "pasta" and kk[1] != r["n"]]:
            del _cache[kk]
        x0, y0, x1, y1 = PASTA
        im = Image.new("RGBA", (x1 - x0 + 30, y1 - y0 + 60), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        ox, oy = 0, 40
        w, h = x1 - x0, y1 - y0
        d.rounded_rectangle([ox + 12, oy + 14, ox + w + 12, oy + h + 14], 18, fill=(0, 0, 0, 90))
        d.rounded_rectangle([ox + 20, oy - 38, ox + 240, oy + 20], 14, fill=(205, 168, 100))        # aba
        d.text((ox + 130, oy - 10), f"CASO Nº {r['n']}", font=b.font(b.F_BLACK, 30), fill=NAVY, anchor="mm")
        d.rounded_rectangle([ox, oy, ox + w, oy + h], 18, fill=MANILA, outline=(170, 130, 70), width=4)
        fx0, fy0, fx1, fy1 = [v - (x0 if i % 2 == 0 else y0) for i, v in enumerate(FOTO)]
        fy0 += oy
        fy1 += oy
        d.rectangle([fx0 + 8, fy0 + 10, fx1 + 8, fy1 + 60], fill=(0, 0, 0, 70))
        d.rectangle([fx0 - 18, fy0 - 18, fx1 + 18, fy1 + 60], fill=b.WHITE, outline=(210, 210, 210), width=2)
        cx, cy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
        if resolvido:
            d.rectangle([fx0, fy0, fx1, fy1], fill=(235, 240, 250))
            e = emoji(r["emoji"], 290)
            im.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))
            d.text((cx, fy1 + 30), r["pais"], font=nd.fit(d, r["pais"], 44, fx1 - fx0), fill=NAVY, anchor="mm")
        else:
            d.rectangle([fx0, fy0, fx1, fy1], fill=(40, 45, 60))
            d.text((cx, cy), "?", font=b.font(b.F_BLACK, 250), fill=(255, 210, 60), anchor="mm",
                   stroke_width=8, stroke_fill=(15, 15, 25))
            d.text((cx, fy1 + 30), "PAÍS MISTERIOSO", font=nd.fit(d, "PAÍS MISTERIOSO", 40, fx1 - fx0), fill=NAVY, anchor="mm")
        tachinha(d, int(cx), int(fy0 - 4))
        # linhas da ficha
        for j in range(3):
            yy = fy1 + 100 + j * 48
            d.line([(40, yy), (w - 40, yy)], fill=(180, 140, 80), width=3)
        lab = "SUSPEITO:" if not resolvido else "RESOLVIDO!"
        d.text((44, fy1 + 88), lab, font=b.font(b.F_BLACK, 34), fill=(120, 80, 30), anchor="ls")
        _cache[k] = im
    img_p = _cache[k]
    if not resolvido:
        return img_p, None
    key = ("carimbo",)
    if key not in _cache:
        c = Image.new("RGBA", (350, 115), (0, 0, 0, 0))
        dc = ImageDraw.Draw(c)
        dc.rounded_rectangle([6, 6, 344, 109], 18, outline=VERMELHO, width=9)
        dc.text((175, 60), "RESOLVIDO", font=b.font(b.F_BLACK, 60), fill=VERMELHO, anchor="mm")
        _cache[key] = c.rotate(8, expand=True, resample=Image.BICUBIC)
    return img_p, _cache[key]


def nota_pos(n_pistas, k):
    """Centro (y) e altura de cada papel de pista."""
    if n_pistas == 3:
        return (330 + k * 290, 240)
    return (415 + k * 410, 330)


ROTS = (-1.6, 1.2, -0.9)


def nota(r, k, aberta):
    key = ("nota", r["n"], k, aberta)
    if key not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "nota" and kk[1] != r["n"]]:
            del _cache[kk]
        n_p = len(r["pistas"])
        _, h = nota_pos(n_p, k)
        w = NOTA_X[1] - NOTA_X[0]
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([20 + 10, 20 + 12, 20 + w + 10, 20 + h + 12], fill=(0, 0, 0, 80))
        cor = PAPEL if aberta else (205, 200, 180)
        d.rectangle([20, 20, 20 + w, 20 + h], fill=cor)
        for yy in range(20 + 70, 20 + h, 56):                                  # linhas do papel
            d.line([(30, yy), (10 + w, yy)], fill=(170, 200, 230) if aberta else (175, 170, 150), width=2)
        d.line([(90, 20), (90, 20 + h)], fill=(235, 150, 150), width=3)
        rot = "ÚLTIMA PISTA" if k == n_p - 1 else f"PISTA {k + 1}"
        d.text((110, 52), rot, font=b.font(b.F_BLACK, 34), fill=VERMELHO, anchor="lm")
        if aberta:
            txt, maxw = r["pistas"][k], w - 130
            for tam in (66, 60, 56, 52, 48, 44):
                f = b.font(b.F_BLACK, tam)
                ls = nd.wrap(d, txt, f, maxw)
                if len(ls) <= 3 and all(d.textlength(x, font=f) <= maxw for x in ls):
                    break
            lh = int(f.size * 1.15)
            y = 20 + h / 2 + 22 - lh * (len(ls) - 1) / 2
            for ln in ls:
                d.text((110 + maxw / 2, y), ln, font=f, fill=NAVY, anchor="mm")
                y += lh
        else:
            d.text((20 + w / 2, 20 + h / 2 + 20), "? ? ?", font=b.font(b.F_BLACK, 90), fill=(150, 145, 125), anchor="mm")
        im = im.rotate(ROTS[k], expand=True, resample=Image.BICUBIC)
        _cache[key] = im
    return _cache[key]


def quadro(img, r, abertas, t_abre=None, resolvido=False, tt=0.0):
    """Monta o quadro: barbante, pasta, papéis das pistas. abertas = quantas pistas já apareceram."""
    n_p = len(r["pistas"])
    d = ImageDraw.Draw(img)
    cxp = (FOTO[0] + FOTO[2]) / 2
    for k in range(n_p):
        cy, h = nota_pos(n_p, k)
        d.line([(cxp, FOTO[1] - 4), ((NOTA_X[0] + NOTA_X[1]) / 2, cy - h / 2 + 8)], fill=(190, 25, 35), width=5)
    pp, carimbo = pasta(r, resolvido, tt)
    img.alpha_composite(pp, (PASTA[0], PASTA[1] - 40))
    if carimbo is not None:
        u = min(1.0, tt / 0.25)
        sc = 1.4 - 0.4 * u
        cw, ch = int(carimbo.width * sc), int(carimbo.height * sc)
        c = carimbo.resize((cw, ch), Image.LANCZOS)
        if u < 1:
            c.putalpha(c.getchannel("A").point(lambda v: int(v * u)))
        img.alpha_composite(c, (int((PASTA[0] + PASTA[2]) / 2 - cw / 2), int(905 - ch / 2)))
    for k in range(n_p):
        aberta = k < abertas
        nt = nota(r, k, aberta)
        cy, h = nota_pos(n_p, k)
        cx = (NOTA_X[0] + NOTA_X[1]) / 2 + 20
        sc = 1.0
        if aberta and t_abre is not None and t_abre[k] is not None:
            sc = max(0.05, eg.pula(min(1.0, max(0.0, t_abre[k] / 0.35)))) if t_abre[k] < 0.35 else 1.0
        op.colar(img, nt, cx, cy + 10, sc)
        d = ImageDraw.Draw(img)
        tachinha(d, int(cx - 20), int(cy - h / 2 + 8), (40, 110, 210) if k % 2 else VERMELHO)


def lupa(img, frac, count, t, resolvido=False):
    """Cronômetro em forma de lupa: o aro esvazia e o número conta para trás."""
    cx, cy, rr = LUPA
    d = ImageDraw.Draw(img)
    ang = math.radians(45)
    hx0, hy0 = cx + (rr + 10) * math.cos(ang), cy + (rr + 10) * math.sin(ang)
    hx1, hy1 = cx + (rr + 150) * math.cos(ang), cy + (rr + 150) * math.sin(ang)
    d.line([(hx0, hy0), (hx1, hy1)], fill=(60, 35, 20), width=44)
    d.line([(hx0, hy0), (hx1, hy1)], fill=MADEIRA, width=32)
    d.ellipse([cx - rr - 26, cy - rr - 26, cx + rr + 26, cy + rr + 26], fill=(50, 50, 60), outline=b.WHITE, width=5)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(190, 225, 245) if not resolvido else (190, 245, 200))
    d.ellipse([cx - rr * 0.7, cy - rr * 0.8, cx - rr * 0.1, cy - rr * 0.35], fill=(235, 248, 255))
    if frac > 0.002:
        d.arc([cx - rr - 14, cy - rr - 14, cx + rr + 14, cy + rr + 14], -90, -90 + 360 * frac,
              fill=(255, 200, 50) if frac >= 0.3 else b.RED, width=16)
    if resolvido:
        d.text((cx, cy + 4), "✓", font=b.font(b.F_BLACK, 150), fill=VERDE, anchor="mm")
        return
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n), font=b.font(b.F_BLACK, int(130 * sc)),
           fill=NAVY if frac >= 0.3 else b.RED, anchor="mm", stroke_width=4, stroke_fill=b.WHITE)


def aviso_txt(r):
    if r["n"] == TOTAL:
        return "ÚLTIMO CASO: O MAIS DIFÍCIL!"
    if r["parte"] >= 3:
        return f"SÓ 2 PISTAS! QUE PAÍS É ESSE?"
    return "QUE PAÍS É ESSE?"


def pergunta_frames(r, inicios, fala, count, gancho=None, suspense=0.0, t_dica=None):
    """inicios = tempo em que cada pista aparece; fala = fim da última fala; depois conta `count`."""
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        ab = sum(1 for s in inicios if t >= s)
        quadro(img, r, ab, [t - s if t >= s else None for s in inicios])
        if t >= fala + count:
            topo(img, r, "E O PAÍS MISTERIOSO É...", b.YELLOW, t)
        elif gancho and t < max(inicios[1] if len(inicios) > 1 else 3.0, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        elif t_dica is not None and t >= t_dica:
            topo(img, r, "DICA EXTRA: " + r["dica"], (120, 230, 255), t)
        elif r.get("aviso") and int(t * 1.2) % 2 == 1:
            topo(img, r, r["aviso"], b.YELLOW, t)
        else:
            topo(img, r, aviso_txt(r), b.WHITE, t)
        lupa(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    art = "O" if r["pais"] in ("JAPÃO", "EGITO", "MÉXICO", "CANADÁ", "PERU", "QUÊNIA", "CHILE", "MARROCOS", "VIETNÃ",
                               "NEPAL", "PARAGUAI", "URUGUAI", "VATICANO", "CAZAQUISTÃO") else "A"
    if r["pais"] in ("ESTADOS UNIDOS",):
        art = "OS"
    if r["pais"] in ("PORTUGAL", "CUBA", "MADAGASCAR", "ISRAEL"):
        art = ""
    txt = (f"É {art} {r['pais']}!" if art else f"É {r['pais']}!") + "  +1 SE ACERTOU"
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        quadro(img, r, len(r["pistas"]), resolvido=True, tt=tt)
        topo(img, r, txt, (90, 255, 140), tt)
        lupa(img, 0.0, 1, tt, resolvido=True)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def pastas_nivel(img, parte, u):
    """Tela de nível: as 4 pastas (uma por nível); a do nível atual sobe e abre, o Palito aponta."""
    d = ImageDraw.Draw(img)
    for j in range(1, 5):
        x = 250 + (j - 1) * 370
        sobe = 60 * u if j == parte else 0
        y = 700 - sobe
        cor = NIVEL_COR[j] if j <= parte else (120, 120, 140)
        d.rounded_rectangle([x + 10, y - 42, x + 160, y + 10], 12, fill=tuple(int(v * 0.8) for v in cor))
        d.rounded_rectangle([x, y, x + 310, y + 250], 16, fill=cor, outline=b.WHITE, width=6)
        nome = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}[j]
        d.text((x + 155, y + 90), nome, font=nd.fit(d, nome, 52, 280), fill=b.WHITE, anchor="mm", stroke_width=4, stroke_fill=NAVY)
        d.text((x + 155, y + 175), f"CASOS {(j - 1) * 10 + 1}-{j * 10}", font=nd.fit(d, "CASOS 31-40", 38, 270),
               fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
    lu = emoji("1f50d", 170)
    img.alpha_composite(lu, (int(250 + (parte - 1) * 370 + 155 - lu.width / 2 + 60 * math.sin(u * 3)), 470))


def nivel_frames(r, d):
    p = r["parte"]
    c1 = NIVEL_COR[p]
    c2 = tuple(int(v * 0.4) for v in c1)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (960, 120), f"NÍVEL {p}", b.font(b.F_BLACK, int(110 * s)), b.WHITE, w=12)
        b.text_outline(dd, (960, 270), r["parte_nome"], nd.fit(dd, r["parte_nome"], int(170 * s), 1500), PAPEL, w=16)
        if p == 3:
            pul = 1 + 0.06 * math.sin(t * 8)
            dd.rounded_rectangle([960 - 520 * pul, 375, 960 + 520 * pul, 475], 50, fill=b.RED, outline=b.WHITE, width=8)
            b.text_outline(dd, (960, 426), "AGORA SÓ 2 PISTAS!", nd.fit(dd, "AGORA SÓ 2 PISTAS!", 74, 980), b.WHITE, w=6)
        else:
            txt = "CONTINUA COM SÓ 2 PISTAS" if p == 4 else "3 PISTAS POR CASO"
            b.text_outline(dd, (960, 426), txt, nd.fit(dd, txt, 70, 1300), b.WHITE, w=7)
        pastas_nivel(img, p, eg.pula(min(1.0, max(0.0, (t - 0.3) / 0.9))))
        b.put_palito(img, "apontando", 260, 1790, 1075)
        b.selo(img, 140, 1020, 0.6)
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 255, 255))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


INTRO_EMOJIS = ("1f575", "1f50d", "1f30d", "1f4c1")


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("O PAÍS MISTERIOSO", "40 CASOS", d, fotos=fotos, cor=2,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5
SUSP = lambda: dur(A("suspense.mp3")) + 0.6
GAP = 0.35                                  # respiro entre uma pista e a próxima


def tempos_pistas(r):
    """(inícios de cada pista, fim da última fala) contando do começo da pergunta."""
    ini, t = [], 0.1
    for k in range(len(r["pistas"])):
        ini.append(t)
        t += dur(A(f"q{r['n']}_{k + 1}.mp3")) + GAP
    return ini, t


def dica_em(r, fala, count):
    return fala + count * 0.3 if r.get("dica") else None


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            t += dur(A(f"parte{r['parte']}.mp3")) + 1.2 + 1.0
        t += 1.0 + tempos_pistas(r)[1] + r["count"] + dur(A(f"p{n}.mp3")) + 1.0
        if r.get("suspense"):
            t += SUSP()
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 12, 18, 21, 31, 39):
        r = R[k]
        ini, fala = tempos_pistas(r)
        if k in (21, 31):
            fr.append(list(nivel_frames(R[20 if k == 21 else 30], 1.6))[-1])
        pf = list(pergunta_frames(r, ini, fala, r["count"], GANCHO if k == 0 else None, t_dica=dica_em(r, fala, r["count"])))
        fr.append(pf[int((ini[1] + 0.5) * FPS) if k == 0 else int((fala + r["count"] * 0.75) * FPS)])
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
    tmp = tempfile.mkdtemp(prefix="quiz_pistas_")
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
        ini, fala = tempos_pistas(r)
        count = r["count"]
        susp = SUSP() if r.get("suspense") else 0.0
        gancho = GANCHO if n == 1 else None
        td = dica_em(r, fala, count)
        primeiro = next(pergunta_frames(r, ini, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        if n == 1:
            marcas["primeira_pergunta"] = t0
        for k, s in enumerate(ini):
            tl.sound(sfx["pop"], at=t0 + s, vol=0.7)
            tl.sound(A(f"q{n}_{k + 1}.mp3"), at=t0 + s + 0.05)
        op.sons_pergunta(tl, sfx, t0 + fala, fala=0.0, count=count, entrada=False)
        if td is not None:
            tl.sound(sfx["pop"], at=t0 + td)
            tl.sound(A("dica.mp3"), at=t0 + td + 0.1)
        if susp:
            tl.sound(A("suspense.mp3"), at=t0 + fala + count + 0.15)
            tl.sound(sfx["rufar"], at=t0 + fala + count + 0.1, vol=0.6)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, ini, fala, count, gancho, susp, td):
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
