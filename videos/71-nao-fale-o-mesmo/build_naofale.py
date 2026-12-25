"""Quiz Palito — vídeo 71 "NÃO FALE O MESMO QUE O PALITO" (44 rodadas, estilo GIBI / BALÃO DE FALA, ~11 min).

Jogo (Patrick, 2026-12-25): aparece um tema, você fala UMA palavra em voz alta antes do tempo acabar; depois o
balão do Palito abre e mostra o que ELE falou (as respostas mais comuns). Falou igual = sem ponto; diferente = +1.
Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 70 foi relógio da meia-noite): fundo de GIBI (raios
saindo do Palito + pontinhos de retícula), painel do tema em cima (emoji + "FALE UMA" + TEMA), um BALÃO DE FALA
grande saindo do Palito com 1 a 3 cartas viradas ("?"); na revelação as cartas giram uma por uma e mostram
emoji + palavra. Cronômetro redondo em cima do Palito. Nada por cima da imagem (Patrick, 2026-12-20): os avisos
ficam na barra do topo.
4 partes de 11 (Aquecimento 1 palavra, Duas palavras, Três palavras, Modo rápido 3 s). Transição SPLASH, pedido de
inscrição depois da 3ª, última com coração, fim com "inscreva-se".
Uso: py -3 build_naofale.py            (monta quiz-palito-nao-fale.mp4)
     py -3 build_naofale.py --previa   (prancha em previa/)
     py -3 build_naofale.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw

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
SAIDA = os.path.join(HERE, "quiz-palito-nao-fale.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Carefree.mp3")
GANCHO = "NÃO FALE O MESMO QUE O PALITO!"
CURTIR_DEPOIS = 3
eg.TXT["pergunta"] = "RODADA"
eg.TXT["ultima"] = ("ÚLTIMA", "RODADA", "PENSA RÁPIDO!")
TINTA = (20, 20, 30)
AMARELO = (255, 215, 40)
VERMELHO = (230, 45, 55)
VERDE = (40, 175, 80)
# fundo de cada parte: (cor do raio claro, cor do raio escuro, cor dos pontinhos)
PARTE_COR = {1: ((255, 200, 60), (250, 150, 40), (230, 110, 20)),
             2: ((90, 200, 255), (40, 140, 235), (20, 90, 190)),
             3: ((255, 120, 170), (235, 70, 130), (180, 30, 90)),
             4: ((140, 230, 110), (70, 185, 70), (30, 130, 40))}
PAINEL = (40, 140, 1380, 410)
BALAO = (40, 450, 1380, 1045)
CARD_W, CARD_H = 380, 440
PAL = (640, 1655, 1070)          # altura, centro x, pé
CRONO = (1655, 260, 100)
_cache = {}                       # só coisas de tamanho fixo


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def gibi(parte):
    """Fundo de gibi: raios saindo do Palito + retícula de pontinhos."""
    k = ("gibi", parte)
    if k not in _cache:
        c1, c2, c3 = PARTE_COR[parte]
        img = Image.new("RGBA", (W, H), c1 + (255,))
        d = ImageDraw.Draw(img)
        cx, cy = PAL[1], 620
        for j in range(24):
            a1, a2 = math.radians(j * 15), math.radians(j * 15 + 7.5)
            d.polygon([(cx, cy), (cx + 3000 * math.cos(a1), cy + 3000 * math.sin(a1)),
                       (cx + 3000 * math.cos(a2), cy + 3000 * math.sin(a2))], fill=c2 + (255,))
        for y in range(0, H, 34):
            for x in range((y // 34) % 2 * 17, W, 34):
                rr = 3 + 5 * (x / W)
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c3 + (90,))
        _cache[k] = img
    return _cache[k]


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([38, 33, 438, 123], 20, fill=TINTA)
    d.rounded_rectangle([30, 25, 430, 115], 20, fill=AMARELO, outline=TINTA, width=6)
    nn = r["parte_nome"]
    d.text((230, 71), nn, font=nd.fit(d, nn, 46, 360), fill=TINTA, anchor="mm")
    d.rounded_rectangle([458, 33, 1388, 123], 20, fill=TINTA)
    d.rounded_rectangle([450, 25, 1380, 115], 20, fill=(35, 35, 50), outline=TINTA, width=6)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((915, 71), txt, font=nd.fit(d, txt, int(54 * s), 890), fill=cor, anchor="mm")
    d.rounded_rectangle([1568, 33, 1898, 123], 20, fill=TINTA)
    d.rounded_rectangle([1560, 25, 1890, 115], 20, fill=b.WHITE, outline=TINTA, width=6)
    d.text((1725, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 56), fill=TINTA, anchor="mm")


def painel(r):
    """Tema da rodada: emoji num círculo + FALE UMA + TEMA (estilo quadrinho com sombra)."""
    k = ("p", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "p"]:
            del _cache[kk]
        x0, y0, x1, y1 = PAINEL
        im = Image.new("RGBA", (x1 - x0 + 14, y1 - y0 + 14), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        w, h = x1 - x0, y1 - y0
        d.rounded_rectangle([14, 14, w + 13, h + 13], 26, fill=TINTA)
        d.rounded_rectangle([0, 0, w, h], 26, fill=b.WHITE, outline=TINTA, width=9)
        d.ellipse([40, h / 2 - 105, 250, h / 2 + 105], fill=AMARELO, outline=TINTA, width=8)
        e = emoji(r["emoji"], 150)
        im.alpha_composite(e, (145 - e.width // 2, int(h / 2) - e.height // 2))
        cx = 290 + (w - 320) / 2
        d.text((cx, 62), r["fale"], font=b.font(b.F_BLACK, 56), fill=VERMELHO, anchor="mm")
        tema = r["tema"]
        f = nd.fit(d, tema, 112, w - 360)
        d.text((cx, 170), tema, font=f, fill=TINTA, anchor="mm")
        _cache[k] = im
    return _cache[k]


def balao_base():
    """Balão de fala branco com contorno de tinta e rabicho apontando para o Palito."""
    k = ("balao",)
    if k not in _cache:
        x0, y0, x1, y1 = BALAO
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        rabo = [(x1 - 40, y0 + 120), (x1 - 40, y0 + 260), (1500, y0 + 90)]
        sh = [(x + 14, y + 14) for x, y in rabo]
        d.rounded_rectangle([x0 + 14, y0 + 14, x1 + 14, y1 + 14], 90, fill=TINTA)
        d.polygon(sh, fill=TINTA)
        d.polygon(rabo, fill=b.WHITE, outline=TINTA)
        d.line(rabo[1:] + rabo[:1], fill=TINTA, width=10)
        d.rounded_rectangle([x0, y0, x1, y1], 90, fill=b.WHITE, outline=TINTA, width=10)
        d.polygon([(x1 - 55, y0 + 128), (x1 - 55, y0 + 250), (x1 + 2, y0 + 190)], fill=b.WHITE)
        _cache[k] = im
    return _cache[k]


def carta(r, i, aberta, estado=None):
    """Carta do Palito: virada (amarela com ?) ou aberta (emoji + palavra)."""
    p = r["palavras"][i]
    k = ("c", r["n"], i, aberta)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "c"]) > 14:
            for kk in [kk for kk in _cache if kk[0] == "c"]:
                del _cache[kk]
        im = Image.new("RGBA", (CARD_W + 14, CARD_H + 14), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([12, 12, CARD_W + 12, CARD_H + 12], 34, fill=TINTA)
        if not aberta:
            d.rounded_rectangle([0, 0, CARD_W, CARD_H], 34, fill=AMARELO, outline=TINTA, width=9)
            for y in range(30, CARD_H - 10, 40):
                for x in range(30 + (y // 40) % 2 * 20, CARD_W - 10, 40):
                    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(240, 170, 20))
            d.text((CARD_W / 2, CARD_H / 2 - 10), "?", font=b.font(b.F_BLACK, 250), fill=b.WHITE, anchor="mm",
                   stroke_width=10, stroke_fill=TINTA)
        else:
            d.rounded_rectangle([0, 0, CARD_W, CARD_H], 34, fill=(255, 250, 235), outline=TINTA, width=9)
            e = emoji(p["emoji"], 200)
            im.alpha_composite(e, (CARD_W // 2 - e.width // 2, 150 - e.height // 2))
            txt = p["txt"]
            maxw = CARD_W - 40
            for tam in (70, 62, 54, 48, 42):
                f = b.font(b.F_BLACK, tam)
                ls = nd.wrap(d, txt, f, maxw)
                if len(ls) <= 2 and all(d.textlength(x, font=f) <= maxw for x in ls):
                    break
            lh = int(f.size * 1.1)
            y = 345 - lh * (len(ls) - 1) / 2
            for ln in ls:
                d.text((CARD_W / 2, y), ln, font=f, fill=VERMELHO, anchor="mm")
                y += lh
        _cache[k] = im
    return _cache[k]


def pos_cartas(n):
    x0, y0, x1, y1 = BALAO
    cy = (y0 + y1) / 2 + 30
    gap = 40
    larg = n * CARD_W + (n - 1) * gap
    xs = [(x0 + x1) / 2 - larg / 2 + CARD_W / 2 + j * (CARD_W + gap) for j in range(n)]
    return xs, cy


def balao(img, r, t_abre=None, t=0.0, entrada=1.0):
    """Desenha o balão e as cartas. t_abre: tempo desde que começou a revelação (None = todas viradas)."""
    img.alpha_composite(balao_base())
    d = ImageDraw.Draw(img)
    n = len(r["palavras"])
    xs, cy = pos_cartas(n)
    x0, y0, x1, y1 = BALAO
    if t_abre is None:
        txt = "O PALITO VAI FALAR..." if n == 1 else f"O PALITO VAI FALAR {n} PALAVRAS..."
    else:
        txt = "O PALITO FALOU:"
    d.text(((x0 + x1) / 2, y0 + 50), txt, font=nd.fit(d, txt, 50, x1 - x0 - 200), fill=TINTA, anchor="mm")
    for j in range(n):
        u = 1.0 if entrada >= 1 else max(0.0, min(1.0, eg.pula(max(0.0, (entrada - 0.12 * j) / 0.4))))
        if u <= 0.02:
            continue
        if t_abre is None:
            sx, aberta = 1.0, False
        else:
            v = (t_abre - 0.35 * j) / 0.3           # gira uma por uma
            if v <= 0:
                sx, aberta = 1.0, False
            elif v < 0.5:
                sx, aberta = 1 - 2 * v, False
            elif v < 1:
                sx, aberta = 2 * v - 1, True
            else:
                sx, aberta = 1.0 + 0.05 * math.sin((t_abre - 0.35 * j - 0.3) * 6) * math.exp(-(t_abre - 0.35 * j - 0.3)), True
        sp = carta(r, j, aberta)
        if t_abre is None and u >= 1:
            dy = int(6 * math.sin(t * 4 + j))
        else:
            dy = 0
        w = max(1, int(sp.width * sx * u))
        hh = max(1, int(sp.height * u))
        if w < 3:
            continue
        sp2 = sp.resize((w, hh), Image.BILINEAR) if (w, hh) != sp.size else sp
        img.alpha_composite(sp2, (int(xs[j] - w / 2), int(cy - hh / 2 + dy)))


def crono(img, frac, count, t):
    cx, cy, rr = CRONO
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr + 10, cy - rr + 10, cx + rr + 10, cy + rr + 10], fill=TINTA)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=b.WHITE, outline=TINTA, width=8)
    cor = VERMELHO if frac < 0.35 else VERDE
    if frac > 0.002:
        d.pieslice([cx - rr + 16, cy - rr + 16, cx + rr - 16, cy + rr - 16], -90, -90 + 360 * frac, fill=cor)
    d.ellipse([cx - rr + 42, cy - rr + 42, cx + rr - 42, cy + rr - 42], fill=b.WHITE, outline=TINTA, width=5)
    n = math.ceil(frac * count)
    sc = 1 + (0.18 * abs(math.sin(t * math.pi)) if 0 < frac < 0.35 else 0)
    d.text((cx, cy + 2), str(n), font=b.font(b.F_BLACK, int(76 * sc)), fill=TINTA, anchor="mm")


def aviso_q(r):
    n = len(r["palavras"])
    if r.get("final"):
        return "ÚLTIMA! FALA RÁPIDO!"
    if r["parte"] == 4:
        return "RÁPIDO! SÓ 3 SEGUNDOS!"
    return "FALE EM VOZ ALTA!" if n == 1 else f"NÃO PODE FALAR NENHUMA DAS {n}!"


def pergunta_frames(r, fala, count, gancho=None):
    for i in range(int((fala + count) * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = gibi(r["parte"]).copy()
        img.alpha_composite(painel(r), PAINEL[:2])
        balao(img, r, None, t, entrada=t / 0.9 if t < 0.9 else 1.0)
        if gancho and t < max(fala, 3.0):
            topo(img, r, gancho, AMARELO, t)
        elif t >= fala and frac < 0.35:
            topo(img, r, "FALA AGORA!", AMARELO, t)
        else:
            topo(img, r, aviso_q(r), b.WHITE, t)
        crono(img, frac, count, t)
        pose, mexe = ("maos_na_cintura", 4) if frac > 0.35 else ("pensando", 14)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    msgs = ["FALOU IGUAL? SEM PONTO!", "FALOU DIFERENTE? +1 PONTO!"]
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = gibi(r["parte"]).copy()
        img.alpha_composite(painel(r), PAINEL[:2])
        balao(img, r, tt, tt)
        topo(img, r, msgs[int(tt / 1.6) % 2], (255, 120, 120) if int(tt / 1.6) % 2 == 0 else (110, 255, 150), tt)
        crono(img, 0.0, 1, tt)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.12:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(100 * (1 - tt / 0.12)))))
        yield img.convert("RGB")


PARTE_SUB = {1: "O PALITO FALA 1 PALAVRA", 2: "O PALITO FALA 2 PALAVRAS", 3: "O PALITO FALA 3 PALAVRAS",
             4: "3 PALAVRAS E SÓ 3 SEGUNDOS!"}


def parte_frames(r, d):
    nn = r["parte_nome"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = gibi(r["parte"]).copy()
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        dd.rounded_rectangle([130, 200, 1330, 820], 60, fill=TINTA)
        dd.rounded_rectangle([110, 180, 1310, 800], 60, fill=b.WHITE, outline=TINTA, width=12)
        b.text_outline(dd, (710, 300), f"PARTE {r['parte']}", b.font(b.F_BLACK, int(120 * s)), AMARELO, outline=TINTA, w=10)
        dd.text((710, 480), nn, font=nd.fit(dd, nn, int(150 * s), 1100), fill=VERMELHO, anchor="mm")
        sub = PARTE_SUB[r["parte"]]
        dd.text((710, 660), sub, font=nd.fit(dd, sub, 70, 1100), fill=TINTA, anchor="mm")
        b.selo(img, 710, 930, 0.9)
        b.put_palito(img, "maos_na_cintura", 640, 1650, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


INTRO_EMOJIS = ("1f34c", "1f535", "1f436", "1f355")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 250, 235))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    fotos = [card_intro(n) for n in INTRO_EMOJIS]
    return op.intro_rapida("NÃO FALE O MESMO", "QUE O PALITO!", d, fotos=fotos, cor=1,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            t += dur(A(f"parte{r['parte']}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 0.35 * len(r["palavras"]) + 1.0
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 12, 23, 30, 35, 43):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (12, 23, 35):
            fr.append(list(parte_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None))
        fr.append(pf[15 if k == 0 else int((fala + r["count"] * 0.7) * FPS)])
        rf = list(resposta_frames(r, 2.0))
        if k == 23:
            fr.append(rf[int(0.5 * FPS)])
        fr.append(rf[-1])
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
    fo = Image.new("RGB", (4 * 390, math.ceil(TOTAL / 4) * 225), "black")
    for i, r in enumerate(R):
        im = list(resposta_frames(r, 1.6))[-1].resize((384, 216), Image.LANCZOS)
        fo.paste(im, ((i % 4) * 390, (i // 4) * 225))
    fo.save(os.path.join(out, "todas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def pedido_inscricao(tl, sfx):
    """Pedido de inscrição + like animado (PR 113): fala que termina no like + agradecimento curto."""
    return hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3"))


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_naofale_")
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
        gancho = GANCHO if n == 1 else None
        primeiro = next(pergunta_frames(r, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        for k in range(len(r["palavras"])):                 # cartas entrando
            tl.sound(sfx["pop"], at=t0 + 0.1 + 0.12 * k, vol=0.6)
        for s in range(int(count)):                         # tique-taque, mais rápido no fim
            tl.sound(sfx["tick"], at=t0 + fala + s, vol=0.7)
            if s >= count - 2:
                tl.sound(sfx["tique"], at=t0 + fala + s + 0.5, vol=0.6)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho):
            tl.frame(f)
        nps = len(r["palavras"])
        for k in range(nps):                                # cada carta que gira
            tl.sound(sfx["pop"], at=tl.t + 0.15 + 0.35 * k, vol=0.9)
        tl.sound(sfx["acerto"], at=tl.t + 0.35 * nps, vol=0.6)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.2)
        for f in resposta_frames(r, max(dur(A(f"p{n}.mp3")) + 1.0, 0.35 * nps + 1.6)):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in pedido_inscricao(tl, sfx):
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
