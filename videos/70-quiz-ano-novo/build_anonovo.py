"""Quiz Palito — vídeo 70 "QUIZ DE ANO NOVO" (40 perguntas, estilo CONTAGEM PARA A MEIA-NOITE, ~12 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 69 foi DUELO com 2 cartões): céu de noite com
estrelas e fogos de artifício no FUNDO, painel da pergunta em cima (emoji num círculo dourado + texto grande),
3 alternativas A/B/C em cartões dourados LADO A LADO embaixo, e na coluna da direita um RELÓGIO cujo ponteiro
corre até o 12 (meia-noite) enquanto o tempo acaba, com o Palito embaixo. Na barra do topo, a contagem
"FALTAM N PARA A VIRADA!". Na resposta o cartão certo fica verde e brilha, os outros apagam, e explode um fogo
atrás dele.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da imagem. Gancho, aviso, dica e resultado ficam na
barra do topo; os fogos ficam atrás dos cartões.
4 partes de 10 (Tradições, Calendário, Fogos e festa, O mundo na virada). Transição SPLASH, inscreva+like depois
da 3ª, dica falada em 2, suspense com rufar, última com coração, fim com "inscreva-se".
Uso: py -3 build_anonovo.py            (monta quiz-palito-ano-novo.mp4)
     py -3 build_anonovo.py --previa   (prancha em previa/)
     py -3 build_anonovo.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance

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
SAIDA = os.path.join(HERE, "quiz-palito-ano-novo.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Wallpaper.mp3")
GANCHO = "40 PERGUNTAS ATÉ A VIRADA!"
CURTIR_DEPOIS = 3
OURO = (245, 195, 60)
PARTE_COR = {1: ((60, 30, 120), (15, 8, 45)), 2: ((20, 60, 130), (5, 15, 50)),
             3: ((120, 25, 80), (40, 5, 35)), 4: ((15, 90, 110), (4, 25, 40))}
PAINEL = (40, 140, 1500, 470)
EMO = (210, 305, 135)
CARD_W, CARD_H, CARD_Y = 470, 520, 520
CARD_X = (40, 535, 1030)
CLOCK = (1720, 285, 130)
PAL = (470, 1720, 1068)
VERDE = (40, 175, 80)
LETRAS = "ABC"
eg.TXT["ultima"] = ("ÚLTIMA", "PERGUNTA", "A MAIS DIFÍCIL!")
_cache = {}                              # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def ceu(parte):
    k = ("ceu", parte)
    if k not in _cache:
        img = b.gradient(*PARTE_COR[parte][::-1]).convert("RGBA")
        d = ImageDraw.Draw(img)
        rnd = random.Random(70 + parte)
        for _ in range(160):
            x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice((1, 1, 2, 2, 3))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(90, 220)))
        _cache[k] = img
    return _cache[k]


CORES_FOGO = [(255, 90, 90), (255, 215, 80), (120, 200, 255), (160, 255, 140), (255, 130, 230), (255, 255, 255)]


def fogo(d, cx, cy, u, cor, raio=170, raios=18):
    """Um fogo de artifício: u de 0 a 1 (abre e some)."""
    if not 0 <= u <= 1:
        return
    rr = raio * (1 - (1 - u) ** 2.2)
    a = int(255 * (1 - u) ** 0.8)
    for j in range(raios):
        ang = j * 2 * math.pi / raios
        x1, y1 = cx + math.cos(ang) * rr * 0.55, cy + math.sin(ang) * rr * 0.55 + 18 * u * u
        x2, y2 = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr + 40 * u * u
        d.line([(x1, y1), (x2, y2)], fill=cor + (a,), width=5)
        d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill=cor + (a,))


# lugares do fundo onde os fogos aparecem (atrás de tudo; só se vê nas bordas e entre os cartões)
PONTOS_FOGO = [(1530, 120), (1880, 640), (760, 490), (1250, 1050), (300, 1060), (1610, 820), (1000, 130)]


def fundo(parte, t=0.0):
    img = ceu(parte).copy()
    d = ImageDraw.Draw(img)
    for j, (x, y) in enumerate(PONTOS_FOGO):
        per = 2.3 + 0.37 * j
        u = ((t + j * 0.83) % per) / 1.5
        fogo(d, x, y, u, CORES_FOGO[(j + int((t + j * 0.83) / per)) % len(CORES_FOGO)], raio=120 + 15 * (j % 3))
    return img


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 25, 430, 115], 45, fill=OURO, outline=b.WHITE, width=5)
    nn = r["parte_nome"]
    d.text((230, 71), nn, font=nd.fit(d, nn, 46, 360), fill=(40, 20, 70), anchor="mm")
    d.rounded_rectangle([450, 25, 1500, 115], 45, fill=(10, 10, 35), outline=OURO, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((975, 71), txt, font=nd.fit(d, txt, int(58 * s), 1000), fill=cor, anchor="mm")
    d.rounded_rectangle([1560, 25, 1890, 115], 45, fill=b.WHITE, outline=OURO, width=6)
    d.text((1725, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 56), fill=(40, 20, 70), anchor="mm")


def painel(r):
    k = ("p", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "p"]:
            del _cache[kk]
        x0, y0, x1, y1 = PAINEL
        im = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], 40, fill=(10, 10, 38, 235), outline=OURO, width=7)
        ex, ey, er = EMO[0] - x0, EMO[1] - y0, EMO[2]
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 248, 225), outline=OURO, width=8)
        e = emoji(r["emoji"], 190)
        im.alpha_composite(e, (ex - e.width // 2, ey - e.height // 2))
        txt, maxw = r["pergunta"], 1080
        for tam in (74, 68, 62, 56, 50):
            f = b.font(b.F_BLACK, tam)
            ls = nd.wrap(d, txt, f, maxw)
            if len(ls) <= 3 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.15)
        y = (y1 - y0) / 2 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((370 + maxw / 2, y), ln, font=f, fill=b.WHITE, anchor="mm")
            y += lh
        _cache[k] = im
    return _cache[k]


def cartao(i, txt, estado=None):
    """estado None = normal, 'certo' = verde, 'errado' = apagado."""
    k = ("c", i, txt, estado)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "c"]) > 12:
            for kk in [kk for kk in _cache if kk[0] == "c"]:
                del _cache[kk]
        im = Image.new("RGBA", (CARD_W + 24, CARD_H + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        fill = VERDE if estado == "certo" else (45, 30, 120)
        d.rounded_rectangle([14, 18, CARD_W + 14, CARD_H + 18], 44, fill=(0, 0, 0, 110))
        d.rounded_rectangle([0, 0, CARD_W, CARD_H], 44, fill=fill, outline=OURO if estado != "certo" else b.WHITE, width=12)
        d.ellipse([CARD_W / 2 - 62, 40, CARD_W / 2 + 62, 164], fill=OURO, outline=b.WHITE, width=6)
        d.text((CARD_W / 2, 104), LETRAS[i], font=b.font(b.F_BLACK, 84), fill=(40, 20, 70), anchor="mm")
        maxw = CARD_W - 60
        for tam in (78, 70, 62, 54, 48, 42):
            f = b.font(b.F_BLACK, tam)
            ls = nd.wrap(d, txt, f, maxw)
            if len(ls) <= 3 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.15)
        y = 345 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((CARD_W / 2, y), ln, font=f, fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=(20, 10, 40))
            y += lh
        if estado == "errado":
            im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.15)).enhance(0.55)
        _cache[k] = im
    return _cache[k]


def relogio(img, frac, count, t):
    """Relógio da meia-noite: o ponteiro corre até o 12 quando o tempo acaba."""
    cx, cy, rr = CLOCK
    k = ("clk",)
    if k not in _cache:
        im = Image.new("RGBA", (2 * rr + 40, 2 * rr + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = rr + 20
        d.ellipse([c - rr - 14, c - rr - 14, c + rr + 14, c + rr + 14], fill=OURO)
        d.ellipse([c - rr, c - rr, c + rr, c + rr], fill=(250, 246, 232))
        for h in range(12):
            ang = math.radians(h * 30 - 90)
            l1 = rr - (30 if h % 3 == 0 else 18)
            d.line([(c + math.cos(ang) * l1, c + math.sin(ang) * l1), (c + math.cos(ang) * (rr - 8), c + math.sin(ang) * (rr - 8))],
                   fill=(40, 20, 70), width=8 if h % 3 == 0 else 4)
        d.text((c, c - rr + 55), "12", font=b.font(b.F_BLACK, 44), fill=(200, 30, 50), anchor="mm")
        _cache[k] = im
    sp = _cache[k]
    img.alpha_composite(sp, (cx - sp.width // 2, cy - sp.height // 2))
    d = ImageDraw.Draw(img)
    if frac > 0.002:   # parte que falta até o 12 (vermelho clarinho)
        d.pieslice([cx - rr + 12, cy - rr + 12, cx + rr - 12, cy + rr - 12], -90 - 360 * frac * 0.5, -90,
                   fill=(255, 120, 120, 90) if frac < 0.3 else (120, 200, 255, 80))
    ang = math.radians(-90 - 180 * frac)          # meia volta até o 12
    d.line([(cx, cy), (cx + math.cos(ang) * (rr - 30), cy + math.sin(ang) * (rr - 30))], fill=(40, 20, 70), width=12)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(200, 30, 50))
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.rounded_rectangle([cx - 85, cy + rr + 25, cx + 85, cy + rr + 125], 40,
                        fill=b.RED if frac < 0.3 else (10, 10, 35), outline=OURO, width=5)
    d.text((cx, cy + rr + 77), str(n) if n > 0 else "0", font=b.font(b.F_BLACK, int(74 * sc)), fill=b.WHITE, anchor="mm")


def cartoes(img, r, t, estados=None, sc_certo=1.0):
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.5 else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.12 * i) / 0.35))))
        cx = CARD_X[i] + CARD_W / 2 + 12
        cy = CARD_Y + CARD_H / 2 + 12 + int((1 - u) * 600)
        op.colar(img, cartao(i, txt, st), cx, cy, sc_certo if st == "certo" else (0.95 if st == "errado" else 1.0))


def faltam(r):
    return "ÚLTIMA ANTES DA VIRADA!" if r["n"] == TOTAL else f"FALTAM {TOTAL - r['n'] + 1} PARA A VIRADA!"


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0, t_dica=None):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        img.alpha_composite(painel(r), PAINEL[:2])
        cartoes(img, r, t)
        if t >= fala + count:
            topo(img, r, "E A RESPOSTA É...", b.YELLOW, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        elif t_dica is not None and t >= t_dica:
            topo(img, r, "DICA: " + r["dica"], (120, 230, 255), t)
        elif r.get("aviso") and int(t * 1.2) % 2 == 1:
            topo(img, r, r["aviso"], b.YELLOW, t)
        else:
            topo(img, r, faltam(r), b.WHITE, t)
        relogio(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(3)]
    gx = CARD_X[c] + CARD_W / 2
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        dd = ImageDraw.Draw(img)
        for j in range(3):                                    # fogo grande ATRÁS do cartão certo
            fogo(dd, gx + (j - 1) * 150, CARD_Y + 40 + 60 * (j % 2), (tt - 0.15 * j) / 1.4,
                 CORES_FOGO[(r["n"] + j) % len(CORES_FOGO)], raio=300, raios=24)
        img.alpha_composite(painel(r), PAINEL[:2])
        sc = 1 + 0.06 * op.pula(min(1.0, tt / 0.35)) + 0.012 * math.sin(tt * 6)
        dd.rounded_rectangle([gx - CARD_W * sc / 2 - 16, CARD_Y + CARD_H / 2 - CARD_H * sc / 2 - 16,
                              gx + CARD_W * sc / 2 + 16, CARD_Y + CARD_H / 2 + CARD_H * sc / 2 + 16], 56, fill=(255, 240, 120))
        cartoes(img, r, 9, est, sc)
        txt = f"{LETRAS[c]}) {r['opcoes'][c]}!  +1 SE ACERTOU"
        topo(img, r, txt, (90, 255, 140), tt)
        relogio(img, 0.0, 1, tt)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def parte_frames(r, d):
    c1, c2 = PARTE_COR[r["parte"]]
    nn = r["parte_nome"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        for j in range(4):
            fogo(dd, 250 + j * 470, 200 + 120 * (j % 2), ((t + j * 0.3) % 1.6) / 1.4, CORES_FOGO[j], raio=180)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 300), f"PARTE {r['parte']}", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 500), nn, nd.fit(dd, nn, int(160 * s), 1250), OURO, w=16)
        b.text_outline(dd, (720, 690), "10 PERGUNTAS", nd.fit(dd, "10 PERGUNTAS", 76, 1200), b.WHITE, w=7)
        b.selo(img, 720, 900, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 248, 225))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


INTRO_EMOJIS = ("1f389", "1f973", "1f38a", "2728")


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("QUIZ DE ANO NOVO", "40 PERGUNTAS", d, fotos=fotos, cor=2,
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
            t += dur(A(f"parte{r['parte']}.mp3")) + 0.9 + 1.0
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
    for k in (0, 8, 14, 22, 34, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (14, 34):
            fr.append(list(parte_frames(R[10 if k == 14 else 30], 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None, t_dica=dica_em(r, fala, r["count"])))
        fr.append(pf[15 if k == 0 else int((fala + r["count"] * 0.7) * FPS)])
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
    tmp = tempfile.mkdtemp(prefix="quiz_anonovo_")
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
            fr = list(parte_frames(r, dur(v) + 0.9))
            motion.sons(tl, sfx, "splash")
            for f in motion.transicao(ultimo, fr[0], "splash"):
                tl.frame(f)
            tl.sound(sfx["acerto"], at=tl.t + 0.1, vol=0.5)
            tl.sound(v, at=tl.t + 0.3)
            for f in fr:
                tl.frame(f)
                ultimo = f
            print(f"parte {r['parte']} ({tl.t / 60:.1f} min)", flush=True)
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
