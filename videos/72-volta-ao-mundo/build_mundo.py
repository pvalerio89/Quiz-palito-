"""Quiz Palito — vídeo 72 "VOLTA AO MUNDO EM 40 PERGUNTAS" (geografia em 4 níveis, estilo AEROPORTO, ~13 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 71 foi GIBI e o 70 RELÓGIO): céu de dia com nuvens
andando e um avião cruzando no FUNDO; a pergunta num CARTÃO DE EMBARQUE branco (canhoto colorido com o emoji ou a
bandeira, picote e o voo "QP0NN"); as 3 alternativas num PAINEL DE PARTIDAS preto com letras amarelas, uma embaixo
da outra; à direita a JANELINHA DO AVIÃO com a contagem e o anel do tempo, e o Palito embaixo.
Na resposta a linha certa fica verde "CONFIRMADO", as outras apagam "CANCELADO", e o avião passa voando.
Análise 27/12 (Patrick aprovou): NÍVEIS que sobem (fácil, médio, difícil, impossível, com tela de nível e mapa da
rota) e VIRADA no meio: do nível 3 em diante cada acerto vale 2 pontos. 1ª pergunta em até 10 s.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da imagem. Gancho, aviso, dica e resultado ficam na
barra do topo. Transição SPLASH, inscreva+like depois da 3ª, dicas, suspense, última com coração, fim com "inscreva-se".
Uso: py -3 build_mundo.py            (monta quiz-palito-volta-ao-mundo.mp4)
     py -3 build_mundo.py --previa   (prancha em previa/)
     py -3 build_mundo.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, random, sys, tempfile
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
SAIDA = os.path.join(HERE, "quiz-palito-volta-ao-mundo.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Fluffing a Duck.mp3")
GANCHO = "40 PERGUNTAS: CADA NÍVEL MAIS DIFÍCIL!"
CURTIR_DEPOIS = 3
AVIAO = "2708"
# céu de cada nível (em cima, embaixo) e cor do nível
CEU = {1: ((90, 180, 250), (200, 235, 255)), 2: ((60, 140, 230), (170, 215, 250)),
       3: ((235, 130, 70), (255, 205, 140)), 4: ((70, 40, 140), (230, 110, 120))}
NIVEL_COR = {1: (40, 170, 80), 2: (240, 175, 20), 3: (235, 100, 30), 4: (210, 30, 60)}
NAVY = (20, 35, 75)
AMBAR = (255, 200, 40)
QUADRO = (22, 24, 32)
VERDE = (40, 175, 80)
PAINEL = (40, 140, 1500, 480)
STUB = 330
LIN_X0, LIN_X1, LIN_H = 40, 1500, 160
LIN_Y = (515, 700, 885)
JANELA = (1715, 330, 140)
PAL = (470, 1715, 1068)
LETRAS = "ABC"
eg.TXT["ultima"] = ("ÚLTIMA", "PARADA", "A MAIS DIFÍCIL!")
_cache = {}                              # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def nuvem(tam, seed):
    k = ("nv", tam, seed)
    if k not in _cache:
        rnd = random.Random(seed)
        w, h = tam, int(tam * 0.45)
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for _ in range(7):
            rr = rnd.randint(int(h * 0.35), int(h * 0.55))
            x = rnd.randint(20 + rr, w + 20 - rr)
            y = rnd.randint(20 + rr, h + 20 - rr // 2) if h + 20 - rr // 2 > 20 + rr else 20 + rr
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 215))
        d.rounded_rectangle([20, h - 10, w + 20, h + 20], 20, fill=(255, 255, 255, 215))
        _cache[k] = im.filter(ImageFilter.GaussianBlur(3))
    return _cache[k]


NUVENS = [(420, 120, 1, 22), (300, 560, 2, 35), (520, 900, 3, 18), (260, 300, 4, 40), (380, 760, 5, 28), (340, 1000, 6, 30)]


def ceu(parte):
    k = ("ceu", parte)
    if k not in _cache:
        _cache[k] = b.gradient(*CEU[parte]).convert("RGBA")
    return _cache[k]


def fundo(parte, t=0.0):
    img = ceu(parte).copy()
    for j, (tam, y, seed, vel) in enumerate(NUVENS):
        nv = nuvem(tam, seed)
        x = int((j * 380 + vel * t) % (W + 600)) - 500
        img.alpha_composite(nv, (x, y))
    av = emoji(AVIAO, 90)                       # aviãozinho longe, cruzando devagar
    x = int((t * 60 + 300 * parte) % (W + 400)) - 200
    img.alpha_composite(av, (x, 1000 - int(40 * math.sin(t * 0.7))))
    return img


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    nc = NIVEL_COR[r["parte"]]
    d.rounded_rectangle([30, 25, 470, 115], 45, fill=nc, outline=b.WHITE, width=5)
    nn = f"NÍVEL {r['parte']}: {r['parte_nome']}"
    d.text((250, 71), nn, font=nd.fit(d, nn, 46, 400), fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
    d.rounded_rectangle([490, 25, 1500, 115], 45, fill=QUADRO, outline=AMBAR, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((995, 71), txt, font=nd.fit(d, txt, int(56 * s), 960), fill=cor, anchor="mm")
    d.rounded_rectangle([1520, 25, 1890, 115], 45, fill=b.WHITE, outline=nc, width=6)
    if r["vale"] == 2:
        d.text((1625, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 50), fill=NAVY, anchor="mm")
        d.rounded_rectangle([1725, 37, 1878, 105], 34, fill=b.RED)
        d.text((1801, 71), "VALE 2", font=b.font(b.F_BLACK, 36), fill=b.WHITE, anchor="mm")
    else:
        d.text((1705, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 56), fill=NAVY, anchor="mm")


def cartao_embarque(r):
    k = ("p", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "p"]:
            del _cache[kk]
        x0, y0, x1, y1 = PAINEL
        w, h = x1 - x0, y1 - y0
        im = Image.new("RGBA", (w + 20, h + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([14, 20, w + 14, h + 20], 38, fill=(0, 0, 0, 70))            # sombra
        d.rounded_rectangle([0, 0, w, h], 38, fill=(252, 252, 248))
        nc = NIVEL_COR[r["parte"]]
        d.rounded_rectangle([0, 0, STUB, h], 38, fill=nc)
        d.rectangle([STUB - 40, 0, STUB, h], fill=nc)
        for y in range(18, h - 10, 34):                                                   # picote
            d.line([(STUB + 2, y), (STUB + 2, y + 18)], fill=(150, 150, 160), width=5)
        mask = Image.new("L", im.size, 255)                                               # furinhos do picote
        dm = ImageDraw.Draw(mask)
        dm.ellipse([STUB - 26, -26, STUB + 30, 30], fill=0)
        dm.ellipse([STUB - 26, h - 30, STUB + 30, h + 26], fill=0)
        im.putalpha(Image.composite(im.getchannel("A"), Image.new("L", im.size, 0), mask))
        d = ImageDraw.Draw(im)
        d.ellipse([STUB / 2 - 125, h / 2 - 125, STUB / 2 + 125, h / 2 + 125], fill=(255, 255, 255), outline=NAVY, width=6)
        e = emoji(r["emoji"], 210 if r.get("bandeira") else 175)
        im.alpha_composite(e, (int(STUB / 2 - e.width / 2), int(h / 2 - e.height / 2)))
        cab = f"CARTÃO DE EMBARQUE   ·   VOO QP{r['n']:03d}"
        d.text((STUB + 50, 42), cab, font=b.font(b.F_BOLD, 30), fill=(120, 125, 140), anchor="lm")
        ae = emoji(AVIAO, 44)
        im.alpha_composite(ae, (w - 80, 20))
        txt, maxw = r["pergunta"], w - STUB - 100
        for tam in (72, 66, 60, 54, 48):
            f = b.font(b.F_BLACK, tam)
            ls = nd.wrap(d, txt, f, maxw)
            if len(ls) <= 3 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.15)
        y = h / 2 + 22 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((STUB + 50 + maxw / 2, y), ln, font=f, fill=NAVY, anchor="mm")
            y += lh
        _cache[k] = im
    return _cache[k]


def linha(i, txt, estado=None):
    """Linha do painel de partidas. estado None = normal, 'certo' = verde, 'errado' = apagado."""
    k = ("l", i, txt, estado)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "l"]) > 12:
            for kk in [kk for kk in _cache if kk[0] == "l"]:
                del _cache[kk]
        w, h = LIN_X1 - LIN_X0, LIN_H
        im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([10, 14, w + 10, h + 14], 30, fill=(0, 0, 0, 90))
        fundo_l = VERDE if estado == "certo" else QUADRO
        d.rounded_rectangle([0, 0, w, h], 30, fill=fundo_l, outline=(70, 75, 90) if estado != "certo" else b.WHITE, width=6)
        # plaquinha da letra (estilo letreiro de aeroporto, com a dobra no meio)
        d.rounded_rectangle([22, 18, 152, h - 18], 16, fill=(45, 48, 60))
        d.line([(22, h / 2), (152, h / 2)], fill=(15, 15, 20), width=4)
        d.text((87, h / 2), LETRAS[i], font=b.font(b.F_BLACK, 96), fill=AMBAR if estado != "certo" else b.WHITE, anchor="mm")
        cor_txt = b.WHITE if estado == "certo" else AMBAR
        maxw = w - 580
        f = b.font(b.F_BLACK, 80)
        while d.textlength(txt, font=f) > maxw and f.size > 40:
            f = b.font(b.F_BLACK, f.size - 2)
        d.text((190, h / 2), txt, font=f, fill=cor_txt, anchor="lm")
        st, cst = {"certo": ("CONFIRMADO", b.WHITE), "errado": ("CANCELADO", (255, 90, 90))}.get(estado, (f"PORTÃO {LETRAS[i]}", (170, 175, 190)))
        d.text((w - 40, h / 2), st, font=b.font(b.F_BLACK, 44), fill=cst, anchor="rm")
        if estado == "errado":
            im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.35)).enhance(0.6)
        _cache[k] = im
    return _cache[k]


def linhas(img, r, t, estados=None, sc_certo=1.0):
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.6 else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.12 * i) / 0.35))))
        cx = LIN_X0 + (LIN_X1 - LIN_X0) / 2 + 10 - int((1 - u) * 1700)
        cy = LIN_Y[i] + LIN_H / 2 + 10
        op.colar(img, linha(i, txt, st), cx, cy, sc_certo if st == "certo" else 1.0)


def janela(img, frac, count, t):
    """Janelinha do avião: o anel amarelo esvazia e o número conta para trás."""
    cx, cy, rr = JANELA
    k = ("jan",)
    if k not in _cache:
        im = Image.new("RGBA", (2 * rr + 80, 2 * rr + 80), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = rr + 40
        d.rounded_rectangle([c - rr - 30, c - rr - 38, c + rr + 30, c + rr + 38], 120, fill=(235, 238, 245), outline=(150, 155, 170), width=6)
        d.rounded_rectangle([c - rr + 6, c - rr - 2, c + rr - 6, c + rr + 2], 100, fill=(120, 190, 250))
        d.ellipse([c - rr + 40, c + 10, c + rr - 30, c + rr], fill=(255, 255, 255, 200))
        _cache[k] = im
    sp = _cache[k]
    img.alpha_composite(sp, (cx - sp.width // 2, cy - sp.height // 2))
    d = ImageDraw.Draw(img)
    box = [cx - rr - 18, cy - rr - 26, cx + rr + 18, cy + rr + 26]
    if frac > 0.002:
        d.arc(box, -90, -90 + 360 * frac, fill=AMBAR if frac >= 0.3 else b.RED, width=16)
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.text((cx, cy), str(n) if n > 0 else "0", font=b.font(b.F_BLACK, int(150 * sc)),
           fill=b.WHITE if frac >= 0.3 else b.RED, anchor="mm", stroke_width=8, stroke_fill=NAVY)


def aviso_txt(r):
    if r["n"] == TOTAL:
        return "ÚLTIMA PARADA DA VIAGEM!"
    return f"VALE 2 PONTOS! FALTAM {TOTAL - r['n'] + 1}" if r["vale"] == 2 else f"QUAL É A CERTA? FALTAM {TOTAL - r['n'] + 1}"


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0, t_dica=None):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        img.alpha_composite(cartao_embarque(r), PAINEL[:2])
        linhas(img, r, t)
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
        janela(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(3)]
    gy = LIN_Y[c] + LIN_H / 2
    av = emoji(AVIAO, 170)
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        x = int(-200 + (W + 400) * min(1.0, tt / 1.6))             # avião passa ATRÁS do cartão e do painel (nada por cima)
        if tt < 1.6:
            img.alpha_composite(av, (x, int(440 + 20 * math.sin(tt * 4))))
        img.alpha_composite(cartao_embarque(r), PAINEL[:2])
        dd = ImageDraw.Draw(img)
        sc = 1 + 0.04 * op.pula(min(1.0, tt / 0.35)) + 0.008 * math.sin(tt * 6)
        cxm = LIN_X0 + (LIN_X1 - LIN_X0) / 2 + 10
        dd.rounded_rectangle([cxm - (LIN_X1 - LIN_X0) * sc / 2 - 14, gy + 10 - LIN_H * sc / 2 - 14,
                              cxm + (LIN_X1 - LIN_X0) * sc / 2 + 14, gy + 10 + LIN_H * sc / 2 + 14], 40, fill=(255, 240, 120))
        linhas(img, r, 9, est, sc)
        pts = "+2 SE ACERTOU" if r["vale"] == 2 else "+1 SE ACERTOU"
        topo(img, r, f"{LETRAS[c]}) {r['opcoes'][c]}!  {pts}", (90, 255, 140), tt)
        janela(img, 0.0, 1, tt)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def rota(img, parte, u):
    """Mapa da rota: 4 paradas (níveis) e o avião chegando na parada do nível."""
    d = ImageDraw.Draw(img)
    xs = [300, 650, 1000, 1350]
    y = 800
    for x in range(xs[0], xs[-1], 40):
        d.line([(x, y), (x + 22, y)], fill=b.WHITE, width=8)
    for j, x in enumerate(xs, 1):
        cor = NIVEL_COR[j] if j <= parte else (200, 200, 210)
        d.ellipse([x - 42, y - 42, x + 42, y + 42], fill=cor, outline=b.WHITE, width=7)
        d.text((x, y), str(j), font=b.font(b.F_BLACK, 50), fill=b.WHITE, anchor="mm")
        d.text((x, y + 80), {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}[j], font=b.font(b.F_BLACK, 38),
               fill=b.WHITE, anchor="mm", stroke_width=4, stroke_fill=NAVY)
    x0, x1 = xs[max(0, parte - 2)], xs[parte - 1]
    x = x0 + (x1 - x0) * min(1.0, u)
    av = emoji(AVIAO, 90)
    img.alpha_composite(av, (int(x - av.width / 2), int(y - 95 - av.height / 2)))


def nivel_frames(r, d):
    p = r["parte"]
    c1 = NIVEL_COR[p]
    c2 = tuple(int(v * 0.45) for v in c1)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (960, 200), f"NÍVEL {p}", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (960, 380), r["parte_nome"], nd.fit(dd, r["parte_nome"], int(190 * s), 1500), AMBAR, w=16)
        if p == 3:
            pul = 1 + 0.06 * math.sin(t * 8)
            dd.rounded_rectangle([960 - 520 * pul, 500, 960 + 520 * pul, 610], 55, fill=b.RED, outline=b.WHITE, width=8)
            b.text_outline(dd, (960, 556), "AGORA VALE O DOBRO!", nd.fit(dd, "AGORA VALE O DOBRO!", 76, 980), b.WHITE, w=6)
        else:
            txt = "VALENDO 2 PONTOS CADA" if p == 4 else "10 PERGUNTAS"
            b.text_outline(dd, (960, 556), txt, nd.fit(dd, txt, 76, 1200), b.WHITE, w=7)
        rota(img, p, eg.pula(min(1.0, t / 1.2)))
        b.selo(img, 960, 990, 0.8)
        b.put_palito(img, "maos_na_cintura", 520, 1730, 1080 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 255, 255))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


INTRO_EMOJIS = ("1f30d", "2708", "1f5fa", "1f9f3")


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("VOLTA AO MUNDO", "40 PERGUNTAS", d, fotos=fotos, cor=1,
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
    for k in (0, 10, 19, 22, 32, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (22, 32):
            fr.append(list(nivel_frames(R[20 if k == 22 else 30], 1.4))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None, t_dica=dica_em(r, fala, r["count"])))
        fr.append(pf[15 if k == 0 else int((fala + r["count"] * 0.75) * FPS)])
        fr.append(list(resposta_frames(r, 1.0))[18])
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
    tmp = tempfile.mkdtemp(prefix="quiz_mundo_")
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
