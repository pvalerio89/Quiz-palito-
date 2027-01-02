"""Quiz Palito — vídeo 75 "ACHE O INTRUSO" (40 rodadas em 4 níveis, estilo LOUSA DE ESCOLA, ~12 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 74 foi MESA DE DETETIVE sem alternativas, o 73 PALCO
com grade 2x2): uma LOUSA verde com moldura de madeira e a canaleta com giz e apagador embaixo; tudo escrito a GIZ
(com falhas do giz); 4 CARTÕES de papel colados com fita, LADO A LADO, com a letra A/B/C/D em giz embaixo. Na
resposta o intruso ganha um CÍRCULO DE GIZ vermelho (desenhado aos poucos), os outros ficam apagados e a REGRA aparece
escrita embaixo dos cartões. O cronômetro é um relógio de giz sendo apagado.
Análise 27/12 (Patrick aprovou): NÍVEIS que sobem (fácil, médio, difícil, impossível, tela de nível na lousa) e
VIRADA no meio: do nível 3 em diante a lousa NÃO diz mais o tema ("qual é o intruso?"). 1ª pergunta em até 10 s.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da imagem: gancho, aviso, dica e resultado ficam na linha
de cima da lousa, fora dos cartões. Transição SPLASH, inscreva+like depois da 3ª, dicas, suspense, última com
coração, fim com "inscreva-se".
Uso: py -3 build_intruso.py            (monta quiz-palito-ache-o-intruso.mp4)
     py -3 build_intruso.py --previa   (prancha em previa/)
     py -3 build_intruso.py --duracao  (só calcula a duração pelo tamanho das falas)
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
SAIDA = os.path.join(HERE, "quiz-palito-ache-o-intruso.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Carefree.mp3")
GANCHO = "40 RODADAS: QUANTOS INTRUSOS VOCÊ ACHA?"
CURTIR_DEPOIS = 3
LOUSA = {1: ((44, 92, 66), (26, 60, 42)), 2: ((32, 78, 84), (18, 48, 55)),
         3: ((52, 58, 66), (30, 34, 40)), 4: ((34, 36, 38), (16, 17, 19))}
NIVEL_COR = {1: (120, 230, 140), 2: (255, 215, 90), 3: (255, 160, 90), 4: (255, 110, 120)}
GIZ = (245, 245, 235)
GIZ_AM = (255, 235, 130)
GIZ_VM = (255, 95, 95)
NAVY = (25, 30, 45)
MAD = (125, 80, 42)
CART_W, CART_H, CART_Y = 318, 400, 350
CART_X = [60 + i * (CART_W + 26) for i in range(4)]
RELOGIO = (1665, 330, 118)
PAL = (340, 1700, 1020)
LETRAS = "ABCD"
eg.TXT["ultima"] = ("ÚLTIMA", "RODADA", "A MAIS DIFÍCIL!")
_cache = {}                              # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def textura():
    """Ruído do giz (falhas): 0..255, tamanho da tela. Fixo."""
    if "tex" not in _cache:
        rnd = random.Random(3)
        m = Image.new("L", (W // 2, H // 2), 235)
        d = ImageDraw.Draw(m)
        for _ in range(26000):
            x, y = rnd.randrange(W // 2), rnd.randrange(H // 2)
            d.point((x, y), fill=rnd.choice((90, 140, 170)))
        _cache["tex"] = m.resize((W, H), Image.NEAREST)
    return _cache["tex"]


def _giz_sprite(txt, size, cor, maxw):
    k = ("g", txt, size, cor, maxw)
    if k not in _cache:
        gs = [kk for kk in _cache if kk[0] == "g"]
        if len(gs) > 80:
            for kk in gs[:40]:
                del _cache[kk]
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        f = nd.fit(d0, txt, size, maxw) if maxw else b.font(b.F_BLACK, size)
        x0, y0, x1, y1 = d0.textbbox((0, 0), txt, font=f, anchor="lt")
        pad = 6
        lay = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), cor + (0,))
        ImageDraw.Draw(lay).text((pad - x0, pad - y0), txt, font=f, fill=cor + (255,), anchor="lt")
        tx = textura().crop((0, 0, lay.width, lay.height)) if lay.width <= W and lay.height <= H else None
        if tx is not None:
            from PIL import ImageChops
            lay.putalpha(ImageChops.multiply(lay.getchannel("A"), tx))
        _cache[k] = lay
    return _cache[k]


def giz(img, xy, txt, size, cor=GIZ, anchor="mm", maxw=None):
    """Escreve a giz: texto com as falhas da textura (sprite guardado, só texto)."""
    sp = _giz_sprite(txt, size, cor, maxw)
    x, y = xy
    if anchor[0] == "m":
        x -= sp.width / 2
    elif anchor[0] == "r":
        x -= sp.width
    y -= sp.height / 2
    img.alpha_composite(sp, (int(x), int(y)))


def lousa(parte):
    k = ("lousa", parte)
    if k not in _cache:
        img = b.gradient(*LOUSA[parte]).convert("RGBA")
        rnd = random.Random(parte)
        manch = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dm = ImageDraw.Draw(manch)
        for _ in range(40):                                                  # marcas de apagador
            x, y = rnd.randrange(W), rnd.randrange(H)
            w, h = rnd.randrange(150, 420), rnd.randrange(50, 120)
            dm.rounded_rectangle([x, y, x + w, y + h], 40, fill=(255, 255, 255, rnd.randrange(6, 14)))
        img.alpha_composite(manch.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 22], fill=MAD)                                  # moldura
        d.rectangle([0, 0, 22, H], fill=MAD)
        d.rectangle([W - 22, 0, W, H], fill=MAD)
        d.rectangle([0, 1040, W, H], fill=MAD)                                # canaleta
        d.rectangle([0, 1036, W, 1046], fill=(95, 58, 28))
        for x, c in ((300, (250, 250, 245)), (350, (255, 230, 120)), (1180, (255, 140, 140))):   # giz
            d.rounded_rectangle([x, 1020, x + 90, 1040], 8, fill=c)
        d.rounded_rectangle([700, 1000, 900, 1040], 8, fill=(80, 60, 50))      # apagador
        d.rectangle([700, 1025, 900, 1040], fill=(210, 205, 200))
        _cache[k] = img
    return _cache[k]


def fundo(parte, t=0.0):
    return lousa(parte).copy()


def topo(img, r, txt, cor=GIZ, t=0.0):
    giz(img, (45, 72), f"NÍVEL {r['parte']}: {r['parte_nome']}", 46, NIVEL_COR[r["parte"]], anchor="lm", maxw=440)
    giz(img, (950, 72), txt, 52, cor, maxw=900)
    giz(img, (1880, 72), f"RODADA {r['n']}/{TOTAL}", 46, GIZ, anchor="rm", maxw=420)
    d = ImageDraw.Draw(img)
    d.line([(40, 120), (1880, 120)], fill=(255, 255, 255, 60), width=3)


def pergunta_lousa(img, r):
    cor = GIZ_AM if r["parte"] >= 3 else GIZ
    giz(img, (740, 225), r["pergunta"], 92, cor, maxw=1380)


def cartao(r, i, estado=None):
    """Cartão de papel com fita. estado None = normal, 'certo' = o intruso (fica), 'outro' = apagado."""
    k = ("c", r["n"], i, estado)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "c"]) > 16:
            for kk in [kk for kk in _cache if kk[0] == "c"]:
                del _cache[kk]
        w, h = CART_W, CART_H
        im = Image.new("RGBA", (w + 30, h + 50), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([12, 30, w + 12, h + 34], fill=(0, 0, 0, 90))
        d.rectangle([4, 20, w + 4, h + 20], fill=(252, 250, 242))
        d.polygon([(w / 2 - 70, 6), (w / 2 + 70, 2), (w / 2 + 74, 40), (w / 2 - 66, 44)], fill=(240, 225, 150, 200))   # fita
        txt = r["cartas"][i]
        em = r["emojis"][i]
        cx = w / 2 + 4
        if em:
            e = emoji(em, 175)
            im.alpha_composite(e, (int(cx - e.width / 2), int(60 + 100 - e.height / 2)))
            ty, maxl = 325, 2
        else:
            ty, maxl = h / 2 + 20, 3
        maxw = w - 40
        for tam in (66, 60, 54, 50, 46, 42, 38):
            f = b.font(b.F_BLACK, tam)
            ls = [txt] if d.textlength(txt, font=f) <= maxw else nd.wrap(d, txt, f, maxw)
            if len(ls) <= maxl and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.12)
        y = ty - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((cx, y), ln, font=f, fill=NAVY, anchor="mm")
            y += lh
        if estado == "outro":
            im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.35)).enhance(0.6)
        _cache[k] = im
    return _cache[k]


def cartoes(img, r, t, estados=None):
    rot = (-2.0, 1.5, -1.0, 2.2)
    for i in range(4):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.9 else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.12 * i) / 0.35))))
        c = cartao(r, i, st).rotate(rot[i], expand=True, resample=Image.BICUBIC)
        cx, cy = CART_X[i] + CART_W / 2, CART_Y + CART_H / 2 + 20
        op.colar(img, c, cx, cy, max(0.05, u))
        giz(img, (cx, 835), LETRAS[i], 70, GIZ if st != "outro" else (150, 160, 150))


def circulo(img, i, u):
    """Círculo de giz vermelho em volta do cartão i, desenhado de 0 a u (0..1)."""
    if u <= 0:
        return
    cx, cy = CART_X[i] + CART_W / 2, CART_Y + CART_H / 2 + 20
    rx, ry = CART_W / 2 + 28, CART_H / 2 + 45
    pts = []
    n = int(80 * min(1.0, u))
    for k in range(n + 1):
        a = -math.pi / 2 + 2.15 * math.pi * k / 80
        wob = 1 + 0.03 * math.sin(a * 5)
        pts.append((cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)))
    lay = Image.new("RGBA", (W, H), GIZ_VM + (0,))
    if len(pts) > 1:
        ImageDraw.Draw(lay).line(pts, fill=GIZ_VM + (255,), width=14, joint="curve")
    from PIL import ImageChops
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), textura()))
    img.alpha_composite(lay)


def relogio(img, frac, count, t):
    """Relógio de giz: o círculo vai sendo apagado e o número conta para trás."""
    cx, cy, rr = RELOGIO
    S = 2 * rr + 20
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([10, 10, S - 10, S - 10], outline=(255, 255, 255, 50), width=14)
    cor = GIZ if frac >= 0.3 else GIZ_VM
    if frac > 0.002:
        d.arc([10, 10, S - 10, S - 10], -90, -90 + 360 * frac, fill=cor + (255,), width=14)
    from PIL import ImageChops
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), textura().crop((0, 0, S, S))))
    img.alpha_composite(lay, (cx - S // 2, cy - S // 2))
    n = math.ceil(frac * count)
    giz(img, (cx, cy + 4), str(n), 140, cor)


def aviso_txt(r):
    if r["n"] == TOTAL:
        return "ÚLTIMA RODADA: A MAIS DIFÍCIL!"
    if r["parte"] >= 3:
        return "SEM TEMA: DESCUBRA A REGRA!"
    return "QUAL NÃO COMBINA COM OS OUTROS?"


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0, t_dica=None):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        pergunta_lousa(img, r)
        cartoes(img, r, t)
        if t >= fala + count:
            topo(img, r, "E O INTRUSO É...", GIZ_AM, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, GIZ_AM, t)
        elif t_dica is not None and t >= t_dica:
            topo(img, r, "DICA: " + r["dica"], (140, 220, 255), t)
        elif r.get("aviso") and int(t * 1.2) % 2 == 1:
            topo(img, r, r["aviso"], GIZ_AM, t)
        else:
            topo(img, r, aviso_txt(r), GIZ, t)
        relogio(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    c = r["certo"]
    est = ["certo" if i == c else "outro" for i in range(4)]
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt)
        pergunta_lousa(img, r)
        cartoes(img, r, 9, est)
        circulo(img, c, tt / 0.6)
        if tt > 0.4:
            giz(img, (740, 950), r["regra"], 56, GIZ_AM, maxw=1400)
        topo(img, r, f"{LETRAS[c]}) {r['cartas'][c]}!  +1 SE ACERTOU", (140, 255, 160), tt)
        relogio(img, 0.0, 1, tt)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.12:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(90 * (1 - tt / 0.12)))))
        yield img.convert("RGB")


def nivel_frames(r, d):
    p = r["parte"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = fundo(p, t)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        giz(img, (960, 170), f"NÍVEL {p}", int(120 * s), GIZ)
        giz(img, (960, 330), r["parte_nome"], int(170 * s), NIVEL_COR[p], maxw=1500)
        if p == 3:
            txt, cor = "AGORA SEM TEMA: ACHE A REGRA!", GIZ_VM
        elif p == 4:
            txt, cor = "CONTINUA SEM TEMA!", GIZ_VM
        else:
            txt, cor = f"RODADAS {(p - 1) * 10 + 1} A {p * 10}", GIZ
        giz(img, (960, 490), txt, 72, cor, maxw=1400)
        u = eg.pula(min(1.0, max(0.0, (t - 0.3) / 0.8)))
        for j in range(1, 5):                                               # 4 quadradinhos de giz (níveis)
            x = 420 + (j - 1) * 290
            cor = NIVEL_COR[j] if j <= p else (150, 160, 150)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay)
            dl.rectangle([x, 640, x + 240, 820], outline=cor + (255,), width=10)
            if j < p or (j == p and u > 0.5):
                dl.line([(x + 50, 735), (x + 100, 790), (x + 190, 670)], fill=cor + (255,), width=16)
            from PIL import ImageChops
            lay.putalpha(ImageChops.multiply(lay.getchannel("A"), textura()))
            img.alpha_composite(lay)
            nome = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}[j]
            giz(img, (x + 120, 870), nome, 40, cor, maxw=260)
        b.put_palito(img, "apontando", 300, 1740, 1030)
        b.selo(img, 150, 990, 0.6)
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 255, 255))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


INTRO_EMOJIS = ("1f34e", "1f955", "1f988", "1f50e")


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("ACHE O INTRUSO", "40 RODADAS", d, fotos=fotos, cor=1,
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
    for k in (0, 10, 15, 26, 33, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (26, 33):
            fr.append(list(nivel_frames(R[20 if k == 26 else 30], 1.6))[-1])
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
        im = list(resposta_frames(r, 0.9))[-1].resize((384, 216), Image.LANCZOS)
        fo.paste(im, ((i % 5) * 390, (i // 5) * 225))
    fo.save(os.path.join(out, "todas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_intruso_")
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
        tl.sound(sfx["pop"], at=t0 + 0.75, vol=0.7)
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
